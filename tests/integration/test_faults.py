
"""Integration tests for LEMMS fault requirements."""

import pytest

pytestmark = pytest.mark.integration


def test_critical_fault_sets_equipment_out_of_service(as_academic):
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


def test_critical_fault_maintenance_recovery_allows_booking(
    as_academic, as_admin, as_tech
):
    """BR-F2/BR-M3/BR-B4: equipment can be booked after maintenance."""

    # Step 1: Report a critical fault
    fault = {
        "equipment_id": 1,
        "description": "The laboratory equipment has completely stopped working.",
        "severity": "critical"
    }

    fault_response = as_academic.post("/api/faults", json=fault)
    assert fault_response.status_code == 201, fault_response.get_json()

    # Equipment should now be out of service
    equipment_response = as_academic.get("/api/equipment/1")
    assert equipment_response.status_code == 200
    assert equipment_response.get_json()["status"] == "out_of_service"

    # Step 2: Attempt to book the faulty equipment
    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-04T10:00",
        "end_time": "2026-12-04T12:00"
    }

    rejected_booking = as_academic.post("/api/bookings", json=booking)
    assert rejected_booking.status_code == 409, rejected_booking.get_json()

    # Step 3: Schedule a repair
    maintenance_data = {
        "equipment_id": 1,
        "maintenance_type": "repair",
        "scheduled_date": "2026-12-02"
    }

    schedule_response = as_admin.post(
        "/api/maintenance", json=maintenance_data
    )
    assert schedule_response.status_code == 201, schedule_response.get_json()

    task_id = schedule_response.get_json()["id"]

    # Step 4: Assign the repair to a technician
    technician_response = as_tech.get("/api/me")
    assert technician_response.status_code == 200, technician_response.get_json()

    technician_id = technician_response.get_json()["id"]

    assign_response = as_admin.post(
        f"/api/maintenance/{task_id}/assign",
        json={"technician_id": technician_id}
    )
    assert assign_response.status_code == 200, assign_response.get_json()

    # Step 5: Technician starts the repair
    start_response = as_tech.post(
        f"/api/maintenance/{task_id}/start"
    )
    assert start_response.status_code == 200, start_response.get_json()
    assert start_response.get_json()["status"] == "in_progress"

    equipment_response = as_academic.get("/api/equipment/1")
    assert equipment_response.get_json()["status"] == "under_maintenance"

    # Step 6: Technician completes the repair
    complete_response = as_tech.post(
        f"/api/maintenance/{task_id}/complete",
        json={"notes": "Repair completed and equipment tested."}
    )
    assert complete_response.status_code == 200, complete_response.get_json()
    assert complete_response.get_json()["status"] == "completed"

    # Equipment should be available again
    equipment_response = as_academic.get("/api/equipment/1")
    assert equipment_response.get_json()["status"] == "available"

    # Step 7: Booking should now succeed
    successful_booking = as_academic.post("/api/bookings", json=booking)
    assert successful_booking.status_code == 201, successful_booking.get_json()


