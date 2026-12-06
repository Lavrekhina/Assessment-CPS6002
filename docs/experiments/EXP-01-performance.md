# EXP-01: Performance of read endpoints under load (issue #23, NFR-02)

**Quality attribute:** performance · **Risk:** R10 · **Owner:** Sofia
**Hypothesis (NFR-02):** p95 response time < 300 ms for read endpoints at 20 concurrent users, failure rate < 1%.
**Independent variables:** concurrent users (5, 20, 50); data volume (5 vs 1,005 equipment items).
**Dependent variables:** p50 and p95 per endpoint, failure %, throughput.
**Method:** Locust headless (tests/performance/locustfile.py: browse 5 : search 3 : my bookings 1, wait 0.5–2 s,
one login per user at start) via scripts/exp01_performance.py. 3 runs × 30 s per level. Server logging at
WARNING so log I/O does not distort timings. 1,005 items added with scripts/seed_bulk_equipment.py.
**Environment:** MacBook (Apple Silicon), Python 3.12, Flask development server (threaded), SQLite.

## Results (v2, per endpoint): EXP-01-v2-5-items.md, EXP-01-v2-1005-items.md
| Users | Items | Worst read-endpoint p95 (mean) | Login p95 (runs) | Throughput | NFR-02 |
|---|---|---|---|---|---|
| 5 | 5 | 28 ms | 100–130 ms | 4.0 req/s | PASS |
| 20 | 5 | 12 ms | 490–1,000 ms | 16.1 req/s | PASS |
| 50 | 5 | 11 ms | 1,100–1,400 ms | 39.7 req/s | PASS |
| 5 | 1,005 | 19 ms | 97–130 ms | 4.1 req/s | PASS |
| 20 | 1,005 | 19 ms | 440–650 ms | 16.3 req/s | PASS |
| 50 | 1,005 | 90 ms | 1,700–8,800 ms | 36.0 req/s | PASS |

0 failures in every run.

## Method correction (v1 → v2)
The first version judged NFR-02 on Locust's single "Aggregated" p95. Results were erratic: the same setup
gave FAIL (p95 496 ms and 1,433 ms) in one run and PASS (40 ms and 89 ms) in a re-run
(EXP-01-v1-aggregate-*.md, EXP-01-v1-aggregate-rerun-*.md). A per-endpoint diagnostic
(EXP-01-diagnostic-50users-1005items.csv) showed every GET endpoint fast and POST /api/login at ~6.6 s.
Logins were ~4–5% of requests, so the aggregate p95 flipped depending on whether logins were just above or
below 5% of the mix. It measured the request mix, not the server. v2 reports each endpoint separately.

## Interpretation
- NFR-02 is met for all read endpoints at all tested loads and data volumes, with large headroom.
- Data volume has a small effect visible only at 50 users (read p95 ~10 ms → 58–90 ms).
- Login latency grows with simultaneous logins (scrypt is deliberately slow and CPU-heavy). Not an NFR-02
  breach, but a residual risk: many users logging in at once (e.g. a lab class) would wait seconds.
  Mitigations: several server workers in production, rate limiting (also reduces brute-force risk R08).
- Throughput scales linearly with users, so the server was not saturated: this shows the target is met,
  not the maximum capacity.

## Threats to validity
- Development server on a laptop, not a production server; absolute numbers will differ.
- Short runs (30 s) and 3 repetitions; one login outlier (8.8 s) shows high variance under contention.
- Synthetic data and a fixed browsing mix; real usage may differ.
- Laptop background activity may add noise.
