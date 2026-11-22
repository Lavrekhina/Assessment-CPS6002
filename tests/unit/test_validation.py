"""Q1 unit tests for app/validation.py (owner: Sofia, issue #9).

Technique: equivalence partitioning (P1-P5) + boundary value analysis (0/1/100/101).
"""
import pytest

from app.errors import ValidationError
from app.validation import parse_datetime, validate_string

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
