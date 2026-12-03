"""Equipment booking (requirement 2).

Business rules
--------------
BR-B1  start_time must be before end_time.
BR-B2  start_time must not be in the past.
BR-B3  Duration must be at least 30 minutes and at most MAX_BOOKING_HOURS (168h).
BR-B4  Equipment must be in a bookable status (available / booked).
BR-B5  A booking must not overlap another active booking for the same equipment.
       Bookings that only touch (one ends exactly when the next starts) are allowed.
BR-B6  Only the booking owner or an admin may cancel; past bookings cannot be cancelled.
"""
from datetime import timedelta

from flask import current_app

from ..auth import can
from ..db import get_db
from ..errors import ConflictError, NotFoundError, PermissionDenied, ValidationError
from ..validation import fmt_dt, parse_datetime, require_fields, validate_string
from .equipment import get_equipment
from .status import BOOKABLE_STATUSES

MIN_DURATION = timedelta(minutes=30)


def intervals_overlap(start_a, end_a, start_b, end_b):
    """Half-open interval overlap: [start, end)."""
    return start_a < end_b and start_b < end_a


def validate_booking_window(start, end, now, max_hours):
    if start >= end:
        raise ValidationError("start_time must be before end_time.", {"rule": "BR-B1"})
    if start < now:
        raise ValidationError("Bookings cannot start in the past.", {"rule": "BR-B2"})
    duration = end - start
    if duration < MIN_DURATION:
        raise ValidationError("Bookings must be at least 30 minutes long.", {"rule": "BR-B3"})
    if duration > timedelta(hours=max_hours):
        raise ValidationError(
            f"Bookings cannot be longer than {max_hours} hours.", {"rule": "BR-B3"}
        )


def get_booking(booking_id):
    row = get_db().execute("SELECT * FROM bookings WHERE id = ?", (booking_id,)).fetchone()
    if row is None:
        raise NotFoundError(f"Booking {booking_id} not found.")
    return dict(row)


def find_conflicts(equipment_id, start, end, exclude_id=None):
    rows = get_db().execute(
        "SELECT * FROM bookings WHERE equipment_id = ? AND status = 'active'",
        (equipment_id,),
    ).fetchall()
    conflicts = []
    for r in rows:
        if exclude_id is not None and r["id"] == exclude_id:
            continue
        if intervals_overlap(
            start, end, parse_datetime(r["start_time"], "start_time"), parse_datetime(r["end_time"], "end_time")
        ):
            conflicts.append(dict(r))
    return conflicts


def create_booking(user, data):
    require_fields(data, ["equipment_id", "start_time", "end_time"])
    raw_id = data["equipment_id"]

    if isinstance(raw_id, bool) or (
        isinstance(raw_id, float) and not raw_id.is_integer()
    ):
        raise ValidationError(
            "equipment_id must be an integer.",
            {"field": "equipment_id"},
        )

    try:
        equipment_id = int(raw_id)
    except (TypeError, ValueError, OverflowError):
        raise ValidationError(
            "equipment_id must be an integer.",
            {"field": "equipment_id"},
        ) from None
    start = parse_datetime(data["start_time"], "start_time")
    end = parse_datetime(data["end_time"], "end_time")
    purpose = validate_string(data.get("purpose", "") or "", "purpose", 0, 200)

    now = current_app.config["CLOCK"]()
    validate_booking_window(start, end, now, current_app.config["MAX_BOOKING_HOURS"])

    equipment = get_equipment(equipment_id)
    if equipment["status"] not in BOOKABLE_STATUSES:
        raise ConflictError(
            f"Equipment is {equipment['status'].replace('_', ' ')} and cannot be booked.",
            {"rule": "BR-B4"},
        )

    db = get_db()
    # DEF-007: the conflict check and the insert must be ONE atomic step.
    # BEGIN IMMEDIATE takes SQLite's write lock before the check, so a concurrent
    # request waits here and then sees this booking as a conflict.
    db.execute("BEGIN IMMEDIATE")
    try:
        conflicts = find_conflicts(equipment_id, start, end)
        if conflicts:
            raise ConflictError(
                "Equipment is already booked for part of that time.",
                {"rule": "BR-B5", "conflicting_booking_ids": [c["id"] for c in conflicts]},
            )
        cur = db.execute(
            "INSERT INTO bookings (equipment_id, user_id, start_time, end_time, purpose, status, created_at)"
            " VALUES (?, ?, ?, ?, ?, 'active', ?)",
            (equipment_id, user["id"], fmt_dt(start), fmt_dt(end), purpose, fmt_dt(now)),
        )
        db.commit()
    except Exception:
        db.rollback()
        raise
    current_app.logger.info(
        "booking_created", extra={"booking_id": cur.lastrowid, "equipment_id": equipment_id}
    )
    return get_booking(cur.lastrowid)


def cancel_booking(user, booking_id):
    booking = get_booking(booking_id)
    if booking["user_id"] != user["id"] and not can(user, "booking:cancel_any"):
        raise PermissionDenied("You can only cancel your own bookings.", {"rule": "BR-B6"})
    if booking["status"] == "cancelled":
        raise ConflictError("Booking is already cancelled.")
    now = current_app.config["CLOCK"]()
    if parse_datetime(booking["end_time"], "end_time") <= now:
        raise ConflictError("Past bookings cannot be cancelled.", {"rule": "BR-B6"})
    db = get_db()
    db.execute("UPDATE bookings SET status = 'cancelled' WHERE id = ?", (booking_id,))
    db.commit()
    return get_booking(booking_id)


def list_bookings(user, equipment_id=None, include_cancelled=False):
    sql = (
        "SELECT b.*, e.name AS equipment_name, e.asset_tag, u.full_name AS user_name "
        "FROM bookings b JOIN equipment e ON e.id = b.equipment_id JOIN users u ON u.id = b.user_id WHERE 1=1"
    )
    params = []
    if not can(user, "booking:view_all"):
        sql += " AND b.user_id = ?"
        params.append(user["id"])
    if equipment_id is not None:
        sql += " AND b.equipment_id = ?"
        params.append(equipment_id)
    if not include_cancelled:
        sql += " AND b.status = 'active'"
    sql += " ORDER BY b.start_time"
    return [dict(r) for r in get_db().execute(sql, params)]
