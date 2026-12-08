# EXP-03: Simultaneous logins after the DEF-011 rate limiter (follow-up to PR #94)

**Quality attribute:** performance under concurrent logins · **Risk:** R10 (and R08) · **Owner:** Sofia
**Hypothesis:** the DEF-011 rate limiter (PR #94) held a global lock while checking the password hash, so
simultaneous logins were processed one at a time. Moving the hash check outside the lock should let them
run in parallel without changing the rate-limit behaviour.
**Method:** `scripts/exp03_login_burst.py` against a live Flask dev server (threaded) with real scrypt
hashing and a freshly seeded temporary database. Each round, 20 clients wait at a barrier, then log in at
the same moment with the correct password. 5 rounds, 100 logins per run; one warm-up login is not measured.
**Environment:** MacBook, 8 CPUs, Python 3.12, Flask development server, SQLite. 8 Dec 2026.

## Results
| Run | p50 | p95 | max | Whole burst of 20 |
|---|---|---|---|---|
| Before (lock held during hashing, PR #94) | 662 ms | 1,256 ms | 1,351 ms | 1,258-1,352 ms |
| After (lock only around the counter) | 244 ms | 413 ms | 423 ms | 255-425 ms |

All 200 logins returned 200 OK. Raw output: EXP-03-results-before.md, EXP-03-results-after.md.

## Interpretation
- Before: the median was about half the maximum and the maximum was about 20 x 63 ms, the signature of a
  queue: one scrypt check at a time, although 8 CPUs were available.
- After: the median is close to the maximum, so the logins ran in parallel; p95 fell by 67%.
- Not 20x faster: scrypt is CPU- and memory-bound, so 20 checks share 8 cores. Round 1 was slower
  (warm-up), rounds 2-5 were 255-287 ms.

## Fix and trade-off
`app/auth.py`: the lock is held only while reading the failure counter and while updating it; the
database lookup and `check_password_hash` run outside it. Behaviour is unchanged: 5 failures give HTTP 429
for 60 s, a success resets the counter. All 400 tests pass, including the 11 DEF-011 regression cases.
Trade-off: wrong guesses that are already in flight at the same moment are each still checked, so under a
concurrent attack the limit can be exceeded by the number of simultaneous requests; after that every attempt
is rejected with 429. This was judged acceptable: the alternative serialised every login for every user.

## Threats to validity
- Development server on a laptop; absolute numbers will differ in production.
- Correct passwords only: the failure path (counter updates under contention) is covered by the
  regression tests, not by this experiment.
- The limiter is still in memory: one server only (release-decision condition 1).
