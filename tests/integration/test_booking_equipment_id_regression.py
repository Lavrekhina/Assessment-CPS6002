"""Regression tests for booking equipment ID validation."""

import pytest

from app.db import get_db


@pytest.mark.regression
@pytest.mark.parametrize("invalid_id", [1.9, True])
def test_booking_rejects_invalid_equipment_id(
    app, as_academic, invalid_id
):
    """DEF-008, REQ-08: invalid IDs must not create bookings."""

    with app.app_context():
        before = get_db().execute(
            "SELECT COUNT(*) FROM bookings"
        ).fetchone()[0]

    booking = {
        "equipment_id": invalid_id,
        "start_time": "2026-12-05T10:00",
        "end_time": "2026-12-05T12:00",
    }

    response = as_academic.post("/api/bookings", json=booking)

    assert response.status_code == 422, response.get_json()
    assert response.is_json
    assert response.get_json()["error"]["code"] == "validation_error"

    with app.app_context():
        after = get_db().execute(
            "SELECT COUNT(*) FROM bookings"
        ).fetchone()[0]

    assert before == after
