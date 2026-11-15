"""Authentication (session based) and role-based access control."""
from functools import wraps

from flask import g, session
from werkzeug.security import check_password_hash

from .db import get_db
from .errors import AuthenticationRequired, PermissionDenied, ValidationError

ROLES = ("admin", "technician", "academic")

# Single source of truth for permissions: action -> roles allowed.
# Keeping this as data makes it easy to derive a decision table for testing.
PERMISSIONS = {
    "equipment:view": {"admin", "technician", "academic"},
    "equipment:create": {"admin"},
    "equipment:update": {"admin"},
    "equipment:delete": {"admin"},
    "equipment:set_status": {"admin", "technician"},
    "booking:create": {"admin", "academic"},
    "booking:view_all": {"admin"},
    "booking:cancel_any": {"admin"},
    "fault:report": {"admin", "technician", "academic"},
    "fault:update": {"admin", "technician"},
    "maintenance:schedule": {"admin"},
    "maintenance:assign": {"admin"},
    "maintenance:progress": {"admin", "technician"},
    "reports:view": {"admin", "technician"},
}


def can(user, action):
    return user is not None and user["role"] in PERMISSIONS.get(action, set())


def authenticate(username, password):
    if not username or not password:
        raise ValidationError("Username and password are required.")
    row = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    if row is None or not check_password_hash(row["password_hash"], password):
        # Same message for unknown user / wrong password (no user enumeration).
        raise AuthenticationRequired("Invalid username or password.")
    return dict(row)


def load_current_user():
    user_id = session.get("user_id")
    if user_id is None:
        g.user = None
        return None
    row = get_db().execute(
        "SELECT id, username, full_name, role FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    g.user = dict(row) if row else None
    return g.user


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.get("user") is None:
            raise AuthenticationRequired("Please log in.")
        return view(*args, **kwargs)

    return wrapped


def require(action):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if g.get("user") is None:
                raise AuthenticationRequired("Please log in.")
            if not can(g.user, action):
                raise PermissionDenied("You do not have permission to perform this action.")
            return view(*args, **kwargs)

        return wrapped

    return decorator
