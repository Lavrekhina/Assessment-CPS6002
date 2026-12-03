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
