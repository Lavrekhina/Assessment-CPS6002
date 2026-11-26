# Risk Register (adaptive)

Score = Likelihood (1–5) × Impact (1–5). **High ≥ 15, Medium 8–14, Low ≤ 7.** Test effort is prioritised by score.

**Adaptive risk modelling:** the register is re-scored at each milestone using evidence (defects found, coverage, mutation survivors, perf results). Every change goes in the revision log with its reason, so you can see how test priorities changed as the system evolved. Each risk has an owner who updates it.

| ID | Risk (potential failure) | Req | L | I | Score v1 (M1) | Score v2 (M2) | Score v3 (M3) | Mitigating tests | Owner | Status |
|----|--------------------------|-----|---|---|---------------|---------------|---------------|------------------|-------|--------|
| R01 | Overlapping bookings accepted (double booking) | REQ-02 | 3 | 5 | **15** | | | unit: `intervals_overlap` BVA + property tests. integration: conflict decision table. reliability: concurrent booking (EXP-02) | Melisa | Open |
| R02 | Booking boundary errors (touching slots rejected, 30 min / 168 h limits off-by-one) | REQ-02 | 2 | 3 | 12 | 6 (L2×I3) | | `test_booking_rules.py` (23 BVA), `test_properties.py` (duration properties), API duration BVA in `test_bookings.py` | Sofia | Mitigated, monitoring |
| R03 | Unauthorised user performs privileged action (privilege escalation / IDOR) | REQ-06 | 3 | 5 | **15** | | | permission decision table, IDOR tests on bookings/maintenance | Melisa | Open |
| R04 | Invalid status transition leaves equipment in inconsistent state | REQ-05 | 2 | 4 | 12 | 8 (L2×I4) | | state-transition unit tests (16 pairs), workflow integration | Sofia | Open (29 mutation survivors in status.py not yet analysed) |
| R05 | Critical fault doesn't take equipment out of service, so faulty kit gets booked | REQ-03 | 2 | 5 | 10 | | | integration workflow fault→status→booking rejected (`test_faults.py`) | Melisa | Open |
| R06 | Overdue maintenance miscalculated (date boundary / timezone) | REQ-04 | 2 | 3 | 9 | 6 (L2×I3) | | `test_overdue.py`: decision table + injected-clock tests across midnight | Sofia | Mitigated, monitoring |
| R07 | Injection (SQL / XSS) via search or fault description | NFR-01 | 2 | 5 | 10 | | | security tests, Bandit, manual exploratory | Gadah | Open |
| R08 | Brute-force login / weak session handling | NFR-01 | 4 | 4 | **16** | | | security tests, threat model | Gadah | Open |
| R09 | Partial writes on failure (e.g. maintenance started but equipment status not updated) | REQ-08 | 2 | 4 | 8 | | | reliability tests with fault injection | Sofia | Open |
| R10 | Slow responses as data grows (search, reports N+1) | NFR-02 | 3 | 3 | 9 | | | Locust experiments at 100 / 1,000 / 10,000 records (EXP-01) | Sofia | Open |
| R11 | UI inaccessible to keyboard / screen-reader users | NFR-04 | 3 | 4 | 12 | | | axe scans, keyboard-only exploratory sessions | Gadah | Open |
| R12 | Confusing error messages / feedback cause user mistakes | REQ-08 | 4 | 2 | 8 | | | exploratory charters, usability heuristics | Gadah | Open |
| R13 | AI-generated code contains unreviewed logic errors | All | 5 | 4 | **16** | **20 (L5×I4)** | | code review on every PR, mutation testing, coverage, partition-based unit tests | All | Open, raised |
| R14 | Tests give false confidence (weak assertions) | All | 4 | 4 | 12 | **16 (L4×I4)** | | mutation analysis, review of test quality, exact-message assertions (`test_validation_messages.py`) | Sofia | Open, raised |
| R15 | Regression introduced by defect fixes | All | 2 | 3 | 9 | 6 (L2×I3) | | regression-marked tests run in CI on every PR | All | Mitigated, monitoring |

L and I show the latest assessment; earlier scores stay in their version column.

## Revision log

| Date | Version | Risk | Change | Evidence / reason | By |
|------|---------|------|--------|-------------------|----|
| 2026-11-15 | v1 | all | Initial assessment from requirements review | requirements.md | Group |
| 2026-11-26 | v1 | all | Owners changed from streams A/B/C to the final split (Sofia, Melisa, Gadah) | Team agreement on stream allocation | Sofia |
| 2026-11-26 | v2 | R02 | L 4→2, score 12→6 | 23 BVA unit tests (#38), duration properties over 100 generated cases (#44), API duration BVA (#33); 0 defects found at any booking boundary | Sofia |
| 2026-11-26 | v2 | R04 | L 3→2, score 12→8 | All 16 status transitions unit tested. Not lowered further: 29 mutation survivors in status.py are not yet analysed | Sofia |
| 2026-11-26 | v2 | R06 | L 3→2, score 9→6 | Decision table + injected-clock tests across midnight (#39), 0 defects. Not lowered to 1: maintenance.py has 147 mutation survivors | Sofia |
| 2026-11-26 | v2 | R13 | L 4→5, score 16→20 (**raised**) | Evidence that the risk materialised: DEF-001 (lint), DEF-002 (CI config tested nothing), DEF-003 and DEF-004 (validation bugs) were all in AI-generated code | Sofia |
| 2026-11-26 | v2 | R14 | L 3→4, score 12→16 (**raised**) | DEF-002: mutation stage green while testing nothing. validation.py had 91 surviving mutants despite 56 passing tests; app-wide survivors flat (651→656) while coverage rose. Partly mitigated for validation.py (#43: 97.7%), other modules not yet analysed | Sofia |
| 2026-11-26 | v2 | R15 | L 3→2, score 9→6 | Regression tests for DEF-003/DEF-004 run on every PR; full suite on 3 Python versions; no regressions observed | Sofia |

> Melisa and Gadah: please add v2 scores and log rows for your own risks (R01, R03, R05 / R07, R08, R11, R12) before 30 Nov.
