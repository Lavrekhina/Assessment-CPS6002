"""Regression tests for booking equipment ID validation."""

import pytest


@pytest.mark.regression
def test_booking_rejects_fractional_equipment_id(as_academic):
    """DEF-008, REQ-08: fractional equipment IDs must be rejected."""

    booking = {
        "equipment_id": 1.9,
        "start_time": "2026-12-05T10:00",
        "end_time": "2026-12-05T12:00",
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 422, response.get_json()
    assert response.is_json
    assert response.get_json()["error"]["code"] == "validation_error"