"""Regression tests for DEF-008 maintenance equipment ID validation."""

import pytest

from app.db import get_db


@pytest.mark.regression
@pytest.mark.parametrize("invalid_id", [1.9, True])
def test_maintenance_rejects_invalid_equipment_id(
    app, as_admin, invalid_id
):
    """DEF-008: Invalid equipment IDs must not create maintenance tasks."""

    with app.app_context():
        before = get_db().execute(
            "SELECT COUNT(*) FROM maintenance"
        ).fetchone()[0]

    maintenance = {
        "equipment_id": invalid_id,
        "maintenance_type": "repair",
        "scheduled_date": "2026-12-02",
    }

    response = as_admin.post(
        "/api/maintenance", json=maintenance
    )

    assert response.status_code == 422, response.get_json()
    assert response.is_json
    assert response.get_json()["error"]["code"] == "validation_error"

    with app.app_context():
        after = get_db().execute(
            "SELECT COUNT(*) FROM maintenance"
        ).fetchone()[0]

    assert before == after
