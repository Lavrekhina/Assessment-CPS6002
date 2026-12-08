"""Authentication (session based) and role-based access control."""

from functools import wraps
from threading import Lock
from time import monotonic

from flask import current_app, g, session
from werkzeug.exceptions import TooManyRequests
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


_login_lock = Lock()
MAX_LOGIN_FAILURES = 5
LOGIN_RESTRICTION_SECONDS = 60


def authenticate(username, password):
    if not isinstance(username, str) or not isinstance(password, str) or not username or not password:
        raise ValidationError("Username and password are required.")

    attempts = current_app.extensions.setdefault("login_attempts", {})

    # Hold the lock only while reading/updating the counter. The password check
    # (scrypt, deliberately slow) runs outside it, so simultaneous logins are not
    # processed one at a time (EXP-03, risk R10). Several wrong guesses that are
    # already in flight can each be counted, so the limit can be exceeded by at
    # most the number of concurrent requests, and they are still rejected.
    with _login_lock:
        now = monotonic()
        for key, (_, expiry) in list(attempts.items()):
            if now >= expiry:
                del attempts[key]
        failures, _ = attempts.get(username, (0, 0))
        if failures >= MAX_LOGIN_FAILURES:
            raise TooManyRequests("Too many login attempts. Please try again later.")

    row = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
    valid = row is not None and check_password_hash(row["password_hash"], password)

    with _login_lock:
        if not valid:
            failures, _ = attempts.get(username, (0, 0))
            attempts[username] = (failures + 1, monotonic() + LOGIN_RESTRICTION_SECONDS)
            raise AuthenticationRequired("Invalid username or password.")
        attempts.pop(username, None)
    return dict(row)


def load_current_user():
    user_id = session.get("user_id")
    if user_id is None:
        g.user = None
        return None
    row = get_db().execute("SELECT id, username, full_name, role FROM users WHERE id = ?", (user_id,)).fetchone()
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
