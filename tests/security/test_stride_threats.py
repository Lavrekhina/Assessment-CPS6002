"""Q4 security tests derived from the STRIDE threat model.

Requirements: NFR-01
Associated risks: R03, R07, R08
"""

import io
import json
import logging

import pytest

from app.observability import JsonFormatter

pytestmark = pytest.mark.security


@pytest.mark.xfail(
    strict=True,
    reason="DEF #64 (Q4-SEC-001): no rate limiting or lockout yet",
)
def test_t01_brute_force_protection(client):
    """T01 / Q4-SEC-001 / GitHub #64: Verify brute-force protection."""
    statuses = []

    for _ in range(20):
        response = client.post(
            "/api/login",
            json={
                "username": "admin",
                "password": "incorrect-test-password",
            },
        )
        statuses.append(response.status_code)

    assert statuses[0] == 401

    assert 429 in statuses or 423 in statuses, (
        "T01: No rate limiting or account lockout detected "
        f"after 20 failed login attempts. Responses: {statuses}"
    )


def test_t02_session_fixation(client, app, seed_password):
    """T02: Authentication must replace pre-login session state."""
    cookie_name = app.config["SESSION_COOKIE_NAME"]

    with client.session_transaction() as session:
        session["pre_login_marker"] = "test-session"

    old_cookie = client.get_cookie(cookie_name)
    assert old_cookie is not None

    response = client.post(
        "/api/login",
        json={
            "username": "admin",
            "password": seed_password,
        },
    )

    assert response.status_code == 200

    new_cookie = client.get_cookie(cookie_name)
    assert new_cookie is not None
    assert new_cookie.value != old_cookie.value

    with client.session_transaction() as session:
        assert "pre_login_marker" not in session
        assert "user_id" in session


def test_t02_html_session_fixation(client, app, seed_password):
    """T02: HTML login must replace pre-authentication session state."""
    cookie_name = app.config["SESSION_COOKIE_NAME"]

    client.get("/login")

    with client.session_transaction() as session:
        csrf_token = session["csrf_token"]
        session["pre_login_marker"] = "test-session"

    old_cookie = client.get_cookie(cookie_name)
    assert old_cookie is not None

    response = client.post(
        "/login",
        data={
            "username": "admin",
            "password": seed_password,
            "csrf_token": csrf_token,
        },
    )

    assert response.status_code == 302

    new_cookie = client.get_cookie(cookie_name)
    assert new_cookie is not None
    assert new_cookie.value != old_cookie.value

    with client.session_transaction() as session:
        assert "pre_login_marker" not in session
        assert "user_id" in session


@pytest.mark.parametrize(
    "payload",
    [
        "' OR 1=1--",
        "' OR '1'='1",
        "'; DROP TABLE equipment;--",
    ],
)
def test_t03_sql_injection(as_admin, payload):
    """T03: SQL injection payloads must not alter search behaviour."""
    baseline = as_admin.get("/api/equipment")
    assert baseline.status_code == 200
    assert baseline.get_json()

    response = as_admin.get(
        "/api/equipment",
        query_string={"q": payload},
    )

    assert response.status_code == 200
    assert response.get_json() == []

    after = as_admin.get("/api/equipment")
    assert after.status_code == 200
    assert after.get_json() == baseline.get_json()


@pytest.mark.parametrize("payload", ["%", "_"])
def test_t03_search_wildcards(as_admin, payload):
    """T03: SQL wildcard input must not cause errors or modify data."""
    baseline = as_admin.get("/api/equipment")
    assert baseline.status_code == 200

    response = as_admin.get(
        "/api/equipment",
        query_string={"q": payload},
    )

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)

    after = as_admin.get("/api/equipment")
    assert after.status_code == 200
    assert after.get_json() == baseline.get_json()


@pytest.mark.xfail(
    strict=True,
    reason="DEF-012 (#76): LIKE wildcards not escaped",
)
@pytest.mark.parametrize("payload", ["%", "_"])
def test_t03_wildcards_are_literal(as_admin, payload):
    """DEF-012: search must treat LIKE wildcards literally."""
    resp = as_admin.get(
        "/api/equipment",
        query_string={"q": payload},
    )
    assert resp.get_json() == []


