"""Server-rendered HTML interface. Target for exploratory, usability,
accessibility (axe-core) and end-to-end (Playwright) testing."""
import secrets

from flask import (
    Blueprint,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from .auth import authenticate, can, load_current_user, require
from .db import get_db
from .errors import DomainError
from .services import bookings, equipment, faults, maintenance, reports
from .services.faults import SEVERITIES
from .services.maintenance import MAINTENANCE_TYPES
from .services.status import STATUSES, TRANSITIONS

bp = Blueprint("web", __name__)


@bp.before_app_request
def _load_user():
    load_current_user()


@bp.before_request
def _csrf_protect():
    if request.method == "POST":
        token = session.get("csrf_token")
        if not token or token != request.form.get("csrf_token"):
            abort(400, description="Your form expired. Please go back and try again.")


@bp.app_context_processor
def _inject():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return {"csrf_token": session["csrf_token"], "can": lambda action: can(g.get("user"), action)}


def _login_page_required():
    if g.get("user") is None:
        return redirect(url_for("web.login", next=request.path))
    return None


@bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        try:
            user = authenticate(request.form.get("username", ""), request.form.get("password", ""))
            csrf = session.get("csrf_token")
            session.clear()
            session["user_id"] = user["id"]
            session["csrf_token"] = csrf
            flash(f"Welcome, {user['full_name']}.", "success")
            nxt = request.args.get("next", "")
            # Only allow local redirects (prevents open redirect).
            return redirect(nxt if nxt.startswith("/") and not nxt.startswith("//") else url_for("web.dashboard"))
        except DomainError as err:
            error = err.message
    return render_template("login.html", error=error), (401 if error else 200)


@bp.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("web.login"))


@bp.get("/")
def dashboard():
    if (r := _login_page_required()) is not None:
        return r
    summary = reports.full_report() if can(g.user, "reports:view") else None
    my_bookings = bookings.list_bookings(g.user)[:5]
    return render_template("dashboard.html", summary=summary, my_bookings=my_bookings)


@bp.get("/equipment")
def equipment_list():
    if (r := _login_page_required()) is not None:
        return r
    q = request.args.get("q", "")
    status = request.args.get("status") or None
    try:
        items = equipment.search_equipment(query=q, status=status)
    except DomainError as err:
        flash(err.message, "error")
        items = []
    return render_template("equipment_list.html", items=items, q=q, status=status, statuses=STATUSES)


@bp.route("/equipment/new", methods=["GET", "POST"])
@require("equipment:create")
def equipment_new():
    form = request.form if request.method == "POST" else {}
    if request.method == "POST":
        try:
            item = equipment.create_equipment(dict(request.form))
            flash(f"Equipment {item['asset_tag']} created.", "success")
            return redirect(url_for("web.equipment_detail", equipment_id=item["id"]))
        except DomainError as err:
            flash(err.message, "error")
            return render_template("equipment_form.html", form=form), err.status_code
    return render_template("equipment_form.html", form=form)


@bp.get("/equipment/<int:equipment_id>")
def equipment_detail(equipment_id):
    if (r := _login_page_required()) is not None:
        return r
    item = equipment.get_equipment(equipment_id)
    return render_template(
        "equipment_detail.html",
        item=item,
        bookings=bookings.list_bookings(g.user, equipment_id=equipment_id),
        faults=faults.list_faults(equipment_id=equipment_id),
        next_statuses=sorted(TRANSITIONS[item["status"]]),
        severities=SEVERITIES,
    )


@bp.post("/equipment/<int:equipment_id>/status")
@require("equipment:set_status")
def equipment_status(equipment_id):
    try:
        equipment.set_status(equipment_id, request.form.get("status"))
        flash("Status updated.", "success")
    except DomainError as err:
        flash(err.message, "error")
    return redirect(url_for("web.equipment_detail", equipment_id=equipment_id))


