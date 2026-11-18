
"""Integration tests for LEMMS booking requirements (REQ-02)."""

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


def test_past_booking_rejected(as_academic):
    """REQ-02 BR-B2: bookings cannot start in the past."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-11-30T10:00",
        "end_time": "2026-11-30T12:00"
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 422, response.get_json()