def test_t04_stored_xss_fault_description(as_academic, as_admin):
    """T04: Stored fault descriptions must be safely escaped."""
    payload = "<script>alert('T04')</script>"

    response = as_academic.post(
        "/api/faults",
        json={
            "equipment_id": 1,
            "description": payload,
            "severity": "critical",
        },
    )

    assert response.status_code == 201

    page = as_admin.get("/faults")
    assert page.status_code == 200

    html = page.get_data(as_text=True)

    assert payload not in html
    assert "&lt;script&gt;" in html
    assert "T04" in html
    assert "&lt;/script&gt;" in html


def test_t05_session_cookie_protection(app):
    """T05: Verify defensive session cookie configuration."""
    assert app.config["SESSION_COOKIE_HTTPONLY"] is True
    assert app.config["SESSION_COOKIE_SAMESITE"] in ("Lax", "Strict")


def test_t05_html_invalid_csrf_token(as_admin):
    """T05: Reject HTML requests containing an invalid CSRF token."""
    response = as_admin.post(
        "/logout",
        data={"csrf_token": "invalid-test-token"},
    )

    assert response.status_code == 400
    assert as_admin.get("/api/me").status_code == 200


def test_t06_audit_logging(app, as_academic):
    """T06: Fault reports must generate attributable audit logs."""
    identity = as_academic.get("/api/me")
    assert identity.status_code == 200
    user_id = identity.get_json()["id"]

    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.setFormatter(JsonFormatter())

    original_level = app.logger.level
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)

    try:
        response = as_academic.post(
            "/api/faults",
            json={
                "equipment_id": 1,
                "description": "T06 audit verification",
                "severity": "critical",
            },
        )

        assert response.status_code == 201

        request_id = response.headers.get("X-Request-ID")
        assert request_id

        entries = [
            json.loads(line)
            for line in stream.getvalue().splitlines()
        ]

        assert any(
            entry.get("user_id") == user_id
            and entry.get("request_id") == request_id
            and entry.get("method") == "POST"
            and entry.get("path") == "/api/faults"
            and entry.get("status") == 201
            for entry in entries
        ), "Expected audit entry missing"

    finally:
        app.logger.removeHandler(handler)
        app.logger.setLevel(original_level)
        handler.close()

@pytest.mark.parametrize(
    "body",
    [
        '{"equipment_id":',
        "[]",
        '"invalid"',
        "null",
    ],
)
def test_t07_malformed_json(as_academic, body):
    """T07: Malformed JSON must not expose internal errors."""
    response = as_academic.post(
        "/api/faults",
        data=body,
        content_type="application/json",
    )

    assert response.status_code in (400, 422)
    assert response.is_json

    text = response.get_data(as_text=True).lower()

    assert "traceback" not in text
    assert "sqlite3" not in text
    assert "internal server error" not in text
    assert "error" in response.get_json()


def test_t07_generic_exception_handler(as_admin, monkeypatch):
    """T07: Unexpected exceptions must return a generic error."""
    from app.services import equipment

    def simulated_error(*args, **kwargs):
        raise RuntimeError("T07 confidential diagnostic message")

    monkeypatch.setattr(
        equipment, "search_equipment", simulated_error
    )

    response = as_admin.get("/api/equipment")

    assert response.status_code == 500
    assert response.is_json
    assert response.get_json()["error"]["code"] == "internal_error"

    text = response.get_data(as_text=True).lower()

    assert "confidential diagnostic message" not in text
    assert "traceback" not in text
    assert "runtimeerror" not in text

def test_t08_booking_ownership(login):
    """T08: Unauthorised cancellation must leave the booking unchanged."""
    owner = login("acad1")
    other_academic = login("acad2")

    response = owner.post(
        "/api/bookings",
        json={
            "equipment_id": 1,
            "start_time": "2026-12-04T10:00",
            "end_time": "2026-12-04T12:00",
        },
    )

    assert response.status_code == 201
    booking_id = response.get_json()["id"]

    before = owner.get("/api/bookings?include_cancelled=true")
    assert before.status_code == 200

    original = next(
        booking for booking in before.get_json()
        if booking["id"] == booking_id
    )

    rejected = other_academic.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert rejected.status_code == 403

    after = owner.get("/api/bookings?include_cancelled=true")
    assert after.status_code == 200

    unchanged = next(
        booking for booking in after.get_json()
        if booking["id"] == booking_id
    )

    assert unchanged == original

