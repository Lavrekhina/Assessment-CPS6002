"""STARTER EXAMPLE (shared scaffold) - Q1 unit tests for the status state machine.

Technique: state-transition testing. Every (from, to) pair is generated from
the 4x4 status matrix, so both valid AND invalid transitions are covered
(16 cases). Owner of Q1 should extend this pattern to validation.py,
bookings.validate_booking_window / intervals_overlap and maintenance.is_overdue
using BVA and equivalence partitioning.
"""
import itertools

import pytest

from app.errors import ValidationError
from app.services.status import STATUSES, TRANSITIONS, can_transition, check_transition

pytestmark = pytest.mark.unit

ALL_PAIRS = list(itertools.product(STATUSES, STATUSES))


@pytest.mark.parametrize("current,new", ALL_PAIRS, ids=[f"{a}->{b}" for a, b in ALL_PAIRS])
def test_transition_matrix(current, new):
    expected = new in TRANSITIONS[current]
    assert can_transition(current, new) is expected
    if expected:
        assert check_transition(current, new) == new
    else:
        with pytest.raises(ValidationError):
            check_transition(current, new)


def test_unknown_status_rejected():
    with pytest.raises(ValidationError, match="Unknown status"):
        check_transition("available", "lost")
