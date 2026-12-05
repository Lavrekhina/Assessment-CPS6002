# Risk Register (adaptive)

Score = Likelihood (1–5) × Impact (1–5). **High ≥ 15, Medium 8–14, Low ≤ 7.** Test effort is prioritised by score.

**Adaptive risk modelling:** the register is re-scored at each milestone using evidence (defects found, coverage, mutation survivors, perf results). Every change goes in the revision log with its reason, so you can see how test priorities changed as the system evolved. Each risk has an owner who updates it.

L and I represent the latest recorded assessment for each risk. Historical scores are retained in the milestone columns, with changes explained in the revision log. Retrospective V2 assessments are explicitly identified.

| ID | Risk (potential failure) | Req | L | I | Score v1 (M1) | Score v2 (M2) | Score v3 (M3) | Mitigating tests | Owner | Status |
|----|--------------------------|-----|---|---|---------------|---------------|---------------|------------------|-------|--------|
| R01 | Overlapping bookings accepted (double booking) | REQ-02 | 2 | 5 | **15** | **20 (L4×I5)** | 10 (L2×I5) | unit: `intervals_overlap` BVA + property tests. integration: conflict decision table. reliability: concurrent booking regression (DEF-007, EXP-02: 0/30 double bookings after fix) | Melisa | Mitigated, monitoring |
| R02 | Booking boundary errors (touching slots rejected, 30 min / 168 h limits off-by-one) | REQ-02 | 1 | 3 | 12 | 6 (L2×I3) | 3 (L1×I3) | `test_booking_rules.py` (23 BVA), `test_properties.py` (duration properties), API duration BVA in `test_bookings.py`, `test_booking_contract.py` (cancel end_time == now BVA, purpose 200/201) | Sofia | Mitigated, monitoring |
| R03 | Unauthorised user performs privileged action (privilege escalation / IDOR) | REQ-06 | 2 | 5 | **15** | 10 (L2×I5) | | permission decision table, IDOR tests on bookings/maintenance, technician booking rejection and booking cancellation permission tests | Melisa | Open |
| R04 | Invalid status transition leaves equipment in inconsistent state | REQ-05 | 1 | 4 | 12 | 8 (L2×I4) | 4 (L1×I4) | state-transition unit tests (16 pairs), workflow integration, `test_status_messages.py` (status.py mutation 100%) | Sofia | Mitigated, monitoring |
| R05 | Critical fault doesn't take equipment out of service, so faulty kit gets booked | REQ-03 | 1 | 5 | 10 | 5 (L1×I5) | | integration workflow fault→status→booking rejected→maintenance→booking accepted | Melisa | Open |
| R06 | Overdue maintenance miscalculated (date boundary / timezone) | REQ-04 | 2 | 3 | 9 | 6 (L2×I3) | 6 (L2×I3) | `test_overdue.py`: decision table + injected-clock tests across midnight | Sofia | Mitigated, monitoring |
| R07 | Injection (SQL / XSS) via search or fault description | NFR-01 | 1 | 5 | 10 | 10 (L2×I5, retrospective) | 5 (L1×I5) | Exploratory special-character testing; T03 SQL injection scenarios passed but wildcard cases failed (DEF-012, #76); T04 passed; Bandit; manual B608 review (#65, #66) | Gadah | Open – reduced residual risk |
| R08 | Brute-force login / weak session handling | NFR-01 | 5 | 4 | **16** | **16 (L4×I4, retrospective)** | **20 (L5×I4)** | STRIDE T01/T02/T05; defect #64; rate-limiting remediation and regression required | Gadah | Open – high residual risk |
| R09 | Partial writes on failure (e.g. maintenance started but equipment status not updated) | REQ-08 | 2 | 4 | 8 | | 8 (L2×I4) | reliability tests with fault injection | Sofia | Open – no fault-injection test |
| R10 | Slow responses as data grows (search, reports N+1) | NFR-02 | 2 | 3 | 9 | | 6 (L2×I3) | Locust experiments (EXP-01) | Sofia | Mitigated for reads; login burst residual |
| R11 | UI inaccessible to keyboard / screen-reader users | NFR-04 | 2 | 4 | 12 | 8 (L2×I4, retrospective) | 8 (L2×I4) | 14 passing accessibility scenarios; successful keyboard-only booking; screen-reader testing outstanding (#62) | Gadah | Open – reduced residual risk |
| R12 | Confusing error messages / feedback cause user mistakes | REQ-08 | 4 | 2 | 8 | 8 (L4×I2, retrospective) | 8 (L4×I2) | Exploratory charters; Nielsen heuristics; Q3-USE-001 and Q3-USE-002 (#60); regression required | Gadah | Open – defects reported |
| R13 | AI-generated code contains unreviewed logic errors | All | 5 | 4 | **16** | **20 (L5×I4)** | **20 (L5×I4)** | code review on every PR, mutation testing, coverage, partition-based unit tests | All | Open – materialised repeatedly |
| R14 | Tests give false confidence (weak assertions) | All | 3 | 4 | 12 | **16 (L4×I4)** | 12 (L3×I4) | mutation analysis, review of test quality, exact-message assertions (`test_validation_messages.py`), `test_status_messages.py`, `test_booking_contract.py` | Sofia | Open, reduced (services mutation 54% → 64%, below 70% target) |
| R15 | Regression introduced by defect fixes | All | 2 | 3 | 9 | 6 (L2×I3) | 6 (L2×I3) | regression-marked tests run in CI on every PR | All | Mitigated, monitoring |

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
| 2026-11-28 | v2 | R01 | L 3→4; score 15→20 | DEF-007 demonstrated that concurrent booking requests could create overlapping reservations despite passing sequential overlap tests. Concurrency regression testing remains a priority, and the effectiveness of the correction must be monitored. | Melisa |
| 2026-11-28 | v2 | R03 | L 3→2; score 15→10 | Passing role-based decision table tests, technician booking rejection and booking cancellation permission tests reduce the assessed likelihood of unauthorised actions. Untested authorisation scenarios remain a residual risk. | Melisa |
| 2026-11-28 | v2 | R05 | L 2→1; score 10→5 | Passing integration tests demonstrate that a critical fault makes equipment unavailable, prevents booking and permits booking again following maintenance completion. Concurrent operations and partial failures remain unverified. | Melisa |
| 2026-12-02 | v2 (retrospective) | R07 | 10 → 10; L2 × I5 | M2 exploratory search testing included special characters, apostrophes and Unicode. Targeted security testing was still required. | Gadah |
| 2026-12-02 | v2 (retrospective) | R08 | 16 → 16; L4 × I4 | Insufficient M2 evidence to justify reducing authentication-related risk. | Gadah |
| 2026-12-02 | v2 (retrospective) | R11 | 12 → 8; L3→2, I4 unchanged | Accessibility audit dated 30 November: 14/14 automated scenarios passed and keyboard-only booking completed successfully. Screen-reader testing remained outstanding (#62). | Gadah |
| 2026-12-02 | v2 (retrospective) | R12 | 8 → 8; L4 × I2 | Exploratory testing identified Q3-USE-001 and Q3-USE-002 (#60). Remediation and regression verification remained outstanding. | Gadah |
| 2026-12-02 | v3 | R07 | 10 → 5; L2→1, I5 unchanged | STRIDE T03/T04 passed. Bandit reported no findings and manual B608 review supported safe parameter binding in the inspected query (#65, #66). Untested injection paths remain a residual risk. | Gadah |
| 2026-12-02 | v3 | R08 | 16 → 20; L4→5, I4 unchanged | T01 confirmed no observed throttling or lockout after 20 unsuccessful API login attempts. Defect #64 remains outstanding despite successful session-handling tests. Prioritise remediation and regression testing. | Gadah |
| 2026-12-02 | v3 | R11 | 8 → 8; L2 × I4 | Retained M2 assessment. Automated scans and one keyboard-only journey cannot establish full WCAG 2.2 AA conformance. Further manual and screen-reader testing required. | Gadah |
| 2026-12-02 | v3 | R12 | 8 → 8; L4 × I2 | No verified remediation of the reported usability defects. Successful functional validation does not eliminate confusing feedback or unnecessary user actions. | Gadah |
| 2026-12-03 | — | all | Combined the three concurrent register updates (#48 Sofia, #58 Melisa, #67 Gadah) into one table; no scores changed during the merge | Merge of PRs #48, #58, #67 | Sofia |
| 2026-12-03 | v3 | R06, R15 | Unchanged | No new failures | Sofia |
| 2026-12-03 | v3 | R04 | L 2→1, score 8→4 | status.py mutation 33% → 100% (29 survivors killed, 0 equivalent), PR #72 | Sofia |
| 2026-12-03 | v3 | R02 | L 2→1, score 6→3 | bookings.py mutation 63% → 90%; all 104 killable survivors killed, including the untested cancel boundary end_time == now (PR #72) | Sofia |
| 2026-12-03 | v3 | R09 | Unchanged (8) | DEF-007 fix wraps booking check+insert in one transaction with rollback, but no fault-injection test was run; partial writes elsewhere remain unverified | Sofia |
| 2026-12-03 | v3 | R10 | L 3→2, score 9→6 | EXP-01: all read endpoints p95 ≤ 90 ms at 50 users with 1,005 items, 0 failures. Residual: simultaneous logins reach 1–9 s (scrypt). Server not saturated, so maximum capacity unknown | Sofia |
| 2026-12-03 | v3 | R13 | Unchanged (20) | Risk materialised again: DEF-006, DEF-007 and DEF-008 were also in AI-generated code. Mitigation (review + tests) works but the likelihood stays high | Sofia |
| 2026-12-03 | v3 | R14 | L 4→3, score 16→12 | validation.py 29% → 98% (#43), status.py 33% → 100% and bookings.py 63% → 90% (#72); coverage 79% → 90% (#69). Not lower: services overall only 64% (target 70%); maintenance, equipment, reports and faults not yet analysed | Sofia |
| 2026-12-03 | v3 follow-up | R07 | 5 → 5; L1 × I5 retained provisionally | Strengthened T03 assertions identified incorrect wildcard handling (DEF-012, #76). SQL injection scenarios passed and parameter binding remains in use. T03 is now a partial pass. The finding does not establish SQL injection. Retain the existing score pending team review; untested injection paths remain a residual risk. | Gadah |
| 2026-12-05 | v3 | R01 | L 4→2; score 20→10 | DEF-007 was corrected using BEGIN IMMEDIATE to make the booking conflict check and insertion atomic (PR #50). EXP-02 recorded 0/30 double bookings after the fix. Impact remains 5 because overlapping bookings would still have serious consequences. Likelihood remains 2 because the experiment covers selected concurrency conditions rather than all possible workloads. Continue monitoring through concurrency regression tests. | Melisa |
