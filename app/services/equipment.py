"""Equipment inventory (requirements 1 and 5)."""
import sqlite3

from flask import current_app

from ..db import get_db
from ..errors import ConflictError, NotFoundError
from ..validation import (
    fmt_dt,
    require_fields,
    validate_asset_tag,
    validate_choice,
    validate_string,
)
from .status import STATUSES, check_transition


def _now():
    return fmt_dt(current_app.config["CLOCK"]())


def get_equipment(equipment_id):
    row = get_db().execute("SELECT * FROM equipment WHERE id = ?", (equipment_id,)).fetchone()
    if row is None:
        raise NotFoundError(f"Equipment {equipment_id} not found.")
    return dict(row)


def create_equipment(data):
    require_fields(data, ["asset_tag", "name", "location"])
    asset_tag = validate_asset_tag(data["asset_tag"])
    name = validate_string(data["name"], "name", 1, 100)
    location = validate_string(data["location"], "location", 1, 100)
    description = validate_string(data.get("description", "") or "", "description", 0, 500)
    now = _now()
    db = get_db()
    try:
        cur = db.execute(
            "INSERT INTO equipment (asset_tag, name, description, location, status, created_at, updated_at)"
            " VALUES (?, ?, ?, ?, 'available', ?, ?)",
            (asset_tag, name, description, location, now, now),
        )
        db.commit()
    except sqlite3.IntegrityError:
        raise ConflictError(f"Asset tag {asset_tag} already exists.") from None
    current_app.logger.info("equipment_created", extra={"equipment_id": cur.lastrowid})
    return get_equipment(cur.lastrowid)


def update_equipment(equipment_id, data):
    existing = get_equipment(equipment_id)
    fields = {}
    if "name" in data:
        fields["name"] = validate_string(data["name"], "name", 1, 100)
    if "location" in data:
        fields["location"] = validate_string(data["location"], "location", 1, 100)
    if "description" in data:
        fields["description"] = validate_string(data["description"] or "", "description", 0, 500)
    if "asset_tag" in data:
        fields["asset_tag"] = validate_asset_tag(data["asset_tag"])
    if not fields:
        return existing
    fields["updated_at"] = _now()
    assignments = ", ".join(f"{k} = ?" for k in fields)  # keys are from a fixed allow-list
    db = get_db()
    try:
        db.execute(
            f"UPDATE equipment SET {assignments} WHERE id = ?",  # noqa: S608  # nosec B608 - columns from allow-list
            (*fields.values(), equipment_id),
        )
        db.commit()
    except sqlite3.IntegrityError:
        raise ConflictError("Asset tag already exists.") from None
    return get_equipment(equipment_id)


def delete_equipment(equipment_id):
    equipment = get_equipment(equipment_id)
    db = get_db()
    active = db.execute(
        "SELECT COUNT(*) FROM bookings WHERE equipment_id = ? AND status = 'active' AND end_time > ?",
        (equipment_id, _now()),
    ).fetchone()[0]
    if active:
        raise ConflictError("Cannot delete equipment with upcoming active bookings.")
    db.execute("DELETE FROM equipment WHERE id = ?", (equipment_id,))
    db.commit()
    current_app.logger.info("equipment_deleted", extra={"equipment_id": equipment_id})
    return equipment


def _literal_like_pattern(value):
    """Escape SQLite LIKE metacharacters for literal substring searches."""
    escaped = value.strip().replace("!", "!!")
    escaped = escaped.replace("%", "!%").replace("_", "!_")
    return f"%{escaped}%"


def search_equipment(query=None, status=None, location=None, limit=50, offset=0):
    sql = "SELECT * FROM equipment WHERE 1=1"
    params = []
    if query:
        sql += " AND (name LIKE ? ESCAPE '!' OR asset_tag LIKE ? ESCAPE '!' OR description LIKE ? ESCAPE '!')"
        like = _literal_like_pattern(query)
        params += [like, like, like]
    if status:
        validate_choice(status, "status", STATUSES)
        sql += " AND status = ?"
        params.append(status)
    if location:
        sql += " AND location LIKE ? ESCAPE '!'"
        params.append(_literal_like_pattern(location))
    sql += " ORDER BY asset_tag LIMIT ? OFFSET ?"
    params += [max(1, min(int(limit), 200)), max(0, int(offset))]
    return [dict(r) for r in get_db().execute(sql, params)]


def set_status(equipment_id, new_status, commit=True):
    equipment = get_equipment(equipment_id)
    check_transition(equipment["status"], new_status)
    db = get_db()
    db.execute(
        "UPDATE equipment SET status = ?, updated_at = ? WHERE id = ?",
        (new_status, _now(), equipment_id),
    )
    if commit:
        db.commit()
    current_app.logger.info(
        "equipment_status_changed",
        extra={"equipment_id": equipment_id, "from": equipment["status"], "to": new_status},
    )
    return get_equipment(equipment_id)
