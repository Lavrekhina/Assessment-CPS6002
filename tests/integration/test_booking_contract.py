"""Kills mutation survivors in app/services/bookings.py (owner: Sofia, R04/R14).

Mutation analysis (3 Dec) left 142 of 381 bookings.py mutants alive (63%).
38 are equivalent (see docs/evidence/mutation-services-analysis.md). The other
104 showed five real gaps in the existing booking tests:

1. Error contract: tests checked the status code but not the message or
   details.rule, so a wrong or empty message reached the client unnoticed.
2. purpose: no test checked that the purpose is stored, or the 200-char limit.
3. list_bookings: no test checked WHO sees WHICH bookings. A mutant that
   inverted the permission check (academics see everyone's bookings) survived.
4. cancel boundary: a booking ending exactly now (end_time == now) is past;
   the "<= vs <" boundary was never tested.
5. Observability: nothing checked that the booking_created log event is written.
"""

import logging

import pytest

pytestmark = pytest.mark.integration

GOOD = {"equipment_id": 1, "start_time": "2026-12-02T10:00", "end_time": "2026-12-02T12:00"}


def book(client, **changes):
    return client.post("/api/bookings", json={**GOOD, **changes})


def error_of(resp, status):
    assert resp.status_code == status, resp.get_json()
    return resp.get_json()["error"]


# ---------- 1. error contract: exact message + rule for every booking rule ----------


@pytest.mark.parametrize(
    "changes, message, rule",
    [
        ({"end_time": "2026-12-02T10:00"}, "start_time must be before end_time.", "BR-B1"),
        (
            {"start_time": "2026-11-30T10:00", "end_time": "2026-11-30T12:00"},
            "Bookings cannot start in the past.",
            "BR-B2",
        ),
        ({"end_time": "2026-12-02T10:29"}, "Bookings must be at least 30 minutes long.", "BR-B3"),
        ({"end_time": "2026-12-09T10:01"}, "Bookings cannot be longer than 168 hours.", "BR-B3"),
    ],
    ids=["BR-B1", "BR-B2", "BR-B3-short", "BR-B3-long"],
)
def test_booking_window_errors_are_exact(as_academic, changes, message, rule):
    err = error_of(book(as_academic, **changes), 422)
    assert err["message"] == message
    assert err["details"] == {"rule": rule}


@pytest.mark.parametrize(
    "status, words",
    [("out_of_service", "out of service"), ("under_maintenance", "under maintenance")],
)
def test_unbookable_status_message_is_human_readable(as_admin, as_academic, status, words):
    """BR-B4: the status is shown with spaces, not as an internal code."""
    assert as_admin.post("/api/equipment/1/status", json={"status": status}).status_code == 200
    err = error_of(book(as_academic), 409)
    assert err["message"] == f"Equipment is {words} and cannot be booked."
    assert err["details"] == {"rule": "BR-B4"}


def test_conflict_names_the_conflicting_booking(as_academic):
    """BR-B5: the client is told which booking is in the way."""
    first = book(as_academic).get_json()["id"]
    err = error_of(book(as_academic, start_time="2026-12-02T11:00", end_time="2026-12-02T13:00"), 409)
    assert err["message"] == "Equipment is already booked for part of that time."
    assert err["details"] == {"rule": "BR-B5", "conflicting_booking_ids": [first]}


@pytest.mark.parametrize("bad_id", [1.5, "abc"], ids=["fraction", "text"])
def test_invalid_equipment_id_error_is_exact(as_academic, bad_id):
    """DEF-008: both rejection paths (fraction check and int() failure)."""
    err = error_of(book(as_academic, equipment_id=bad_id), 422)
    assert err["message"] == "equipment_id must be an integer."
    assert err["details"] == {"field": "equipment_id"}


def test_whole_number_float_id_is_accepted(as_academic):
    """DEF-008 rejects 1.5 but must still accept 1.0 (EP: integral float)."""
    resp = book(as_academic, equipment_id=1.0)
    assert resp.status_code == 201, resp.get_json()
    assert resp.get_json()["equipment_id"] == 1


@pytest.mark.parametrize("field", ["start_time", "end_time"])
def test_bad_datetime_names_the_field(as_academic, field):
    err = error_of(book(as_academic, **{field: "tomorrow"}), 422)
    assert err["details"] == {"field": field}


# ---------- 2. purpose: stored, optional, max 200 characters (BVA) ----------


def test_purpose_is_stored(as_academic):
    resp = book(as_academic, purpose="Calibration run")
    assert resp.get_json()["purpose"] == "Calibration run"


