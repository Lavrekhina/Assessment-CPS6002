"""Shared pytest fixtures used by every test level.

* `app`      - fresh app + temporary SQLite DB per test, seeded with synthetic data
* `clock`    - controllable clock (default 2026-12-01 09:00) for time-based rules
* `client`   - Flask test client
* `login`    - helper: login("acad1") returns a client logged in as that user
* `as_admin`, `as_tech`, `as_academic` - pre-logged-in clients
"""
import secrets
from datetime import datetime

import pytest

from app import create_app
from app.db import init_db, seed_db

FIXED_NOW = datetime(2026, 12, 1, 9, 0)


class FakeClock:
    def __init__(self, now=FIXED_NOW):
        self.now = now

    def __call__(self):
        return self.now

    def set(self, now):
        self.now = now


@pytest.fixture(scope="session")
def seed_password():
    # Generated at run time so no password is stored in the repository.
    return secrets.token_urlsafe(12)


@pytest.fixture
def clock():
    return FakeClock()


@pytest.fixture
def app(tmp_path, clock, seed_password):
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(tmp_path / "test.sqlite"),
            "CLOCK": clock,
            "SECRET_KEY": "test-only",
            "LOG_LEVEL": "WARNING",
        }
    )
    with app.app_context():
        init_db()
        # Fast, insecure hashing for TESTS ONLY: production keeps werkzeug's default
        # (scrypt, ~70 ms per hash). See DEF-005.
        seed_db(seed_password, hash_method="pbkdf2:sha256:1")
    return app


@pytest.fixture
def ctx(app):
    """Application context for calling service functions directly."""
    with app.app_context():
        yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def login(app, seed_password):
    def _login(username):
        c = app.test_client()
        resp = c.post("/api/login", json={"username": username, "password": seed_password})
        assert resp.status_code == 200, resp.get_json()
        return c

    return _login


@pytest.fixture
def as_admin(login):
    return login("admin")


@pytest.fixture
def as_tech(login):
    return login("tech1")


@pytest.fixture
def as_academic(login):
    return login("acad1")


@pytest.fixture
def users(ctx):
    from app.db import get_db

    return {r["username"]: dict(r) for r in get_db().execute("SELECT id, username, role FROM users")}


# Locust files are not pytest tests.
collect_ignore = ["performance"]
