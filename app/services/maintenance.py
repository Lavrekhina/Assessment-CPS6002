"""Maintenance management (requirement 4).

Business rules
--------------
BR-M1  scheduled_date must be today or later when scheduling.
BR-M2  Only users with the technician role can be assigned.
BR-M3  Status flow: scheduled -> in_progress -> completed.
       Starting work puts the equipment under_maintenance;
       completing it returns the equipment to available.
BR-M4  A task is overdue when scheduled_date < today and it is not completed.
BR-M5  Only the assigned technician (or an admin) may start/complete a task.
"""
from flask import current_app

from ..auth import can
from ..db import get_db
from ..errors import ConflictError, NotFoundError, PermissionDenied, ValidationError
from ..validation import fmt_dt, parse_date, require_fields, validate_choice, validate_string
from .equipment import get_equipment, set_status

MAINTENANCE_TYPES = ("routine", "repair", "calibration")
MAINTENANCE_STATUSES = ("scheduled", "in_progress", "completed")


def _today():
    return current_app.config["CLOCK"]().date()


def is_overdue(task, today):
    return task["status"] != "completed" and parse_date(task["scheduled_date"], "scheduled_date") < today


def get_task(task_id):
    row = get_db().execute("SELECT * FROM maintenance WHERE id = ?", (task_id,)).fetchone()
    if row is None:
        raise NotFoundError(f"Maintenance task {task_id} not found.")
    task = dict(row)
    task["overdue"] = is_overdue(task, _today())
    return task


def _check_technician(technician_id):
    if technician_id in (None, ""):
        return None
    try:
        technician_id = int(technician_id)
    except (TypeError, ValueError):
        raise ValidationError("technician_id must be a number.", {"field": "technician_id"}) from None
    row = get_db().execute("SELECT role FROM users WHERE id = ?", (technician_id,)).fetchone()
    if row is None or row["role"] != "technician":
        raise ValidationError("Assigned user must be a technician.", {"rule": "BR-M2"})
    return technician_id


def schedule_maintenance(data):
    require_fields(data, ["equipment_id", "maintenance_type", "scheduled_date"])
    try:
        equipment_id = int(data["equipment_id"])
    except (TypeError, ValueError):
        raise ValidationError("equipment_id must be a number.", {"field": "equipment_id"}) from None
    get_equipment(equipment_id)
    mtype = validate_choice(data["maintenance_type"], "maintenance_type", MAINTENANCE_TYPES)
    scheduled = parse_date(data["scheduled_date"], "scheduled_date")
    if scheduled < _today():
        raise ValidationError("scheduled_date cannot be in the past.", {"rule": "BR-M1"})
    technician_id = _check_technician(data.get("technician_id"))
    notes = validate_string(data.get("notes", "") or "", "notes", 0, 500)
    db = get_db()
    cur = db.execute(
        "INSERT INTO maintenance (equipment_id, technician_id, maintenance_type, scheduled_date, status, notes)"
        " VALUES (?, ?, ?, ?, 'scheduled', ?)",
        (equipment_id, technician_id, mtype, scheduled.isoformat(), notes),
    )
    db.commit()
    return get_task(cur.lastrowid)


def assign_technician(task_id, technician_id):
    task = get_task(task_id)
    if task["status"] == "completed":
        raise ConflictError("Cannot reassign a completed task.")
    technician_id = _check_technician(technician_id)
    if technician_id is None:
        raise ValidationError("technician_id is required.", {"field": "technician_id"})
    db = get_db()
    db.execute("UPDATE maintenance SET technician_id = ? WHERE id = ?", (technician_id, task_id))
    db.commit()
    return get_task(task_id)


def _check_actor(user, task):
    if user["role"] == "admin":
        return
    if not can(user, "maintenance:progress") or task["technician_id"] != user["id"]:
        raise PermissionDenied("Only the assigned technician can update this task.", {"rule": "BR-M5"})


def start_maintenance(user, task_id):
    task = get_task(task_id)
    _check_actor(user, task)
    if task["status"] != "scheduled":
        raise ConflictError(f"Task is {task['status']}; only scheduled tasks can be started.")
    equipment = get_equipment(task["equipment_id"])
    db = get_db()
    if equipment["status"] != "under_maintenance":
        set_status(task["equipment_id"], "under_maintenance", commit=False)
    db.execute("UPDATE maintenance SET status = 'in_progress' WHERE id = ?", (task_id,))
    db.commit()
    return get_task(task_id)


def complete_maintenance(user, task_id, notes=""):
    task = get_task(task_id)
    _check_actor(user, task)
    if task["status"] != "in_progress":
        raise ConflictError("Only in-progress tasks can be completed.")
    db = get_db()
    set_status(task["equipment_id"], "available", commit=False)
    db.execute(
        "UPDATE maintenance SET status = 'completed', completed_at = ?, notes = ? WHERE id = ?",
        (
            fmt_dt(current_app.config["CLOCK"]()),
            validate_string(notes or task["notes"], "notes", 0, 500),
            task_id,
        ),
    )
    db.commit()
    return get_task(task_id)


def list_tasks(status=None, overdue_only=False, technician_id=None):
    sql = (
        "SELECT m.*, e.name AS equipment_name, e.asset_tag, u.full_name AS technician_name "
        "FROM maintenance m JOIN equipment e ON e.id = m.equipment_id "
        "LEFT JOIN users u ON u.id = m.technician_id WHERE 1=1"
    )
    params = []
    if status:
        validate_choice(status, "status", MAINTENANCE_STATUSES)
        sql += " AND m.status = ?"
        params.append(status)
    if technician_id is not None:
        sql += " AND m.technician_id = ?"
        params.append(technician_id)
    sql += " ORDER BY m.scheduled_date"
    today = _today()
    tasks = []
    for r in get_db().execute(sql, params):
        t = dict(r)
        t["overdue"] = is_overdue(t, today)
        if not overdue_only or t["overdue"]:
            tasks.append(t)
    return tasks
