"""Fault reporting (requirement 3).

Business rules
--------------
BR-F1  Description 10-1000 characters; severity in low/medium/high/critical.
BR-F2  A *critical* fault automatically takes available/booked equipment out of service.
BR-F3  Fault status moves open -> in_progress -> resolved (open -> resolved also allowed).
       Resolved faults cannot be reopened through this API.
BR-F4  Resolving requires resolution notes (min 5 characters).
"""
from flask import current_app

from ..db import get_db
from ..errors import NotFoundError, ValidationError
from ..validation import fmt_dt, require_fields, validate_choice, validate_string
from .equipment import get_equipment, set_status
from .status import can_transition

SEVERITIES = ("low", "medium", "high", "critical")
FAULT_STATUSES = ("open", "in_progress", "resolved")
FAULT_TRANSITIONS = {
    "open": {"in_progress", "resolved"},
    "in_progress": {"resolved"},
    "resolved": set(),
}


def get_fault(fault_id):
    row = get_db().execute("SELECT * FROM faults WHERE id = ?", (fault_id,)).fetchone()
    if row is None:
        raise NotFoundError(f"Fault {fault_id} not found.")
    return dict(row)


def report_fault(user, data):
    require_fields(data, ["equipment_id", "description", "severity"])
    try:
        equipment_id = int(data["equipment_id"])
    except (TypeError, ValueError):
        raise ValidationError("equipment_id must be a number.", {"field": "equipment_id"}) from None
    description = validate_string(data["description"], "description", 10, 1000)
    severity = validate_choice(data["severity"], "severity", SEVERITIES)
    equipment = get_equipment(equipment_id)

    db = get_db()
    now = fmt_dt(current_app.config["CLOCK"]())
    cur = db.execute(
        "INSERT INTO faults (equipment_id, reported_by, description, severity, status, created_at)"
        " VALUES (?, ?, ?, ?, 'open', ?)",
        (equipment_id, user["id"], description, severity, now),
    )
    if severity == "critical" and can_transition(equipment["status"], "out_of_service"):
        set_status(equipment_id, "out_of_service", commit=False)
    db.commit()
    current_app.logger.info(
        "fault_reported",
        extra={"fault_id": cur.lastrowid, "equipment_id": equipment_id, "severity": severity},
    )
    return get_fault(cur.lastrowid)


def update_fault(fault_id, data):
    fault = get_fault(fault_id)
    new_status = validate_choice(data.get("status"), "status", FAULT_STATUSES)
    if new_status not in FAULT_TRANSITIONS[fault["status"]]:
        raise ValidationError(
            f"Cannot change fault from '{fault['status']}' to '{new_status}'.", {"rule": "BR-F3"}
        )
    notes = data.get("resolution_notes", "") or ""
    resolved_at = None
    if new_status == "resolved":
        notes = validate_string(notes, "resolution_notes", 5, 1000)
        resolved_at = fmt_dt(current_app.config["CLOCK"]())
    db = get_db()
    db.execute(
        "UPDATE faults SET status = ?, resolution_notes = ?, resolved_at = ? WHERE id = ?",
        (new_status, notes, resolved_at, fault_id),
    )
    db.commit()
    return get_fault(fault_id)


def list_faults(status=None, equipment_id=None):
    sql = (
        "SELECT f.*, e.name AS equipment_name, e.asset_tag, u.full_name AS reporter "
        "FROM faults f JOIN equipment e ON e.id = f.equipment_id JOIN users u ON u.id = f.reported_by WHERE 1=1"
    )
    params = []
    if status:
        validate_choice(status, "status", FAULT_STATUSES)
        sql += " AND f.status = ?"
        params.append(status)
    if equipment_id is not None:
        sql += " AND f.equipment_id = ?"
        params.append(equipment_id)
    sql += " ORDER BY f.created_at DESC"
    return [dict(r) for r in get_db().execute(sql, params)]
