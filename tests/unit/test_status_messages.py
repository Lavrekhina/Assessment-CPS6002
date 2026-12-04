"""Kills mutation survivors in app/services/status.py (owner: Sofia, R04).

Mutation analysis (3 Dec, local full run) left 29 of 43 status.py mutants alive
(33%). None were equivalent. As in validation.py, the starter tests only checked
THAT a ValidationError was raised, never WHICH message or details it carried.
The API returns both to clients ({error: {code, message, details}}), so a
corrupted message or a missing "allowed" list would reach users unnoticed.
A third group only showed up for a status outside the state machine.
"""
import pytest

from app.errors import ValidationError
from app.services.status import TRANSITIONS, can_transition, check_transition

pytestmark = pytest.mark.unit


def rejected(current, new):
    with pytest.raises(ValidationError) as exc:
        check_transition(current, new)
    return exc.value


def test_unknown_target_status_exact_error():
    """Kills mutants 3, 5-9: message and details for a status that does not exist."""
    err = rejected("available", "lost")
    assert err.message == "Unknown status 'lost'."
    assert err.details == {"field": "status"}


@pytest.mark.parametrize("status", sorted(TRANSITIONS))
def test_same_status_exact_error(status):
    """Kills mutants 11-18: a no-op change is rejected with its own message."""
    err = rejected(status, status)
    assert err.message == f"Equipment is already '{status}'."
    assert err.details == {"field": "status"}


@pytest.mark.parametrize(
    "current, new, allowed",
    [
        ("booked", "under_maintenance", ["available", "out_of_service"]),
        ("out_of_service", "available", ["under_maintenance"]),
        ("out_of_service", "booked", ["under_maintenance"]),
    ],
)
def test_illegal_transition_lists_allowed_targets(current, new, allowed):
    """Kills mutants 24-33, 35: the client is told which moves ARE allowed, sorted."""
    err = rejected(current, new)
    assert err.message == f"Cannot change status from '{current}' to '{new}'."
    assert err.details == {"field": "status", "allowed": allowed}


def test_status_outside_state_machine_is_rejected_cleanly():
    """Kills can_transition 3, 5 and check_transition 36, 38.

    A corrupted DB row could hold an unknown current status. The rule must still
    answer False / raise ValidationError (HTTP 422), not crash with TypeError (500).
    """
    assert can_transition("scrapped", "available") is False
    err = rejected("scrapped", "available")
    assert err.details == {"field": "status", "allowed": []}
