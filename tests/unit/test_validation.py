"""Q1 unit tests for app/validation.py (owner: Sofia, issue #9).

Technique: equivalence partitioning (P1-P5) + boundary value analysis (0/1/100/101).
"""
from datetime import date, datetime

import pytest

from app.errors import ValidationError
from app.validation import parse_date, parse_datetime, validate_asset_tag, validate_choice, validate_string

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "value, expected",
    [
        ("Oscilloscope", "Oscilloscope"),          # P3 valid
        ("a", "a"),                                # boundary: length 1 (min)
        ("a" * 100, "a" * 100),                    # boundary: length 100 (max)
        ("  Scope  ", "Scope"),                    # P5 spaces are stripped
        ("  " + "a" * 100 + "  ", "a" * 100),      # 104 chars, but 100 after strip
    ],
)
def test_validate_string_valid(value, expected):
    assert validate_string(value, "name", 1, 100) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,        # P1 not a string
        5,           # P1 not a string
        "",          # P2 / boundary: length 0
        "   ",       # P2 only spaces
        "a" * 101,   # P4 / boundary: length 101
    ],
)
def test_validate_string_invalid(value):
    with pytest.raises(ValidationError):
        validate_string(value, "name", 1, 100)



@pytest.mark.parametrize(
    "value",
    [
        "2026-02-30T10:00",          # impossible date (30 February)
        "2026-12-01 10:00",          # wrong separator (space instead of T)
        "not a date",                # wrong format entirely
        "2026-12-01T10:00garbage",   # valid start + trailing junk
    ],
)
def test_parse_datetime_rejects_invalid(value):
    with pytest.raises(ValidationError):
        parse_datetime(value, "start_time")


@pytest.mark.regression
@pytest.mark.parametrize("value", ["2026-12-01T10:00garbage", "2026-12-01T10:00:59x", "2026-12-01T10:00:5"])
def test_parse_datetime_rejects_trailing_junk(value):
    """DEF-003 (#35): characters after the date-time must not be silently ignored."""
    with pytest.raises(ValidationError):
        parse_datetime(value, "start_time")


@pytest.mark.parametrize("value", ["2026-12-01T10:00", "2026-12-01T10:00:59", "  2026-12-01T10:00  "])
def test_parse_datetime_accepts_valid(value):
    """The DEF-003 fix must not break valid inputs (optional seconds, surrounding spaces)."""
    assert parse_datetime(value, "start_time") == datetime(2026, 12, 1, 10, 0)


@pytest.mark.parametrize(
    "value, expected",
    [
        ("LAB-0001", "LAB-0001"),      # T1 correct format
        ("lab-0001", "LAB-0001"),      # T2 lowercase is normalised
        (" LAB-0001 ", "LAB-0001"),    # T3 surrounding spaces stripped
        ("LAB-9999", "LAB-9999"),      # boundary: highest number
    ],
)
def test_validate_asset_tag_valid(value, expected):
    assert validate_asset_tag(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "LAB-001",      # T4 3 digits
        "LAB-00001",    # T5 5 digits
        "LAB0001",      # T6 no dash
        "LAB-000A",     # T7 letter
        "ABC-0001",     # T8 wrong prefix
        "",             # empty
        None,           # not text
        "LAB-١٢٣٤",     # T9 Arabic-Indic digits
        "LAB-０００１",   # T9 full-width digits (look like 0001)
    ],
)
def test_validate_asset_tag_invalid(value):
    with pytest.raises(ValidationError):
        validate_asset_tag(value)


@pytest.mark.regression
@pytest.mark.parametrize("value", ["LAB-١٢٣٤", "LAB-０００１", "LAB-٠٠٠١"])
def test_asset_tag_rejects_non_ascii_digits(value):
    """DEF-004: only ASCII digits 0-9 are allowed, so look-alike tags cannot bypass uniqueness."""
    with pytest.raises(ValidationError):
        validate_asset_tag(value)


SEVERITIES = ("low", "medium", "high", "critical")


@pytest.mark.parametrize("value", ["low", "critical"])  # first and last option
def test_validate_choice_valid(value):
    assert validate_choice(value, "severity", SEVERITIES) == value


@pytest.mark.parametrize("value", ["urgent", "", None, "lo", "LOW", " low"])
def test_validate_choice_invalid(value):
    """Exact match only: case and spaces are NOT normalised (unlike asset tags)."""
    with pytest.raises(ValidationError):
        validate_choice(value, "severity", SEVERITIES)


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2026-12-05", date(2026, 12, 5)),
        (" 2026-12-05 ", date(2026, 12, 5)),     # spaces stripped
        ("2026-02-28", date(2026, 2, 28)),       # boundary: last day of Feb (non-leap)
        ("2028-02-29", date(2028, 2, 29)),       # boundary: leap day in a leap year
        (date(2026, 12, 5), date(2026, 12, 5)),  # already a date object
        ("2026-12-5", date(2026, 12, 5)),        # characterisation: single-digit day accepted
    ],
)
def test_parse_date_valid(value, expected):
    assert parse_date(value, "scheduled_date") == expected


@pytest.mark.parametrize(
    "value",
    [
        "2026-02-29",         # boundary: no leap day in 2026
        "2026-13-01",         # month 13
        "05/12/2026",         # wrong format
        "2026-12-05T10:00",   # date-time, not a date
        None,                 # not text
        datetime(2026, 12, 5, 10, 0),  # datetime object is not a plain date
    ],
)
def test_parse_date_invalid(value):
    with pytest.raises(ValidationError):
        parse_date(value, "scheduled_date")
