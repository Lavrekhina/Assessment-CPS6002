"""Q1 unit tests for booking rules in app/services/bookings.py (owner: Sofia, issue #10).

Techniques: boundary value analysis on BR-B1/B2/B3 limits, and an
equivalence table of the six ways two time intervals can be positioned
for intervals_overlap (BR-B5). These functions are pure, so they are
tested directly without the app or database.
"""
from datetime import datetime, timedelta

import pytest

from app.errors import ValidationError
from app.services.bookings import intervals_overlap, validate_booking_window

pytestmark = pytest.mark.unit

NOW = datetime(2026, 12, 1, 9, 0)
MAX_HOURS = 168
T = datetime(2026, 12, 2, 10, 0)  # a start time safely in the future


def h(hours=0, minutes=0):
    return timedelta(hours=hours, minutes=minutes)


# ---------- intervals_overlap: position of interval B relative to A = 10:00-12:00 ----------
A_START, A_END = T, T + h(2)


@pytest.mark.parametrize(
    "b_start, b_end, expected, case",
    [
        (T - h(3), T - h(1), False, "B entirely before A"),
        (T - h(1), T, False, "B ends exactly when A starts (touching)"),
        (T - h(1), T + h(1), True, "B overlaps A's start"),
        (T + h(0, 30), T + h(1), True, "B inside A"),
        (T - h(1), T + h(3), True, "B contains A"),
        (T, T + h(2), True, "B identical to A"),
        (T + h(1), T + h(3), True, "B overlaps A's end"),
        (T + h(2), T + h(3), False, "B starts exactly when A ends (touching)"),
        (T + h(3), T + h(4), False, "B entirely after A"),
        (T + h(2) - h(0, 1), T + h(3), True, "boundary: B starts 1 minute before A ends"),
    ],
)
def test_intervals_overlap(b_start, b_end, expected, case):
    assert intervals_overlap(A_START, A_END, b_start, b_end) is expected, case


@pytest.mark.parametrize(
    "b_start, b_end",
    [(T - h(1), T + h(1)), (T + h(2), T + h(3)), (T, T + h(2))],
)
def test_intervals_overlap_is_symmetric(b_start, b_end):
    """Swapping A and B must never change the answer."""
    assert intervals_overlap(A_START, A_END, b_start, b_end) == intervals_overlap(b_start, b_end, A_START, A_END)


# ---------- validate_booking_window: BVA on each limit ----------
@pytest.mark.parametrize(
    "start, end, case",
    [
        (NOW, NOW + h(1), "BR-B2 boundary: start exactly now is allowed"),
        (T, T + h(0, 30), "BR-B3 boundary: exactly 30 minutes (min)"),
        (T, T + h(0, 31), "BR-B3: 31 minutes"),
        (T, T + h(MAX_HOURS) - h(0, 1), "BR-B3: 1 minute under the max"),
        (T, T + h(MAX_HOURS), "BR-B3 boundary: exactly 168 hours (max)"),
    ],
)
def test_booking_window_valid(start, end, case):
    validate_booking_window(start, end, NOW, MAX_HOURS)  # must not raise


@pytest.mark.parametrize(
    "start, end, rule",
    [
        (T, T, "BR-B1"),                               # start == end
        (T, T - h(1), "BR-B1"),                        # end before start
        (NOW - h(0, 1), NOW + h(1), "BR-B2"),          # boundary: 1 minute in the past
        (T, T + h(0, 29), "BR-B3"),                    # boundary: 29 minutes
        (T, T + h(MAX_HOURS) + h(0, 1), "BR-B3"),      # boundary: 168 h + 1 min
    ],
)
def test_booking_window_invalid(start, end, rule):
    with pytest.raises(ValidationError) as exc:
        validate_booking_window(start, end, NOW, MAX_HOURS)
    assert exc.value.details["rule"] == rule  # fails for the RIGHT reason
