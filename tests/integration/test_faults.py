
"""Integration tests for LEMMS fault requirements."""

import pytest

pytestmark = pytest.mark.integration


def test_critical_fault_sets_equipment_out_of_service(as_academic, as_admin):
    """BR-F2: a critical fault makes equipment unavailable."""

    fault = {
        "equipment_id": 1,
        "description": "The laboratory equipment has completely stopped working.",
        "severity": "critical"
    }

    response = as_academic.post(
        "/api/faults",
        json=fault
    )

    assert response.status_code == 201, response.get_json()

    reported_fault = response.get_json()

    assert reported_fault["status"] == "open"


    equipment_response = as_academic.get("/api/equipment/1")

    assert equipment_response.status_code == 200, equipment_response.get_json()

    equipment = equipment_response.get_json()

    assert equipment["status"] == "out_of_service"


    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    booking_response = as_academic.post(
        "/api/bookings",
        json=booking
    )

    assert booking_response.status_code == 409, booking_response.get_json()
