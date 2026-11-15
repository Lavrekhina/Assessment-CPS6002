"""STARTER EXAMPLE (shared scaffold) - Q4 security tests.

Derived from the STRIDE threat model in docs/threat-model.md. Owner of the
security stream should add tests for each threat row (SQL injection in search,
XSS in fault descriptions, IDOR on bookings, brute-force login, session
fixation, etc.) and record any failures as defects.
"""
import pytest

pytestmark = pytest.mark.security


def test_login_error_does_not_reveal_which_field_was_wrong(client, seed_password):
    unknown = client.post("/api/login", json={"username": "nobody", "password": seed_password})
    wrong_pw = client.post("/api/login", json={"username": "admin", "password": "wrong-password"})
    assert unknown.status_code == wrong_pw.status_code == 401
    assert unknown.get_json() == wrong_pw.get_json()


def test_security_headers_present(client):
    headers = client.get("/login").headers
    assert headers["X-Content-Type-Options"] == "nosniff"
    assert headers["X-Frame-Options"] == "DENY"


def test_html_form_post_without_csrf_token_rejected(client, seed_password):
    resp = client.post("/login", data={"username": "admin", "password": seed_password})
    assert resp.status_code == 400


def test_api_rejects_form_encoded_writes(as_admin):
    """Cross-site HTML forms can't send JSON, so the API refuses non-JSON writes (CSRF defence)."""
    resp = as_admin.post("/api/equipment", data={"asset_tag": "LAB-0999", "name": "x", "location": "y"})
    assert resp.status_code == 422
