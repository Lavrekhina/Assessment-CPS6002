"""Q1 property-based tests with hypothesis (owner: Sofia, issue #12).

Instead of hand-picked examples, each test states a rule that must hold for
ALL inputs; hypothesis generates hundreds of cases and shrinks any failure
to a minimal counter-example.

Domain choices (documented assumptions):
- Times are whole minutes in 2000-2100: the app works at minute precision
  and booking years outside this range are not realistic inputs.
"""
from datetime import datetime, timedelta

import pytest
from hypothesis import given
from hypothesis import strategies as st

from app.errors import ValidationError
from app.services.bookings import intervals_overlap, validate_booking_window
from app.validation import fmt_dt, parse_datetime, validate_asset_tag, validate_string

pytestmark = pytest.mark.unit

EPOCH = datetime(2026, 1, 1)
MAX_HOURS = 168
minutes = st.integers(min_value=0, max_value=60 * 24 * 365)   # up to a year after EPOCH
lengths = st.integers(min_value=1, max_value=60 * 24 * 14)     # 1 minute .. 2 weeks


def at(m):
    return EPOCH + timedelta(minutes=m)


# ---------------- intervals_overlap (BR-B5) ----------------
@given(minutes, lengths, minutes, lengths)
def test_overlap_is_symmetric(a, a_len, b, b_len):
    a_s, a_e, b_s, b_e = at(a), at(a + a_len), at(b), at(b + b_len)
    assert intervals_overlap(a_s, a_e, b_s, b_e) == intervals_overlap(b_s, b_e, a_s, a_e)


@given(minutes, lengths, minutes, lengths)
def test_overlap_matches_independent_oracle(a, a_len, b, b_len):
    """Oracle: two intervals overlap iff the later start is before the earlier end."""
    a_s, a_e, b_s, b_e = at(a), at(a + a_len), at(b), at(b + b_len)
    expected = max(a_s, b_s) < min(a_e, b_e)
    assert intervals_overlap(a_s, a_e, b_s, b_e) is expected


@given(minutes, lengths, lengths)
def test_back_to_back_bookings_never_overlap(a, a_len, b_len):
    a_s, a_e = at(a), at(a + a_len)
    assert intervals_overlap(a_s, a_e, a_e, a_e + timedelta(minutes=b_len)) is False


@given(minutes, lengths)
def test_booking_always_overlaps_itself(a, a_len):
    assert intervals_overlap(at(a), at(a + a_len), at(a), at(a + a_len)) is True


# ---------------- validate_booking_window (BR-B1/B2/B3) ----------------
NOW = datetime(2026, 12, 1, 9, 0)
future_offset = st.integers(min_value=0, max_value=60 * 24 * 90)   # start: now .. 90 days ahead


@given(future_offset, st.integers(min_value=30, max_value=MAX_HOURS * 60))
def test_every_duration_from_30_min_to_168_h_is_accepted(offset, duration):
    start = NOW + timedelta(minutes=offset)
    validate_booking_window(start, start + timedelta(minutes=duration), NOW, MAX_HOURS)


@given(future_offset, st.one_of(st.integers(1, 29), st.integers(MAX_HOURS * 60 + 1, MAX_HOURS * 60 * 3)))
def test_every_duration_outside_the_range_is_rejected_as_br_b3(offset, duration):
    start = NOW + timedelta(minutes=offset)
    with pytest.raises(ValidationError) as exc:
        validate_booking_window(start, start + timedelta(minutes=duration), NOW, MAX_HOURS)
    assert exc.value.details["rule"] == "BR-B3"


@given(st.integers(min_value=1, max_value=60 * 24 * 365), st.integers(30, 600))
def test_every_start_in_the_past_is_rejected_as_br_b2(minutes_ago, duration):
    start = NOW - timedelta(minutes=minutes_ago)
    with pytest.raises(ValidationError) as exc:
        validate_booking_window(start, start + timedelta(minutes=duration), NOW, MAX_HOURS)
    assert exc.value.details["rule"] == "BR-B2"


# ---------------- validate_asset_tag (REQ-01) ----------------
@given(st.integers(min_value=0, max_value=9999), st.sampled_from(["LAB", "lab", "Lab", "lAb"]))
def test_every_four_digit_tag_is_valid_in_any_case(number, prefix):
    assert validate_asset_tag(f"{prefix}-{number:04d}") == f"LAB-{number:04d}"


@given(st.integers(min_value=0, max_value=999))
def test_three_digit_tags_are_always_rejected(number):
    with pytest.raises(ValidationError):
        validate_asset_tag(f"LAB-{number:03d}")


# ---------------- round trip and idempotence ----------------
@given(st.datetimes(min_value=datetime(2000, 1, 1), max_value=datetime(2100, 12, 31)))
def test_datetime_round_trip(dt):
    """Writing a date-time with fmt_dt and parsing it back loses only seconds and below."""
    assert parse_datetime(fmt_dt(dt), "t") == dt.replace(second=0, microsecond=0)


@given(st.text(min_size=1, max_size=120))
def test_validate_string_is_idempotent(text):
    """Validating an already-validated value must not change it again."""
    try:
        once = validate_string(text, "name", 1, 100)
    except ValidationError:
        return  # invalid input: nothing to compare
    assert validate_string(once, "name", 1, 100) == once
    assert once == once.strip()