@bp.post("/equipment/<int:equipment_id>/delete")
@require("equipment:delete")
def equipment_delete(equipment_id):
    try:
        equipment.delete_equipment(equipment_id)
        flash("Equipment deleted.", "success")
        return redirect(url_for("web.equipment_list"))
    except DomainError as err:
        flash(err.message, "error")
        return redirect(url_for("web.equipment_detail", equipment_id=equipment_id))


@bp.post("/equipment/<int:equipment_id>/book")
@require("booking:create")
def equipment_book(equipment_id):
    data = dict(request.form)
    data["equipment_id"] = equipment_id
    try:
        bookings.create_booking(g.user, data)
        flash("Booking confirmed.", "success")
    except DomainError as err:
        message = err.message
        if message == "start_time must be before end_time.":
            message = "The booking end time must be later than the start time."
        flash(message, "error")
    return redirect(url_for("web.equipment_detail", equipment_id=equipment_id))


@bp.post("/equipment/<int:equipment_id>/fault")
@require("fault:report")
def equipment_fault(equipment_id):
    data = dict(request.form)
    data["equipment_id"] = equipment_id
    try:
        faults.report_fault(g.user, data)
        flash("Fault reported. Thank you.", "success")
    except DomainError as err:
        flash(err.message, "error")
    return redirect(url_for("web.equipment_detail", equipment_id=equipment_id))


@bp.get("/bookings")
def booking_list():
    if (r := _login_page_required()) is not None:
        return r
    return render_template("bookings.html", items=bookings.list_bookings(g.user))


@bp.post("/bookings/<int:booking_id>/cancel")
def booking_cancel(booking_id):
    if (r := _login_page_required()) is not None:
        return r
    try:
        bookings.cancel_booking(g.user, booking_id)
        flash("Booking cancelled.", "success")
    except DomainError as err:
        flash(err.message, "error")
    return redirect(url_for("web.booking_list"))


@bp.get("/faults")
def fault_list():
    if (r := _login_page_required()) is not None:
        return r
    return render_template("faults.html", items=faults.list_faults(status=request.args.get("status") or None))


@bp.post("/faults/<int:fault_id>")
@require("fault:update")
def fault_update(fault_id):
    try:
        faults.update_fault(fault_id, dict(request.form))
        flash("Fault updated.", "success")
    except DomainError as err:
        flash(err.message, "error")
    return redirect(url_for("web.fault_list"))


@bp.route("/maintenance", methods=["GET", "POST"])
def maintenance_list():
    if (r := _login_page_required()) is not None:
        return r
    if request.method == "POST":
        if not can(g.user, "maintenance:schedule"):
            abort(403)
        try:
            maintenance.schedule_maintenance(dict(request.form))
            flash("Maintenance scheduled.", "success")
        except DomainError as err:
            flash(err.message, "error")
        return redirect(url_for("web.maintenance_list"))
    technicians = [
        dict(r) for r in get_db().execute("SELECT id, full_name FROM users WHERE role = 'technician'")
    ]
    return render_template(
        "maintenance.html",
        items=maintenance.list_tasks(overdue_only=request.args.get("overdue") == "true"),
        equipment_items=equipment.search_equipment(limit=200),
        technicians=technicians,
        types=MAINTENANCE_TYPES,
    )


@bp.post("/maintenance/<int:task_id>/<action>")
@require("maintenance:progress")
def maintenance_action(task_id, action):
    try:
        if action == "start":
            maintenance.start_maintenance(g.user, task_id)
        elif action == "complete":
            maintenance.complete_maintenance(g.user, task_id, request.form.get("notes", ""))
        else:
            abort(404)
        flash("Maintenance task updated.", "success")
    except DomainError as err:
        flash(err.message, "error")
    return redirect(url_for("web.maintenance_list"))


@bp.get("/reports")
@require("reports:view")
def report_page():
    return render_template("reports.html", summary=reports.full_report())
