"""Integration tests for LEMMS booking requirements (REQ-02)."""

from datetime import datetime

import pytest

pytestmark = pytest.mark.integration



def test_valid_booking(as_academic):
    """REQ-02: An academic can create a valid equipment booking."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-02T10:00",
        "end_time": "2026-12-02T12:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 201, response.get_json()


def test_overlapping_booking_rejected(as_academic):
    """REQ-02 BR-B5: overlapping bookings must be rejected."""

    first_booking = {
        "equipment_id": 1,
        "start_time": "2026-12-02T10:00",
        "end_time": "2026-12-02T12:00"
    }

    overlapping_booking = {
        "equipment_id": 1,
        "start_time": "2026-12-02T11:00",
        "end_time": "2026-12-02T13:00"
    }

    first_response = as_academic.post(
        "/api/bookings", json=first_booking
    )

    assert first_response.status_code == 201

    second_response = as_academic.post(
        "/api/bookings", json=overlapping_booking
    )

    assert second_response.status_code == 409


def test_booking_start_exactly_now(as_academic):
    """REQ-02 BR-B2: a booking starting exactly at the current time is valid."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-01T09:00",
        "end_time": "2026-12-01T10:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 201, response.get_json()


def test_past_booking_rejected(as_academic):
    """REQ-02 BR-B2: bookings cannot start in the past."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-11-30T10:00",
        "end_time": "2026-11-30T12:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 422, response.get_json()


def test_touching_bookings_allowed(as_academic):
    """REQ-02 BR-B5: touching bookings are allowed."""

    first_booking = {
        "equipment_id": 1,
        "start_time": "2026-12-02T10:00",
        "end_time": "2026-12-02T12:00"
    }

    second_booking = {
        "equipment_id": 1,
        "start_time": "2026-12-02T12:00",
        "end_time": "2026-12-02T14:00"
    }

    first_response = as_academic.post(
        "/api/bookings", json=first_booking
    )

    assert first_response.status_code == 201

    second_response = as_academic.post(
        "/api/bookings", json=second_booking
    )

    assert second_response.status_code == 201, second_response.get_json()



def test_out_of_service_equipment_cannot_be_booked(as_admin, as_academic):
    """REQ-02 BR-B4: out-of-service equipment cannot be booked."""

    status_response = as_admin.post(
        "/api/equipment/4/status",
        json={"status": "out_of_service"}
    )

    assert status_response.status_code == 200, status_response.get_json()

    booking = {
        "equipment_id": 4,
        "start_time": "2026-12-02T10:00",
        "end_time": "2026-12-02T12:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 409, response.get_json()



@pytest.mark.parametrize(
    "end_time, expected_status",
    [
        ("2026-12-03T10:29", 422),  # 29 min: reject
        ("2026-12-03T10:30", 201),  # 30 min: accept
        ("2026-12-03T10:31", 201),  # 31 min: accept
        ("2026-12-10T09:59", 201),  # 167h 59m: accept
        ("2026-12-10T10:00", 201),  # 168h: accept
        ("2026-12-10T10:01", 422),  # 168h 1m: reject
    ]
)
def test_booking_duration_boundaries(as_academic, end_time, expected_status):
    """REQ-02 BR-B3: booking duration must be 30 minutes to 168 hours."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-03T10:00",
        "end_time": end_time
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == expected_status, response.get_json()


