"""Regression tests for DEF-008 fault equipment ID validation."""

import pytest

from app.db import get_db


@pytest.mark.regression
@pytest.mark.parametrize("invalid_id", [1.9, True])
def test_fault_rejects_invalid_equipment_id(
    app, as_academic, invalid_id
):
    """DEF-008: Invalid IDs must not create faults or change equipment status."""

    with app.app_context():
        db = get_db()
        before = db.execute("SELECT COUNT(*) FROM faults").fetchone()[0]
        status_before = db.execute(
            "SELECT status FROM equipment WHERE id = 1"
        ).fetchone()[0]

    fault = {
        "equipment_id": invalid_id,
        "description": "Equipment has completely stopped working.",
        "severity": "critical",
    }

    response = as_academic.post("/api/faults", json=fault)

    assert response.status_code == 422, response.get_json()
    assert response.is_json
    assert response.get_json()["error"]["code"] == "validation_error"

    with app.app_context():
        db = get_db()
        after = db.execute("SELECT COUNT(*) FROM faults").fetchone()[0]
        status_after = db.execute(
            "SELECT status FROM equipment WHERE id = 1"
        ).fetchone()[0]

    assert before == after
    assert status_before == status_after
