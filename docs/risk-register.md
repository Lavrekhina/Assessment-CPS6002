# Risk Register (adaptive)

Score = Likelihood (1–5) × Impact (1–5). **High ≥ 15, Medium 8–14, Low ≤ 7.** Test effort is prioritised by score.

**Adaptive risk modelling:** the register is re-scored at each milestone using evidence (defects found, coverage, mutation survivors, perf results). Every change goes in the revision log with its reason, so you can see how test priorities changed as the system evolved. Each risk has an owner who updates it.

| ID | Risk (potential failure) | Req | L | I | Score v1 (M1) | Score v2 (M2) | Score v3 (M3) | Mitigating tests | Owner | Status |
|----|--------------------------|-----|---|---|---------------|---------------|---------------|------------------|-------|--------|
| R01 | Overlapping bookings accepted (double booking) | REQ-02 | 4 | 5 | **15** | **20** | | unit: `intervals_overlap` BVA. integration: conflict decision table. reliability: concurrent booking regression (DEF-007) | B | Open |
| R02 | Booking boundary errors (touching slots rejected, 30 min / 168 h limits off-by-one) | REQ-02 | 4 | 3 | 12 | | | unit BVA on `validate_booking_window` | A | Open |
| R03 | Unauthorised user performs privileged action (privilege escalation / IDOR) | REQ-06 | 2 | 5 | **15** | 10 | | permission decision table, IDOR tests on bookings/maintenance, technician booking rejection and booking cancellation permission tests | B | Open |
| R04 | Invalid status transition leaves equipment in inconsistent state | REQ-05 | 3 | 4 | 12 | | | state-transition unit tests (16 pairs), workflow integration | A | Open |
| R05 | Critical fault doesn't take equipment out of service, so faulty kit gets booked | REQ-03 | 1 | 5 | 10 | 5 | | integration workflow fault→status→booking rejected→maintenance→booking accepted | B | Open |
| R06 | Overdue maintenance miscalculated (date boundary / timezone) | REQ-04 | 3 | 3 | 9 | | | unit BVA on `is_overdue` with injected clock | A | Open |
| R07 | Injection (SQL / XSS) via search or fault description | NFR-01 | 2 | 5 | 10 | | | security tests, Bandit, manual exploratory | B | Open |
| R08 | Brute-force login / weak session handling | NFR-01 | 4 | 4 | **16** | | | security tests, threat model | B | Open |
| R09 | Partial writes on failure (e.g. maintenance started but equipment status not updated) | REQ-08 | 2 | 4 | 8 | | | reliability tests with fault injection | C | Open |
| R10 | Slow responses as data grows (search, reports N+1) | NFR-02 | 3 | 3 | 9 | | | Locust experiments at 100 / 1,000 / 10,000 records | C | Open |
| R11 | UI inaccessible to keyboard / screen-reader users | NFR-04 | 3 | 4 | 12 | | | axe scans, keyboard-only exploratory sessions | C | Open |
| R12 | Confusing error messages / feedback cause user mistakes | REQ-08 | 4 | 2 | 8 | | | exploratory charters, usability heuristics | C | Open |
| R13 | AI-generated code contains unreviewed logic errors | All | 4 | 4 | **16** | | | code review on every PR, mutation testing, coverage | All | Open |
| R14 | Tests give false confidence (weak assertions) | All | 3 | 4 | 12 | | | mutation analysis, review of test quality | A | Open |
| R15 | Regression introduced by defect fixes | All | 3 | 3 | 9 | | | regression-marked tests run in CI on every PR | All | Open |

## Revision log

| Date | Version | Risk | Change | Evidence / reason | By |
|------|---------|------|--------|-------------------|----|
| 2026-11-15 | v1 | all | Initial assessment from requirements review | requirements.md | Group |
| 2026-11-28 | v2 | R01 | L 3→4; score 15→20 | DEF-007 demonstrated that concurrent booking requests could create overlapping reservations despite passing sequential overlap tests. Concurrency regression testing remains a priority, and the effectiveness of the correction must be monitored. | Melisa |
| 2026-11-28 | v2 | R03 | L 3→2; score 15→10 | Passing role-based decision table tests, technician booking rejection and booking cancellation permission tests reduce the assessed likelihood of unauthorised actions. Untested authorisation scenarios remain a residual risk. | Melisa |
| 2026-11-28 | v2 | R05 | L 2→1; score 10→5 | Passing integration tests demonstrate that a critical fault makes equipment unavailable, prevents booking and permits booking again following maintenance completion. Concurrent operations and partial failures remain unverified. | Melisa |

> Example of an adaptive update: "R01 raised L 3→4 after DEF-003 (concurrent POSTs created two overlapping bookings). Added reliability experiment EXP-02." Or "R06 lowered after mutation score on maintenance.py reached 95%."