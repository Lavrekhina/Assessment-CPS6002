"""Kills mutation survivors in app/services/maintenance.py (owner: Sofia, R04/R09/R14).

Mutation analysis (8 Dec) left 152 of 384 maintenance.py mutants alive. 29 are
equivalent (SQL keyword case, sqlite Row key case, field names for dates already
stored in the DB, `.get` defaults that behave identically). The other 123 showed:

1. Error contract: messages, rule IDs (BR-M1, BR-M2, BR-M5) and field names never asserted.
2. notes never checked: not stored, default, 500-character limit, kept on completion.
3. BR-M5 permissions: no test had an ADMIN start a technician's task, or a technician
   start an UNASSIGNED task (a mutant letting any technician start it survived).
4. Filters: no test filtered the task list by status or technician.
5. R09 partial writes: start/complete change the equipment status, then the task. A
   mutant that commits the first write early survived, because nothing tested a failure
   of the second write. The fault-injection tests below make that write fail on purpose.
"""

import sqlite3

import pytest

pytestmark = pytest.mark.integration

TASK = {"equipment_id": 3, "maintenance_type": "routine", "scheduled_date": "2026-12-05"}


def schedule(client, **changes):
    return client.post("/api/maintenance", json={**TASK, **changes})


def error_of(resp, status):
    assert resp.status_code == status, resp.get_json()
    return resp.get_json()["error"]


# ---------- 1. scheduling: exact errors (BR-M1, BR-M2, field names) ----------


@pytest.mark.parametrize(
    "changes, message, details",
    [
        ({"scheduled_date": "2026-11-30"}, "scheduled_date cannot be in the past.", {"rule": "BR-M1"}),
        ({"technician_id": "abc"}, "technician_id must be a number.", {"field": "technician_id"}),
        ({"technician_id": 9999}, "Assigned user must be a technician.", {"rule": "BR-M2"}),
    ],
    ids=["BR-M1-past-date", "technician-not-a-number", "technician-unknown-id"],
)
def test_schedule_errors_are_exact(as_admin, changes, message, details):
    err = error_of(schedule(as_admin, **changes), 422)
    assert err["message"] == message
    assert err["details"] == details


def test_schedule_rejects_non_technician_assignee(as_admin, users):
    """BR-M2: an academic cannot be assigned to a maintenance task."""
    err = error_of(schedule(as_admin, technician_id=users["acad1"]["id"]), 422)
    assert err == {
        "code": "validation_error",
        "message": "Assigned user must be a technician.",
        "details": {"rule": "BR-M2"},
    }


@pytest.mark.parametrize(
    "changes, field",
    [
        ({"equipment_id": "abc"}, "equipment_id"),
        ({"maintenance_type": "cleaning"}, "maintenance_type"),
        ({"scheduled_date": "next week"}, "scheduled_date"),
    ],
)
def test_schedule_names_the_invalid_field(as_admin, changes, field):
    assert error_of(schedule(as_admin, **changes), 422)["details"] == {"field": field}


def test_empty_technician_means_unassigned(as_admin):
    resp = schedule(as_admin, technician_id="")
    assert resp.status_code == 201, resp.get_json()
    assert resp.get_json()["technician_id"] is None


# ---------- 2. notes: stored, default, 500-character limit (BVA) ----------


def test_notes_are_stored_and_default_to_empty(as_admin):
    assert schedule(as_admin, notes="Check belts").get_json()["notes"] == "Check belts"
    assert schedule(as_admin, scheduled_date="2026-12-06").get_json()["notes"] == ""


@pytest.mark.parametrize("length, status", [(500, 201), (501, 422)])
def test_notes_length_boundary(as_admin, length, status):
    resp = schedule(as_admin, notes="x" * length)
    assert resp.status_code == status, resp.get_json()
    if status == 422:
        assert resp.get_json()["error"]["details"] == {"field": "notes"}


# ---------- 3. assign: exact errors ----------


def scheduled_task(client, users, **changes):
    resp = schedule(client, technician_id=users["tech1"]["id"], **changes)
    assert resp.status_code == 201, resp.get_json()
    return resp.get_json()["id"]


def test_assign_requires_a_technician(as_admin, users):
    task_id = scheduled_task(as_admin, users)
    err = error_of(as_admin.post(f"/api/maintenance/{task_id}/assign", json={}), 422)
    assert err["message"] == "technician_id is required."
    assert err["details"] == {"field": "technician_id"}


def test_completed_task_cannot_be_reassigned(as_admin, login, users):
    task_id = scheduled_task(as_admin, users)
    tech = login("tech1")
    assert tech.post(f"/api/maintenance/{task_id}/start").status_code == 200
    assert tech.post(f"/api/maintenance/{task_id}/complete", json={}).status_code == 200
    err = error_of(
        as_admin.post(f"/api/maintenance/{task_id}/assign", json={"technician_id": users["tech2"]["id"]}), 409
    )
    assert err["message"] == "Cannot reassign a completed task."


def test_unknown_task_error_is_exact(as_admin):
    err = error_of(as_admin.post("/api/maintenance/9999/start"), 404)
    assert err["message"] == "Maintenance task 9999 not found."


# ---------- 4. BR-M5: who may start a task ----------


def test_admin_may_start_a_technicians_task(as_admin, users):
    task_id = scheduled_task(as_admin, users)
    resp = as_admin.post(f"/api/maintenance/{task_id}/start")
    assert resp.status_code == 200, resp.get_json()
    assert resp.get_json()["status"] == "in_progress"


