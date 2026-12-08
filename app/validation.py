"""Reusable input validation helpers (pure functions -> ideal unit-test targets)."""

import re
from datetime import date, datetime

from .errors import ValidationError

ASSET_TAG_RE = re.compile(r"^LAB-[0-9]{4}$")  # ASCII digits only (DEF-004)
DATETIME_FORMAT = "%Y-%m-%dT%H:%M"
# The whole value must be a date-time; optional seconds (some browsers send them).
DATETIME_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?")


def require_fields(data, fields):
    if not isinstance(data, dict):
        raise ValidationError("Request body must be a JSON object.")
    missing = [f for f in fields if data.get(f) in (None, "")]
    if missing:
        raise ValidationError("Missing required field(s): " + ", ".join(missing), {"missing": missing})


def validate_int(value, field):
    """Validate an integer without silently truncating fractional values."""
    if isinstance(value, bool) or (isinstance(value, float) and not value.is_integer()):
        raise ValidationError(
            f"{field} must be an integer.",
            {"field": field},
        )

    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        raise ValidationError(
            f"{field} must be an integer.",
            {"field": field},
        ) from None


def validate_string(value, field, min_len=1, max_len=255):
    if not isinstance(value, str):
        raise ValidationError(f"{field} must be text.", {"field": field})
    value = value.strip()
    if len(value) < min_len:
        raise ValidationError(f"{field} must be at least {min_len} character(s).", {"field": field})
    if len(value) > max_len:
        raise ValidationError(f"{field} must be at most {max_len} characters.", {"field": field})
    return value


def validate_asset_tag(value):
    value = validate_string(value, "asset_tag", 1, 8).upper()
    if not ASSET_TAG_RE.match(value):
        raise ValidationError(
            "asset_tag must look like LAB-0001 (LAB- followed by 4 digits).",
            {"field": "asset_tag"},
        )
    return value


def validate_choice(value, field, choices):
    if value not in choices:
        raise ValidationError(f"{field} must be one of: {', '.join(choices)}.", {"field": field})
    return value


def parse_datetime(value, field):
    if isinstance(value, datetime):
        return value
    if not isinstance(value, str):
        raise ValidationError(f"{field} must be a date-time string.", {"field": field})
    text = value.strip()
    try:
        if not DATETIME_RE.fullmatch(text):
            raise ValueError("not a date-time")
        return datetime.strptime(text[:16], DATETIME_FORMAT)
    except ValueError:
        raise ValidationError(f"{field} must use the format YYYY-MM-DDTHH:MM.", {"field": field}) from None


def parse_date(value, field):
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if not isinstance(value, str):
        raise ValidationError(f"{field} must be a date string.", {"field": field})
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValidationError(f"{field} must use the format YYYY-MM-DD.", {"field": field}) from None


def fmt_dt(dt):
    return dt.strftime(DATETIME_FORMAT)
