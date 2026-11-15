"""Observability: structured JSON logs, request IDs and timing.

Every request gets an X-Request-ID (taken from the incoming header or
generated). Log lines are JSON so they can be filtered with jq during defect
investigation, e.g.

    jq 'select(.request_id=="abc123")' logs/app.log
"""
import json
import logging
import time
import uuid

from flask import g, request

_RESERVED = set(vars(logging.makeLogRecord({})).keys()) | {"message", "asctime"}


class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "ts": self.formatTime(record, "%Y-%m-%dT%H:%M:%S"),
            "level": record.levelname,
            "event": record.getMessage(),
        }
        try:
            payload["request_id"] = g.get("request_id")
        except RuntimeError:  # outside app/request context
            pass
        for key, value in record.__dict__.items():
            if key not in _RESERVED and not key.startswith("_"):
                payload[key] = value
        if record.exc_info:
            payload["exc"] = self.formatException(record.exc_info)
        return json.dumps(payload, default=str)


def init_observability(app):
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    app.logger.handlers[:] = [handler]
    app.logger.setLevel(app.config.get("LOG_LEVEL", "INFO"))
    app.logger.propagate = False

    @app.before_request
    def _start():
        g.request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:12]
        g.start = time.perf_counter()

    @app.after_request
    def _finish(response):
        duration_ms = round((time.perf_counter() - g.get("start", time.perf_counter())) * 1000, 2)
        response.headers["X-Request-ID"] = g.get("request_id", "")
        # Basic security headers (checked by security tests).
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "same-origin")
        app.logger.info(
            "request",
            extra={
                "method": request.method,
                "path": request.path,
                "status": response.status_code,
                "duration_ms": duration_ms,
                "user_id": g.get("user", {}).get("id") if g.get("user") else None,
            },
        )
        return response
