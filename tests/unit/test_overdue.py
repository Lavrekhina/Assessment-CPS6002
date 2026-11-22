"""Q1 unit/component tests for overdue maintenance (owner: Sofia, issue #11).

Rule BR-M4: a task is overdue when scheduled_date < today AND status != completed.
Techniques: BVA around "today" (yesterday / today / tomorrow) combined with a
decision table on status, plus a component test that moves the injected
clock forward to show a task becoming overdue over time.
"""
from datetime import date, datetime

import pytest

from app.services import maintenance
from app.services.maintenance import is_overdue

pytestmark = pytest.mark.unit

TODAY = date(2026, 12, 1)


@pytest.mark.parametrize(
    "scheduled, status, expected",
    [
        ("2026-11-30", "scheduled", True),     # boundary: yesterday -> overdue
        ("2026-12-01", "scheduled", False),    # boundary: today -> NOT overdue yet
        ("2026-12-02", "scheduled", False),    # boundary: tomorrow
        ("2026-11-30", "in_progress", True),   # started but late still counts
        ("2026-11-30", "completed", False),    # completed is never overdue
        ("2025-01-01", "completed", False),    # ...even if very old
        ("2025-01-01", "scheduled", True),     # far past
    ],
)
def test_is_overdue_decision_table(scheduled, status, expected):
    task = {"scheduled_date": scheduled, "status": status}
    assert is_overdue(task, TODAY) is expected


def test_task_becomes_overdue_as_clock_moves(ctx, clock, users):
    """Component test with the injected clock (fixture default: 2026-12-01 09:00)."""
    task = maintenance.schedule_maintenance(
        {"equipment_id": 1, "maintenance_type": "routine", "scheduled_date": "2026-12-03",
         "technician_id": users["tech1"]["id"]}
    )
    assert task["overdue"] is False                        # 2 days before

    clock.set(datetime(2026, 12, 3, 23, 59))               # last minute of the scheduled day
    assert maintenance.get_task(task["id"])["overdue"] is False

    clock.set(datetime(2026, 12, 4, 0, 0))                 # first minute of the next day
    assert maintenance.get_task(task["id"])["overdue"] is True
    assert [t["id"] for t in maintenance.list_tasks(overdue_only=True)] == [task["id"]]


def test_completed_task_never_overdue_over_time(ctx, clock, users):
    tech = {"id": users["tech1"]["id"], "role": "technician"}
    task = maintenance.schedule_maintenance(
        {"equipment_id": 2, "maintenance_type": "repair", "scheduled_date": "2026-12-01",
         "technician_id": tech["id"]}
    )
    maintenance.start_maintenance(tech, task["id"])
    maintenance.complete_maintenance(tech, task["id"], "Replaced the drive belt")
    clock.set(datetime(2027, 6, 1, 9, 0))                  # six months later
    assert maintenance.get_task(task["id"])["overdue"] is False
    assert maintenance.list_tasks(overdue_only=True) == []