@pytest.mark.parametrize("assignee", [None, "tech1"], ids=["unassigned-task", "someone-elses-task"])
def test_only_the_assigned_technician_may_start(as_admin, login, users, assignee):
    changes = {"technician_id": users[assignee]["id"]} if assignee else {}
    task_id = schedule(as_admin, **changes).get_json()["id"]
    other = login("tech2" if assignee else "tech1")
    err = error_of(other.post(f"/api/maintenance/{task_id}/start"), 403)
    assert err["message"] == "Only the assigned technician can update this task."
    assert err["details"] == {"rule": "BR-M5"}


def test_start_when_equipment_already_under_maintenance(as_admin, users):
    """BR-M3: starting must not try to set a status the equipment already has."""
    assert as_admin.post("/api/equipment/3/status", json={"status": "under_maintenance"}).status_code == 200
    task_id = scheduled_task(as_admin, users)
    resp = as_admin.post(f"/api/maintenance/{task_id}/start")
    assert resp.status_code == 200, resp.get_json()


# ---------- 5. complete: errors and notes ----------


def started_task(as_admin, users, **changes):
    task_id = scheduled_task(as_admin, users, **changes)
    assert as_admin.post(f"/api/maintenance/{task_id}/start").status_code == 200
    return task_id


def test_only_in_progress_tasks_can_be_completed(as_admin, users):
    task_id = scheduled_task(as_admin, users)
    err = error_of(as_admin.post(f"/api/maintenance/{task_id}/complete", json={}), 409)
    assert err["message"] == "Only in-progress tasks can be completed."


@pytest.mark.parametrize(
    "scheduled_notes, completion_notes, stored",
    [
        ("Check belts", "Belts replaced", "Belts replaced"),
        ("Check belts", "", "Check belts"),
        ("", "", ""),
        ("", "y" * 300, "y" * 300),
    ],
    ids=["new-notes", "keeps-scheduled-notes", "no-notes", "300-chars"],
)
def test_completion_notes(as_admin, users, scheduled_notes, completion_notes, stored):
    task_id = started_task(as_admin, users, notes=scheduled_notes)
    resp = as_admin.post(f"/api/maintenance/{task_id}/complete", json={"notes": completion_notes})
    assert resp.status_code == 200, resp.get_json()
    assert resp.get_json()["notes"] == stored


def test_completion_notes_limit(as_admin, users):
    task_id = started_task(as_admin, users)
    err = error_of(as_admin.post(f"/api/maintenance/{task_id}/complete", json={"notes": "z" * 501}), 422)
    assert err["details"] == {"field": "notes"}


def test_complete_default_notes_service(ctx, users):
    """The service default (notes="") keeps the task's own notes empty."""
    from app.services import maintenance as m

    task = m.schedule_maintenance({**TASK, "technician_id": users["tech1"]["id"]})
    m.start_maintenance(users["admin"], task["id"])
    assert m.complete_maintenance(users["admin"], task["id"])["notes"] == ""


# ---------- 6. list filters ----------


def test_list_filters_by_status(as_admin, users):
    waiting = scheduled_task(as_admin, users)
    started = started_task(as_admin, users, scheduled_date="2026-12-06")
    ids = lambda q: [t["id"] for t in as_admin.get(f"/api/maintenance{q}").get_json()]  # noqa: E731
    assert ids("?status=scheduled") == [waiting]
    assert ids("?status=in_progress") == [started]
    assert sorted(ids("")) == sorted([waiting, started])


def test_list_rejects_unknown_status(as_admin):
    assert error_of(as_admin.get("/api/maintenance?status=done"), 422)["details"] == {"field": "status"}


def test_list_filters_by_technician_and_default_includes_all(ctx, users):
    from app.services import maintenance as m

    mine = m.schedule_maintenance({**TASK, "technician_id": users["tech1"]["id"]})["id"]
    theirs = m.schedule_maintenance({**TASK, "technician_id": users["tech2"]["id"]})["id"]
    assert [t["id"] for t in m.list_tasks(technician_id=users["tech1"]["id"])] == [mine]
    assert sorted(t["id"] for t in m.list_tasks()) == sorted([mine, theirs])


# ---------- 7. R09 fault injection: no partial write ----------


class FailingTaskUpdate:
    """Wraps the DB connection and fails the second write (the maintenance UPDATE)."""

    def __init__(self, db):
        self.db = db

    def execute(self, sql, *args):
        if sql.lstrip().upper().startswith("UPDATE MAINTENANCE"):
            raise sqlite3.OperationalError("injected failure")
        return self.db.execute(sql, *args)

    def commit(self):
        self.db.commit()


def committed_status(app):
    with sqlite3.connect(app.config["DATABASE"]) as con:
        return con.execute("SELECT status FROM equipment WHERE id = 3").fetchone()[0]


@pytest.mark.parametrize("step, before", [("start", "available"), ("complete", "under_maintenance")])
def test_failed_task_update_leaves_equipment_unchanged(app, monkeypatch, step, before):
    """R09: if the task update fails, the equipment status change must not be committed."""
    from app.db import get_db
    from app.services import maintenance as m

    with app.app_context():
        user = dict(get_db().execute("SELECT * FROM users WHERE username = 'admin'").fetchone())
        task = m.schedule_maintenance(dict(TASK))
        if step == "complete":
            m.start_maintenance(user, task["id"])
        monkeypatch.setattr(m, "get_db", lambda: FailingTaskUpdate(get_db()))
        action = m.start_maintenance if step == "start" else m.complete_maintenance
        with pytest.raises(sqlite3.OperationalError, match="injected failure"):
            action(user, task["id"])
    assert committed_status(app) == before