@pytest.mark.parametrize(
    "destination, expected",
    [
        ("https://example.invalid", "/"),
        ("//example.invalid", "/"),
        ("/equipment", "/equipment"),
    ],
)
def test_t09_open_redirect(client, seed_password, destination, expected):
    """T09: Login redirects must remain within the application."""
    client.get("/login")

    with client.session_transaction() as session:
        csrf_token = session["csrf_token"]

    response = client.post(
        "/login",
        query_string={"next": destination},
        data={
            "username": "admin",
            "password": seed_password,
            "csrf_token": csrf_token,
        },
        follow_redirects=False,
    )

    assert response.status_code == 302
    assert response.headers["Location"] == expected

def test_t10_pagination_limit(as_admin):
    """T10: Equipment queries must enforce the 200-record limit."""
    for i in range(205):
        response = as_admin.post(
            "/api/equipment",
            json={
                "asset_tag": f"LAB-{5000 + i}",
                "name": f"T10 Test Equipment {i}",
                "location": "Test Laboratory",
                "description": "Temporary pagination test data",
            },
        )
        assert response.status_code == 201

    for limit in (200, 201, 999999):
        response = as_admin.get(
            "/api/equipment",
            query_string={"limit": limit},
        )

        assert response.status_code == 200
        assert len(response.get_json()) == 200


def test_t10_negative_offset(as_admin):
    """T10: Negative offsets must be normalised to zero."""
    baseline = as_admin.get(
        "/api/equipment",
        query_string={"offset": 0},
    )

    response = as_admin.get(
        "/api/equipment",
        query_string={"offset": -1},
    )

    assert baseline.status_code == 200
    assert response.status_code == 200
    assert response.get_json() == baseline.get_json()


@pytest.mark.parametrize("parameter", ["limit", "offset"])
def test_t10_invalid_pagination(as_admin, parameter):
    """T10: Non-numeric pagination parameters must be rejected."""
    response = as_admin.get(
        "/api/equipment",
        query_string={parameter: "invalid"},
    )

    assert response.status_code == 422
    assert response.is_json

@pytest.mark.parametrize(
    "username, expected_status",
    [
        ("tech1", 200),
        ("tech2", 403),
        ("admin", 200),
        ("acad1", 403),
    ],
)
def test_t11_maintenance_permissions(
    login, as_admin, users, username, expected_status
):
    """T11 / BR-M5: Verify maintenance task authorisation."""
    response = as_admin.post(
        "/api/maintenance",
        json={
            "equipment_id": 1,
            "maintenance_type": "routine",
            "scheduled_date": "2026-12-04",
            "technician_id": users["tech1"]["id"],
            "notes": "T11 permission verification",
        },
    )

    assert response.status_code == 201
    task_id = response.get_json()["id"]

    actor = login(username)

    result = actor.post(
        f"/api/maintenance/{task_id}/start"
    )

    assert result.status_code == expected_status

    tasks = as_admin.get("/api/maintenance")
    assert tasks.status_code == 200

    task = next(
        item for item in tasks.get_json()
        if item["id"] == task_id
    )

    if expected_status == 200:
        assert task["status"] == "in_progress"
    else:
        assert task["status"] == "scheduled"

@pytest.mark.parametrize(
    "username, expected_status",
    [
        ("admin", 200),
        ("tech1", 200),
        ("acad1", 403),
    ],
)
def test_t12_equipment_status_permissions(
    login, as_admin, username, expected_status
):
    """T12: Only authorised roles may change equipment status."""
    equipment_id = 4

    before = as_admin.get(f"/api/equipment/{equipment_id}")
    assert before.status_code == 200

    original_status = before.get_json()["status"]
    assert original_status != "out_of_service"

    actor = login(username)

    response = actor.post(
        f"/api/equipment/{equipment_id}/status",
        json={"status": "out_of_service"},
    )

    assert response.status_code == expected_status

    after = as_admin.get(f"/api/equipment/{equipment_id}")
    assert after.status_code == 200

    if expected_status == 200:
        assert after.get_json()["status"] == "out_of_service"
    else:
        assert after.get_json()["status"] == original_status
