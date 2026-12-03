"""Kills mutation survivors in app/validation.py (owner: Sofia, issue #13).

Mutation analysis (26 Nov) showed 91 survivors in validation.py. Most replaced the
error message with None or dropped the field name: the earlier tests only checked
THAT a ValidationError was raised, not WHICH one. Users see these messages, and
API clients read details["field"], so both are asserted here.
"""
import pytest

from app.errors import ValidationError
from app.validation import (
    parse_date,
    parse_datetime,
    require_fields,
    validate_asset_tag,
    validate_choice,
    validate_string,
)

pytestmark = pytest.mark.unit


def raises(func, *args):
    with pytest.raises(ValidationError) as exc:
        func(*args)
    return exc.value


@pytest.mark.parametrize(
    "func, args, field, words",
    [
        (validate_string, (5, "name", 1, 100), "name", "must be text"),
        (validate_string, ("", "name", 1, 100), "name", "at least 1"),
        (validate_string, ("a" * 101, "name", 1, 100), "name", "at most 100"),
        (validate_asset_tag, ("LAB-00001",), "asset_tag", "at most 8"),
        (validate_asset_tag, ("LAB-001",), "asset_tag", "LAB-0001"),
        (validate_choice, ("urgent", "severity", ("low", "high")), "severity", "one of: low, high"),
        (parse_date, (None, "scheduled_date"), "scheduled_date", "date string"),
        (parse_date, ("05/12/2026", "scheduled_date"), "scheduled_date", "YYYY-MM-DD"),
        (parse_datetime, (None, "start_time"), "start_time", "date-time string"),
        (parse_datetime, ("not a date", "start_time"), "start_time", "YYYY-MM-DDTHH:MM"),
    ],
)
def test_error_names_the_field_and_explains_the_problem(func, args, field, words):
    err = raises(func, *args)
    assert err.details["field"] == field   # API clients rely on this key
    assert field in err.message            # the user is told which input is wrong
    assert words in err.message            # ...and what is wrong with it


def test_validate_string_default_limits():
    """Kills mutants of the defaults min_len=1, max_len=255 (every other test passes explicit limits)."""
    assert validate_string("a", "note") == "a"
    assert validate_string("a" * 255, "note") == "a" * 255
    assert "at most 255" in raises(validate_string, "a" * 256, "note").message
    assert "at least 1" in raises(validate_string, "", "note").message


# ---------- require_fields: had no unit tests at all (19 survivors) ----------
def test_require_fields_accepts_complete_body():
    assert require_fields({"a": 1, "b": "x"}, ["a", "b"]) is None


@pytest.mark.parametrize("body", [None, [], "text", 5])
def test_require_fields_rejects_non_object(body):
    assert raises(require_fields, body, ["a"]).message == "Request body must be a JSON object."


@pytest.mark.parametrize(
    "body, missing",
    [
        ({}, ["a", "b"]),
        ({"a": 1}, ["b"]),
        ({"a": None, "b": ""}, ["a", "b"]),   # None and "" both count as missing
        ({"a": 0, "b": False}, []),           # 0 and False are real values, not missing
    ],
)
def test_require_fields_reports_exactly_which_are_missing(body, missing):
    if not missing:
        assert require_fields(body, ["a", "b"]) is None
        return
    err = raises(require_fields, body, ["a", "b"])
    assert err.details == {"missing": missing}
    assert err.message == "Missing required field(s): " + ", ".join(missing)


def test_asset_tag_format_error_exact_message():
    """Kills asset_tag mutant 21: a substring check ('LAB-0001' in message) let a corrupted message survive."""
    err = raises(validate_asset_tag, "LAB-001")
    assert err.message == "asset_tag must look like LAB-0001 (LAB- followed by 4 digits)."


def test_asset_tag_single_character_fails_on_format_not_length():
    """Kills asset_tag mutant 13 (min_len 1 -> 2): boundary value of length 1."""
    assert "LAB-0001" in raises(validate_asset_tag, "A").message
