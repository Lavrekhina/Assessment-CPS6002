"""Regression tests for exploratory usability defects."""

import pytest

pytestmark = pytest.mark.integration


@pytest.mark.parametrize(
    "status, expected_bookable",
    [
        ("available", True),
        ("booked", True),
        ("under_maintenance", False),
        ("out_of_service", False),
    ],
)
def test_booking_form_respects_equipment_status(
    app, as_academic, status, expected_bookable
):
    """Q3-USE-002 (#60): booking controls must respect BR-B4."""
    from app.db import get_db

    with app.app_context():
        db = get_db()
        db.execute(
            "UPDATE equipment SET status = ? WHERE id = ?",
            (status, 1),
        )
        db.commit()

    response = as_academic.get("/equipment/1")
    assert response.status_code == 200

    html = response.get_data(as_text=True)
    assert f"status-{status}" in html

    booking_form_present = 'id="start_time"' in html

    assert booking_form_present == expected_bookable, (
        f"Unexpected booking form visibility for status: {status}"
    )


@pytest.mark.parametrize(
    "end_time",
    ["2026-12-02T10:00", "2026-12-02T11:00"],
    ids=["reversed-times", "equal-times"],
)
def test_def009_booking_validation_message(as_academic, end_time):
    """DEF-009 (#59): invalid booking times need clear browser feedback."""
    assert as_academic.get("/equipment/1").status_code == 200

    with as_academic.session_transaction() as session:
        token = session["csrf_token"]

    response = as_academic.post(
        "/equipment/1/book",
        data={
            "csrf_token": token,
            "start_time": "2026-12-02T11:00",
            "end_time": end_time,
            "purpose": "DEF-009 regression",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert as_academic.get("/api/bookings").get_json() == []

    html = response.get_data(as_text=True)
    assert "The booking end time must be later than the start time." in html
    assert "start_time must be before end_time." not in html


def test_def009_valid_booking_remains_functional(as_academic):
    """DEF-009 (#59): valid browser bookings must remain functional."""
    assert as_academic.get("/equipment/1").status_code == 200

    with as_academic.session_transaction() as session:
        token = session["csrf_token"]

    response = as_academic.post(
        "/equipment/1/book",
        data={
            "csrf_token": token,
            "start_time": "2026-12-02T11:00",
            "end_time": "2026-12-02T12:00",
            "purpose": "DEF-009 valid booking",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "Booking confirmed." in response.get_data(as_text=True)

    bookings = as_academic.get("/api/bookings").get_json()
    assert len(bookings) == 1
    assert bookings[0]["equipment_id"] == 1
