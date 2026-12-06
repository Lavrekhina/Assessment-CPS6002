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
