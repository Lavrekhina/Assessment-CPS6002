"""Regression tests for DEF-011 (#64): API login rate limiting."""

import pytest

pytestmark = pytest.mark.security


def test_def011_login_rate_limit(client, seed_password):
    """DEF-011: Block login after five failed attempts."""
    for attempt in range(5):
        response = client.post(
            "/api/login",
            json={
                "username": "admin",
                "password": "incorrect-test-password",
            },
        )
        assert response.status_code == 401, attempt

    response = client.post(
        "/api/login",
        json={
            "username": "admin",
            "password": seed_password,
        },
    )
    assert response.status_code == 429


@pytest.mark.security
def test_def011_restriction_expiry(client, seed_password, monkeypatch):
    """DEF-011: Login becomes available after 60 seconds."""
    clock = [1000.0]
    monkeypatch.setattr("app.auth.monotonic", lambda: clock[0])

    for _ in range(5):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    clock[0] += 59
    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429

    clock[0] += 1
    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 200


@pytest.mark.security
def test_def011_success_resets_counter(client, seed_password):
    """DEF-011: Successful authentication resets failed attempts."""
    for _ in range(4):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 200

    for _ in range(5):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429


@pytest.mark.security
def test_def011_username_isolation(client, seed_password):
    """DEF-011: Restricting one username must not block another."""
    for _ in range(5):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429

    response = client.post(
        "/api/login",
        json={"username": "acad1", "password": seed_password},
    )
    assert response.status_code == 200


@pytest.mark.security
@pytest.mark.parametrize(
    "credentials",
    [
        {"username": [], "password": "test"},
        {"username": {}, "password": "test"},
        {"username": "admin", "password": []},
        {"username": "admin", "password": {}},
    ],
)
def test_def011_malformed_credentials(client, credentials):
    """DEF-011: Invalid credential types must not cause server errors."""
    response = client.post("/api/login", json=credentials)
    assert response.status_code in (400, 422)


@pytest.mark.security
def test_def011_application_isolation(
    app, client, seed_password, tmp_path
):
    """DEF-011: Separate application instances have independent counters."""
    from app import create_app
    from app.db import init_db, seed_db

    for _ in range(5):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429

    config = dict(app.config)
    config["DATABASE"] = str(tmp_path / "second.sqlite")
    second_app = create_app(config)

    with second_app.app_context():
        init_db()
        seed_db(seed_password, hash_method="pbkdf2:sha256:1")

    second_client = second_app.test_client()
    response = second_client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 200

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429




@pytest.mark.security
def test_def011_shared_browser_protection(client, seed_password):
    """DEF-011: API and browser logins share the restriction."""
    for _ in range(5):
        response = client.post(
            "/api/login",
            json={"username": "admin", "password": "wrong-password"},
        )
        assert response.status_code == 401

    response = client.get("/login")
    assert response.status_code == 200

    with client.session_transaction() as session:
        csrf_token = session["csrf_token"]

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": seed_password,
            "csrf_token": csrf_token,
        },
    )
    assert response.status_code == 429

    with client.session_transaction() as session:
        assert "user_id" not in session


@pytest.mark.security
def test_def011_browser_to_api_protection(client, seed_password):
    """DEF-011: Browser failures also restrict API authentication."""
    response = client.get("/login")
    assert response.status_code == 200

    with client.session_transaction() as session:
        csrf_token = session["csrf_token"]

    for _ in range(5):
        response = client.post(
            "/login",
            data={
                "username": "admin",
                "password": "wrong-password",
                "csrf_token": csrf_token,
            },
        )
        assert response.status_code == 401

    response = client.post(
        "/api/login",
        json={"username": "admin", "password": seed_password},
    )
    assert response.status_code == 429

    with client.session_transaction() as session:
        assert "user_id" not in session
