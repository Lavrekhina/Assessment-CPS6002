"""HTML form flows through the Flask test client (owner: Sofia, #14).

Playwright journeys exercise the UI in a separate server process, which
coverage cannot see, and they mostly follow happy paths. These tests drive
each form handler in-process and check the OUTCOME: database state and the
feedback message the user sees (including error paths).
"""
import re

import pytest

from app.db import get_db

pytestmark = pytest.mark.integration


@pytest.fixture
def web(app, seed_password):
    """web('admin') -> (client, post) where post() adds the CSRF token automatically."""
    def _login(username):
        c = app.test_client()
        c.get("/login")
        with c.session_transaction() as s:
            token = s["csrf_token"]
        r = c.post("/login", data={"username": username, "password": seed_password, "csrf_token": token})
        assert r.status_code == 302

        def post(url, **data):
            with c.session_transaction() as s:
                data["csrf_token"] = s["csrf_token"]
            return c.post(url, data=data, follow_redirects=True)

        return c, post
    return _login


def text(resp):
    return re.sub(r"\s+", " ", resp.get_data(as_text=True))


def count(app, sql, *args):
    with app.app_context():
        return get_db().execute(sql, args).fetchone()[0]


def test_login_failure_shows_message_and_401(client):
    client.get("/login")
    with client.session_transaction() as s:
        token = s["csrf_token"]
    r = client.post("/login", data={"username": "admin", "password": "wrong", "csrf_token": token})
    assert r.status_code == 401
    assert "Invalid username or password." in text(r)


def test_login_redirects_to_local_next_only(app, seed_password):
    c = app.test_client()
    c.get("/login")
    with c.session_transaction() as s:
        token = s["csrf_token"]
    r = c.post("/login?next=/bookings", data={"username": "acad1", "password": seed_password, "csrf_token": token})
    assert r.headers["Location"].endswith("/bookings")


def test_pages_redirect_to_login_when_logged_out(client):
    for path in ["/", "/equipment", "/equipment/1", "/bookings", "/faults", "/maintenance"]:
        r = client.get(path)
        assert r.status_code == 302 and "/login" in r.headers["Location"], path


def test_logout(web):
    c, post = web("acad1")
    r = post("/logout")
    assert "Log in" in text(r)
    assert c.get("/").status_code == 302


def test_equipment_search_invalid_status_shows_error(web):
    c, _ = web("acad1")
    r = c.get("/equipment?status=lost")
    assert "status must be one of" in text(r)


def test_admin_creates_equipment_and_invalid_tag_is_rejected(app, web):
    _, post = web("admin")
    r = post("/equipment/new", asset_tag="LAB-0777", name="Fume hood", location="Room C3", description="")
    assert "Equipment LAB-0777 created." in text(r)
    assert count(app, "SELECT COUNT(*) FROM equipment WHERE asset_tag = 'LAB-0777'") == 1
    r = post("/equipment/new", asset_tag="BAD", name="x", location="y")
    assert "asset_tag must look like LAB-0001" in text(r)


def test_status_change_valid_and_invalid(app, web):
    _, post = web("tech1")
    assert "Status updated." in text(post("/equipment/4/status", status="under_maintenance"))
    assert count(app, "SELECT COUNT(*) FROM equipment WHERE id = 4 AND status = 'under_maintenance'") == 1
    assert "Cannot change status" in text(post("/equipment/4/status", status="booked"))


def test_book_conflict_and_cancel(app, web):
    _, post = web("acad1")
    slot = {"start_time": "2026-12-05T10:00", "end_time": "2026-12-05T11:00", "purpose": "Lab class"}
    assert "Booking confirmed." in text(post("/equipment/2/book", **slot))
    assert "already booked" in text(post("/equipment/2/book", **slot))
    with app.app_context():
        booking_id = get_db().execute("SELECT id FROM bookings WHERE equipment_id = 2").fetchone()[0]
    assert "Booking cancelled." in text(post(f"/bookings/{booking_id}/cancel"))
    assert count(app, "SELECT COUNT(*) FROM bookings WHERE status = 'active'") == 0


def test_report_fault_valid_and_too_short(app, web):
    _, post = web("acad1")
    assert "Fault reported." in text(post("/equipment/3/fault", severity="low", description="Nozzle is blocked"))
    assert "at least 10" in text(post("/equipment/3/fault", severity="low", description="broken"))
    assert count(app, "SELECT COUNT(*) FROM faults") == 1


def test_fault_update_through_ui(app, web):
    _, post_a = web("acad1")
    post_a("/equipment/3/fault", severity="medium", description="Fan makes grinding noise")
    _, post_t = web("tech1")
    assert "Fault updated." in text(post_t("/faults/1", status="in_progress"))
    assert "resolution_notes must be at least 5" in text(post_t("/faults/1", status="resolved", resolution_notes="ok"))


def test_delete_blocked_then_allowed(app, web):
    _, post_a = web("acad1")
    post_a("/equipment/5/book", start_time="2026-12-05T10:00", end_time="2026-12-05T11:00")
    _, post = web("admin")
    assert "Cannot delete equipment with upcoming active bookings." in text(post("/equipment/5/delete"))
    assert "Equipment deleted." in text(post("/equipment/1/delete"))
    assert count(app, "SELECT COUNT(*) FROM equipment WHERE id = 1") == 0


def test_maintenance_schedule_start_complete(app, web, users):
    _, post = web("admin")
    r = post("/maintenance", equipment_id="3", maintenance_type="routine",
             scheduled_date="2026-12-04", technician_id=str(users["tech1"]["id"]))
    assert "Maintenance scheduled." in text(r)
    assert "scheduled_date cannot be in the past." in text(
        post("/maintenance", equipment_id="3", maintenance_type="routine", scheduled_date="2020-01-01"))
    _, post_t = web("tech1")
    assert "Maintenance task updated." in text(post_t("/maintenance/1/start"))
    assert count(app, "SELECT COUNT(*) FROM equipment WHERE id = 3 AND status = 'under_maintenance'") == 1
    assert "Maintenance task updated." in text(post_t("/maintenance/1/complete", notes="Calibrated"))
    assert count(app, "SELECT COUNT(*) FROM equipment WHERE id = 3 AND status = 'available'") == 1
    assert "only scheduled tasks can be started" in text(post_t("/maintenance/1/start"))


def test_academic_cannot_schedule_and_unknown_action_404(web):
    _, post = web("acad1")
    r = post("/maintenance", equipment_id="1", maintenance_type="routine", scheduled_date="2026-12-04")
    assert r.status_code == 403
    _, post_t = web("tech1")
    assert post_t("/maintenance/1/explode").status_code == 404


def test_overdue_filter_and_reports_page(web):
    c, _ = web("admin")
    assert c.get("/maintenance?overdue=true").status_code == 200
    r = c.get("/reports")
    assert "Availability rate" in text(r)
