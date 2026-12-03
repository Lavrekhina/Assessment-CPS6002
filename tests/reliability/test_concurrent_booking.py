"""Reliability regression test for DEF-007 (owner: Sofia, issue #24).

Simultaneous requests for the same slot must produce exactly ONE booking.
The full experiment against a live server is scripts/exp02_concurrent_bookings.py
(EXP-02); this in-process version runs on every PR so the race cannot return.
"""
import threading
from datetime import datetime, timedelta

import pytest

pytestmark = [pytest.mark.reliability, pytest.mark.regression]

CLIENTS = 12
ROUNDS = 10


def test_simultaneous_bookings_for_one_slot_create_exactly_one(login, ctx):
    """DEF-007: check-then-insert race allowed 2-5 bookings for one slot."""
    from app.db import get_db

    clients = [login(name) for name in ["acad1", "acad2", "admin"] * (CLIENTS // 3)]
    first = datetime(2026, 12, 10, 8, 0)
    for r in range(ROUNDS):
        start = first + timedelta(hours=2 * r)
        body = {
            "equipment_id": 2,
            "start_time": start.strftime("%Y-%m-%dT%H:%M"),
            "end_time": (start + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M"),
        }
        barrier = threading.Barrier(len(clients))
        codes = []

        def book(c, body=body, barrier=barrier, codes=codes):
            barrier.wait()
            codes.append(c.post("/api/bookings", json=body).status_code)

        threads = [threading.Thread(target=book, args=(c,)) for c in clients]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        stored = get_db().execute(
            "SELECT COUNT(*) FROM bookings WHERE equipment_id = 2 AND start_time = ? AND status = 'active'",
            (body["start_time"],),
        ).fetchone()[0]
        assert (codes.count(201), stored) == (1, 1), f"round {r}: responses={sorted(codes)}, stored={stored}"
