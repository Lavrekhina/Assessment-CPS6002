"""Equipment status state machine (requirement 5).

    available ──► booked ──► available
        │  ▲         │
        │  │         ▼
        ▼  │     out_of_service ◄──┐
    under_maintenance ─────────────┘
        ▲                │
        └── out_of_service

Allowed transitions are held as data so a state-transition test table can be
generated directly from it.
"""
from ..errors import ValidationError

STATUSES = ("available", "booked", "under_maintenance", "out_of_service")

TRANSITIONS = {
    "available": {"booked", "under_maintenance", "out_of_service"},
    "booked": {"available", "out_of_service"},
    "under_maintenance": {"available", "out_of_service"},
    "out_of_service": {"under_maintenance"},
}

# Statuses in which new bookings may be made.
BOOKABLE_STATUSES = {"available", "booked"}


def can_transition(current, new):
    return new in TRANSITIONS.get(current, set())


def check_transition(current, new):
    if new not in STATUSES:
        raise ValidationError(f"Unknown status '{new}'.", {"field": "status"})
    if current == new:
        raise ValidationError(f"Equipment is already '{new}'.", {"field": "status"})
    if not can_transition(current, new):
        raise ValidationError(
            f"Cannot change status from '{current}' to '{new}'.",
            {"field": "status", "allowed": sorted(TRANSITIONS.get(current, set()))},
        )
    return new
