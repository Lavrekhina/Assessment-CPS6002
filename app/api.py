"""JSON REST API (/api/...). Primary target for functional/integration tests."""
from flask import Blueprint, g, jsonify, request, session

from .auth import authenticate, load_current_user, login_required, require
from .errors import ValidationError
from .services import bookings, equipment, faults, maintenance, reports

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.before_request
def _load_user_and_check_content_type():
    load_current_user()
    # CSRF mitigation for the cookie-authenticated API: state-changing requests
    # must be JSON, which a cross-site HTML form cannot send.
    if request.method in ("POST", "PUT", "PATCH", "DELETE") and request.content_length:
        if not request.is_json:
            raise ValidationError("Content-Type must be application/json.")


def _json():
    data = request.get_json(silent=True)
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object.")
    return data


def _int_arg(name, default):
    raw = request.args.get(name, default)
    try:
        return int(raw)
    except (TypeError, ValueError):
        raise ValidationError(f"{name} must be a number.", {"field": name}) from None


# ---------- auth ----------
@bp.post("/login")
def login():
    data = _json()
    user = authenticate(data.get("username"), data.get("password"))
    session.clear()
    session["user_id"] = user["id"]
    return jsonify({"id": user["id"], "username": user["username"], "role": user["role"]})


@bp.post("/logout")
def logout():
    session.clear()
    return jsonify({"ok": True})


@bp.get("/me")
@login_required
def me():
    return jsonify(g.user)


# ---------- equipment ----------
@bp.get("/equipment")
@require("equipment:view")
def list_equipment():
    return jsonify(
        equipment.search_equipment(
            query=request.args.get("q"),
            status=request.args.get("status"),
            location=request.args.get("location"),
            limit=_int_arg("limit", 50),
            offset=_int_arg("offset", 0),
        )
    )


@bp.post("/equipment")
@require("equipment:create")
def create_equipment():
    return jsonify(equipment.create_equipment(_json())), 201


@bp.get("/equipment/<int:equipment_id>")
@require("equipment:view")
def get_equipment(equipment_id):
    return jsonify(equipment.get_equipment(equipment_id))


@bp.put("/equipment/<int:equipment_id>")
@require("equipment:update")
def update_equipment(equipment_id):
    return jsonify(equipment.update_equipment(equipment_id, _json()))


@bp.delete("/equipment/<int:equipment_id>")
@require("equipment:delete")
def delete_equipment(equipment_id):
    equipment.delete_equipment(equipment_id)
    return "", 204


@bp.post("/equipment/<int:equipment_id>/status")
@require("equipment:set_status")
def set_equipment_status(equipment_id):
    return jsonify(equipment.set_status(equipment_id, _json().get("status")))


# ---------- bookings ----------
@bp.get("/bookings")
@login_required
def list_bookings():
    eq = request.args.get("equipment_id")
    return jsonify(
        bookings.list_bookings(
            g.user,
            equipment_id=_int_arg("equipment_id", None) if eq and eq.isdigit() else None,
            include_cancelled=request.args.get("include_cancelled") == "true",
        )
    )


@bp.post("/bookings")
@require("booking:create")
def create_booking():
    return jsonify(bookings.create_booking(g.user, _json())), 201


@bp.post("/bookings/<int:booking_id>/cancel")
@login_required
def cancel_booking(booking_id):
    return jsonify(bookings.cancel_booking(g.user, booking_id))


# ---------- faults ----------
@bp.get("/faults")
@login_required
def list_faults():
    return jsonify(faults.list_faults(status=request.args.get("status")))


@bp.post("/faults")
@require("fault:report")
def report_fault():
    return jsonify(faults.report_fault(g.user, _json())), 201


@bp.patch("/faults/<int:fault_id>")
@require("fault:update")
def update_fault(fault_id):
    return jsonify(faults.update_fault(fault_id, _json()))


# ---------- maintenance ----------
@bp.get("/maintenance")
@login_required
def list_maintenance():
    return jsonify(
        maintenance.list_tasks(
            status=request.args.get("status"),
            overdue_only=request.args.get("overdue") == "true",
        )
    )


@bp.post("/maintenance")
@require("maintenance:schedule")
def schedule_maintenance():
    return jsonify(maintenance.schedule_maintenance(_json())), 201


@bp.post("/maintenance/<int:task_id>/assign")
@require("maintenance:assign")
def assign_maintenance(task_id):
    return jsonify(maintenance.assign_technician(task_id, _json().get("technician_id")))


@bp.post("/maintenance/<int:task_id>/start")
@require("maintenance:progress")
def start_maintenance(task_id):
    return jsonify(maintenance.start_maintenance(g.user, task_id))


@bp.post("/maintenance/<int:task_id>/complete")
@require("maintenance:progress")
def complete_maintenance(task_id):
    return jsonify(maintenance.complete_maintenance(g.user, task_id, _json().get("notes", "")))


# ---------- reports ----------
@bp.get("/reports/summary")
@require("reports:view")
def report_summary():
    return jsonify(reports.full_report())
