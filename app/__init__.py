"""Laboratory Equipment and Maintenance Management System (LEMMS).

Application factory. The app is deliberately small but covers all eight
requirement areas in the assessment brief so that it can act as a realistic
system under test.
"""
import os
import secrets
from datetime import datetime, timezone

from flask import Flask

from . import db
from .errors import register_error_handlers
from .observability import init_observability


def _utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        # Secret key comes from the environment; a random one is generated
        # per process otherwise so that no secret is ever committed.
        SECRET_KEY=os.environ.get("LAB_SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.environ.get(
            "LAB_DATABASE", os.path.join(app.instance_path, "lemms.sqlite")
        ),
        # Injectable clock: tests replace this to make time-based rules
        # (bookings in the past, overdue maintenance) deterministic.
        CLOCK=_utc_now,
        MAX_BOOKING_HOURS=24 * 7,
        LOG_LEVEL=os.environ.get("LAB_LOG_LEVEL", "INFO"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    init_observability(app)
    register_error_handlers(app)

    from .api import bp as api_bp
    from .web import bp as web_bp

    app.register_blueprint(api_bp)
    app.register_blueprint(web_bp)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app
