"""Smoke tests (shared, group-owned). Fast checks that the system is testable at all.
Each requirement area gets one happy-path check; the detailed tests live in
tests/unit, tests/integration, tests/e2e, tests/security and tests/performance
and are owned by individual team members."""
import pytest

pytestmark = pytest.mark.smoke


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_login_page_renders(client):
    resp = client.get("/login")
    assert resp.status_code == 200
    assert b"Log in" in resp.data


def test_request_id_header_present(client):
    resp = client.get("/health", headers={"X-Request-ID": "trace-123"})
    assert resp.headers["X-Request-ID"] == "trace-123"


def test_equipment_list_requires_login(client):
    assert client.get("/api/equipment").status_code == 401


def test_seeded_equipment_visible(as_academic):
    items = as_academic.get("/api/equipment").get_json()
    assert len(items) == 5


def test_booking_happy_path(as_academic):
    resp = as_academic.post(
        "/api/bookings",
        json={"equipment_id": 1, "start_time": "2026-12-02T10:00", "end_time": "2026-12-02T12:00"},
    )
    assert resp.status_code == 201, resp.get_json()


def test_fault_happy_path(as_academic):
    resp = as_academic.post(
        "/api/faults", json={"equipment_id": 2, "description": "Lid will not lock", "severity": "low"}
    )
    assert resp.status_code == 201


def test_maintenance_happy_path(as_admin):
    resp = as_admin.post(
        "/api/maintenance",
        json={"equipment_id": 3, "maintenance_type": "routine", "scheduled_date": "2026-12-05", "technician_id": 2},
    )
    assert resp.status_code == 201, resp.get_json()


def test_report_summary(as_admin):
    body = as_admin.get("/api/reports/summary").get_json()
    assert body["availability"]["total"] == 5


HTML_PAGES = ["/", "/equipment", "/bookings", "/faults", "/maintenance", "/reports", "/equipment/1"]


@pytest.mark.parametrize("path", HTML_PAGES)
def test_html_pages_render_for_admin(app, seed_password, path):
    c = app.test_client()
    c.get("/login")
    with c.session_transaction() as s:
        token = s["csrf_token"]
    resp = c.post("/login", data={"username": "admin", "password": seed_password, "csrf_token": token})
    assert resp.status_code == 302
    assert c.get(path).status_code == 200
