# EXP-02: Concurrent bookings for the same slot (issue #24, DEF-007 #49)

**Quality attribute:** reliability / data integrity · **Risk:** R01 (double booking), R09 · **Owner:** Sofia
**Hypothesis:** when 20 clients request the same equipment slot at the same instant, exactly one booking is created (BR-B5).
**Method:** scripts/exp02_concurrent_bookings.py against a live Flask server (threaded dev server, SQLite).
20 logged-in clients per round wait at a barrier, then POST the same slot together. Fresh slot each round.
Every request carries an X-Request-ID so results can be traced in the server's JSON log.
**Environment:** macOS (Apple Silicon), Python 3.12, Flask dev server, commit on branch test/24-reliability-def-007.

## Results
| Run | Rounds | Rounds with >1 booking | Worst round |
|---|---|---|---|
| Before fix | 10 | **10 / 10** | 20 bookings for one slot (rounds 3-10) |
| After fix | 30 | **0 / 30** | 1 booking, 19 conflicts (every round) |

Raw output: EXP-02-results-before.md, EXP-02-results-after.md. Server log: EXP-02-server-log-before.jsonl.

## Investigation (observability)
Filtering booking_created events by request ID showed multiple bookings per round, all within the same second
(e.g. round 1: requests u0, u1, u3, u6 each created a booking). This confirmed the duplicates came from
truly simultaneous requests, not from a retry or a client bug.

## Root cause
create_booking ran the conflict check and the INSERT as two separate steps with no lock (check-then-act race):
all concurrent requests passed the check before any insert was committed.

## Fix
The check and insert now run in one SQLite write transaction (BEGIN IMMEDIATE ... COMMIT, rollback on error),
so concurrent writers are serialised and each later request sees the earlier booking as a conflict.
Regression test: tests/reliability/test_concurrent_booking.py (12 clients x 10 rounds; fails 3/3 on the old code,
passes 15/15 on the fixed code), runs in CI on every PR.

## Interpretation and threats to validity
- Timing-dependent: the same experiment failed 3/10 rounds on Linux and 10/10 on macOS. One passing run proves
  nothing for concurrency, so repeated rounds are essential.
- Dev server and SQLite only. A production setup with several worker processes or another database would need
  its own locking strategy (e.g. a unique constraint or row locks); the fix relies on SQLite's single-writer lock.
- Writes are now serialised, which could limit booking throughput under heavy load. See the performance
  experiment EXP-01 (#23).