def test_purpose_defaults_to_empty(as_academic):
    assert book(as_academic).get_json()["purpose"] == ""


@pytest.mark.parametrize("length, status", [(200, 201), (201, 422)])
def test_purpose_length_boundary(as_academic, length, status):
    resp = book(as_academic, purpose="x" * length)
    assert resp.status_code == status, resp.get_json()
    if status == 422:
        assert resp.get_json()["error"]["details"]["field"] == "purpose"


# ---------- 3. list_bookings: who sees what (BR-B6 privacy, T08) ----------


def test_academic_sees_only_own_bookings_admin_sees_all(login, as_admin):
    acad1, acad2 = login("acad1"), login("acad2")
    mine = book(acad1).get_json()["id"]
    theirs = book(acad2, equipment_id=2).get_json()["id"]

    assert [b["id"] for b in acad1.get("/api/bookings").get_json()] == [mine]
    assert [b["id"] for b in acad2.get("/api/bookings").get_json()] == [theirs]
    assert sorted(b["id"] for b in as_admin.get("/api/bookings").get_json()) == sorted([mine, theirs])


def test_equipment_filter(as_academic):
    on_1 = book(as_academic).get_json()["id"]
    on_2 = book(as_academic, equipment_id=2).get_json()["id"]
    assert [b["id"] for b in as_academic.get("/api/bookings?equipment_id=2").get_json()] == [on_2]
    assert [b["id"] for b in as_academic.get("/api/bookings?equipment_id=1").get_json()] == [on_1]


def test_cancelled_bookings_hidden_unless_requested(as_academic, ctx, users):
    from app.services.bookings import list_bookings

    booking_id = book(as_academic).get_json()["id"]
    assert as_academic.post(f"/api/bookings/{booking_id}/cancel").status_code == 200

    assert as_academic.get("/api/bookings").get_json() == []
    shown = as_academic.get("/api/bookings?include_cancelled=true").get_json()
    assert [(b["id"], b["status"]) for b in shown] == [(booking_id, "cancelled")]
    # web.py calls list_bookings(user) without the flag: the default must hide cancelled.
    assert list_bookings(users["acad1"]) == []


# ---------- 4. cancel: exact errors and the end_time == now boundary ----------


def test_cancel_someone_elses_booking_error_is_exact(login):
    booking_id = book(login("acad1")).get_json()["id"]
    err = error_of(login("acad2").post(f"/api/bookings/{booking_id}/cancel"), 403)
    assert err["message"] == "You can only cancel your own bookings."
    assert err["details"] == {"rule": "BR-B6"}


def test_cancel_twice_error_is_exact(as_academic):
    booking_id = book(as_academic).get_json()["id"]
    as_academic.post(f"/api/bookings/{booking_id}/cancel")
    err = error_of(as_academic.post(f"/api/bookings/{booking_id}/cancel"), 409)
    assert err == {"code": "conflict", "message": "Booking is already cancelled."}


@pytest.mark.parametrize(
    "now_hour, now_minute, status",
    [(11, 59, 200), (12, 0, 409)],
    ids=["one-minute-before-end", "exactly-at-end"],
)
def test_cancel_boundary_at_end_time(as_academic, clock, now_hour, now_minute, status):
    """BR-B6 BVA: a booking that ends exactly now counts as past."""
    from datetime import datetime

    booking_id = book(as_academic).get_json()["id"]  # ends 2026-12-02T12:00
    clock.set(datetime(2026, 12, 2, now_hour, now_minute))
    resp = as_academic.post(f"/api/bookings/{booking_id}/cancel")
    assert resp.status_code == status, resp.get_json()
    if status == 409:
        err = resp.get_json()["error"]
        assert err["message"] == "Past bookings cannot be cancelled."
        assert err["details"] == {"rule": "BR-B6"}


def test_cancel_unknown_booking_error_is_exact(as_academic):
    err = error_of(as_academic.post("/api/bookings/9999/cancel"), 404)
    assert err["message"] == "Booking 9999 not found."


# ---------- 5. observability: booking_created is logged with its IDs ----------


class ListHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.records = []

    def emit(self, record):
        self.records.append(record)


def test_booking_created_event_is_logged(app, as_academic):
    handler = ListHandler()
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    try:
        booking_id = book(as_academic, equipment_id=3).get_json()["id"]
    finally:
        app.logger.removeHandler(handler)

    events = [r for r in handler.records if r.getMessage() == "booking_created"]
    assert len(events) == 1
    assert (events[0].booking_id, events[0].equipment_id) == (booking_id, 3)