@pytest.mark.parametrize(
    "start_time, end_time",
    [
        ("2026-12-03T14:00", "2026-12-03T14:00"),
        ("2026-12-03T14:00", "2026-12-03T13:00"),
    ]
)
def test_invalid_booking_time_order(as_academic, start_time, end_time):
    """REQ-02 BR-B1: booking start time must be before end time."""

    booking = {
        "equipment_id": 1,
        "start_time": start_time,
        "end_time": end_time
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 422, response.get_json()
    assert response.get_json()["error"]["details"]["rule"] == "BR-B1"


BOOKING_STATUS_TABLE = [
    ("academic", "available", 201),
    ("academic", "booked", 201),
    ("academic", "out_of_service", 409),
    ("academic", "under_maintenance", 409),
    ("technician", "available", 403),
]



@pytest.mark.parametrize(
    "role, equipment_status, expected_status",
    BOOKING_STATUS_TABLE
)
def test_booking_equipment_status_decision_table(
    as_admin, as_academic, as_tech, role, equipment_status, expected_status
):
    """REQ-02 BR-B4: booking outcomes depend on status and user role."""

    if equipment_status != "available":
        status_response = as_admin.post(
            "/api/equipment/4/status",
            json={"status": equipment_status}
        )

        assert status_response.status_code == 200, status_response.get_json()

    booking = {
        "equipment_id": 4,
        "start_time": "2026-12-03T10:00",
        "end_time": "2026-12-03T11:00"
    }

    booking_client = as_tech if role == "technician" else as_academic
    response = booking_client.post("/api/bookings", json=booking)

    assert response.status_code == expected_status, response.get_json()



@pytest.mark.parametrize(
    "equipment_status, overlap, expected_status",
    [
        ("available", False, 201),
        ("available", True, 409),
        ("booked", False, 201),
        ("booked", True, 409),
    ]
)
def test_booking_conflict_decision_table(
    as_admin, as_academic, equipment_status, overlap, expected_status
):
    """REQ-02 BR-B4/BR-B5: equipment status and booking conflicts."""

    if overlap:
        first_booking = {
            "equipment_id": 4,
            "start_time": "2026-12-03T10:00",
            "end_time": "2026-12-03T12:00"
        }

        first_response = as_academic.post(
            "/api/bookings", json=first_booking
        )

        assert first_response.status_code == 201, first_response.get_json()

    if equipment_status == "booked":
        status_response = as_admin.post(
            "/api/equipment/4/status",
            json={"status": "booked"}
        )

        assert status_response.status_code == 200, status_response.get_json()

    booking = {
        "equipment_id": 4,
        "start_time": "2026-12-03T11:00" if overlap else "2026-12-03T13:00",
        "end_time": "2026-12-03T14:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == expected_status, response.get_json()

def test_booking_owner_can_cancel(as_academic):
    """REQ-02 BR-B6: booking owners can cancel their bookings."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    create_response = as_academic.post(
        "/api/bookings",
        json=booking
    )

    assert create_response.status_code == 201, create_response.get_json()

    booking_id = create_response.get_json()["id"]

    cancel_response = as_academic.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert cancel_response.status_code == 200, cancel_response.get_json()

    cancelled_booking = cancel_response.get_json()

    assert cancelled_booking["status"] == "cancelled"


def test_other_academic_cannot_cancel_booking(login):
    """REQ-02 BR-B6: another academic cannot cancel someone else's booking."""

    academic1 = login("acad1")
    academic2 = login("acad2")

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    create_response = academic1.post(
        "/api/bookings",
        json=booking
    )

    assert create_response.status_code == 201, create_response.get_json()

    booking_id = create_response.get_json()["id"]

    cancel_response = academic2.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert cancel_response.status_code == 403, cancel_response.get_json()


def test_technician_cannot_create_booking(as_tech):
    """REQ-02: technicians cannot create bookings."""

    booking = {
        "equipment_id": 4,
        "start_time": "2026-12-03T10:00",
        "end_time": "2026-12-03T11:00"
    }

    response = as_tech.post("/api/bookings", json=booking)

    assert response.status_code == 403, response.get_json()


def test_admin_can_cancel_other_users_booking(as_admin, as_academic):
    """REQ-02 BR-B6: administrators can cancel another user's booking."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    create_response = as_academic.post(
        "/api/bookings",
        json=booking
    )

    assert create_response.status_code == 201, create_response.get_json()

    booking_id = create_response.get_json()["id"]

    cancel_response = as_admin.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert cancel_response.status_code == 200, cancel_response.get_json()


def test_past_booking_cannot_be_cancelled(as_academic, clock):
    """REQ-02 BR-B6: past bookings cannot be cancelled."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    create_response = as_academic.post(
        "/api/bookings",
        json=booking
    )

    assert create_response.status_code == 201, create_response.get_json()

    booking_id = create_response.get_json()["id"]

    clock.set(datetime(2026, 12, 5, 9, 0))

    cancel_response = as_academic.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert cancel_response.status_code == 409, cancel_response.get_json()

def test_booking_cannot_be_cancelled_twice(as_academic):
    """REQ-02 BR-B6: an already cancelled booking cannot be cancelled again."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    create_response = as_academic.post(
        "/api/bookings",
        json=booking
    )

    assert create_response.status_code == 201, create_response.get_json()

    booking_id = create_response.get_json()["id"]

    first_cancel = as_academic.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert first_cancel.status_code == 200, first_cancel.get_json()

    second_cancel = as_academic.post(
        f"/api/bookings/{booking_id}/cancel"
    )

    assert second_cancel.status_code == 409, second_cancel.get_json()