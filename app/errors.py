"""Domain exceptions and consistent JSON / HTML error handling."""
from flask import jsonify, render_template, request
from werkzeug.exceptions import HTTPException


class DomainError(Exception):
    status_code = 400
    code = "bad_request"

    def __init__(self, message, details=None):
        super().__init__(message)
        self.message = message
        self.details = details or {}


class ValidationError(DomainError):
    status_code = 422
    code = "validation_error"


class NotFoundError(DomainError):
    status_code = 404
    code = "not_found"


class ConflictError(DomainError):
    status_code = 409
    code = "conflict"


class PermissionDenied(DomainError):
    status_code = 403
    code = "forbidden"


class AuthenticationRequired(DomainError):
    status_code = 401
    code = "unauthenticated"


def _wants_json():
    return request.path.startswith("/api/")


def register_error_handlers(app):
    @app.errorhandler(DomainError)
    def handle_domain_error(err):
        app.logger.info(
            "domain_error", extra={"error_code": err.code, "error_message": err.message}
        )
        if _wants_json():
            body = {"error": {"code": err.code, "message": err.message}}
            if err.details:
                body["error"]["details"] = err.details
            return jsonify(body), err.status_code
        return (
            render_template("error.html", status=err.status_code, message=err.message),
            err.status_code,
        )

    @app.errorhandler(HTTPException)
    def handle_http_error(err):
        if _wants_json():
            return (
                jsonify({"error": {"code": err.name.lower().replace(" ", "_"), "message": err.description}}),
                err.code,
            )
        return render_template("error.html", status=err.code, message=err.description), err.code

    @app.errorhandler(Exception)
    def handle_unexpected(err):  # pragma: no cover - safety net
        app.logger.exception("unhandled_exception")
        if _wants_json():
            return jsonify({"error": {"code": "internal_error", "message": "Internal server error"}}), 500
        return render_template("error.html", status=500, message="Something went wrong."), 500
