# Risk Register (adaptive)

Score = Likelihood (1–5) × Impact (1–5). **High ≥ 15, Medium 8–14, Low ≤ 7.** Test effort is prioritised by score.

**Adaptive risk modelling:** the register is re-scored at each milestone using evidence (defects found, coverage, mutation survivors, perf results). Every change goes in the revision log with its reason, so you can see how test priorities changed as the system evolved. Each risk has an owner who updates it.

L and I represent the latest recorded assessment for each risk. Historical scores are retained in the milestone columns, with changes explained in the revision log. Retrospective V2 assessments are explicitly identified.

| ID | Risk (potential failure) | Req | L | I | Score v1 (M1) | Score v2 (M2) | Score v3 (M3) | Mitigating tests | Owner | Status |
|----|--------------------------|-----|---|---|---------------|---------------|---------------|------------------|-------|--------|
| R01 | Overlapping bookings accepted (double booking) | REQ-02 | 3 | 5 | **15** | | | unit: `intervals_overlap` BVA. integration: conflict decision table. reliability: concurrent booking | B | Open |
| R02 | Booking boundary errors (touching slots rejected, 30 min / 168 h limits off-by-one) | REQ-02 | 4 | 3 | 12 | | | unit BVA on `validate_booking_window` | A | Open |
| R03 | Unauthorised user performs privileged action (privilege escalation / IDOR) | REQ-06 | 3 | 5 | **15** | | | permission decision table, IDOR tests on bookings/maintenance | B | Open |
| R04 | Invalid status transition leaves equipment in inconsistent state | REQ-05 | 3 | 4 | 12 | | | state-transition unit tests (16 pairs), workflow integration | A | Open |
| R05 | Critical fault doesn't take equipment out of service, so faulty kit gets booked | REQ-03 | 2 | 5 | 10 | | | integration workflow fault→status→booking rejected | B | Open |
| R06 | Overdue maintenance miscalculated (date boundary / timezone) | REQ-04 | 3 | 3 | 9 | | | unit BVA on `is_overdue` with injected clock | A | Open |
| R07 | Injection (SQL / XSS) via search or fault description | NFR-01 | 1 | 5 | 10 | 10 | 5 | Exploratory special-character testing; STRIDE T03/T04; Bandit; manual B608 review (#65, #66) | B | Open – reduced residual risk |
| R08 | Brute-force login / weak session handling | NFR-01 | 5 | 4 | **16** | **16** | **20** | STRIDE T01/T02/T05; defect #64; rate-limiting remediation and regression required | B | Open – high residual risk |
| R09 | Partial writes on failure (e.g. maintenance started but equipment status not updated) | REQ-08 | 2 | 4 | 8 | | | reliability tests with fault injection | C | Open |
| R10 | Slow responses as data grows (search, reports N+1) | NFR-02 | 3 | 3 | 9 | | | Locust experiments at 100 / 1,000 / 10,000 records | C | Open |
| R11 | UI inaccessible to keyboard / screen-reader users | NFR-04 | 2 | 4 | 12 | 8 | 8 | 14 passing accessibility scenarios; successful keyboard-only booking; screen-reader testing outstanding (#62) | C | Open – reduced residual risk |
| R12 | Confusing error messages / feedback cause user mistakes | REQ-08 | 4 | 2 | 8 | 8 | 8 | Exploratory charters; Nielsen heuristics; Q3-USE-001 and Q3-USE-002 (#60); regression required | C | Open – defects reported |
| R13 | AI-generated code contains unreviewed logic errors | All | 4 | 4 | **16** | | | code review on every PR, mutation testing, coverage | All | Open |
| R14 | Tests give false confidence (weak assertions) | All | 3 | 4 | 12 | | | mutation analysis, review of test quality | A | Open |
| R15 | Regression introduced by defect fixes | All | 3 | 3 | 9 | | | regression-marked tests run in CI on every PR | All | Open |

## Revision log

| Date | Version | Risk | Change | Evidence / reason | By |
|------|---------|------|--------|-------------------|----|
| 2026-11-15 | v1 | all | Initial assessment from requirements review | requirements.md | Group |
| 2026-12-02 | v2 (retrospective) | R07 | 10 → 10; L2 × I5 | M2 exploratory search testing included special characters, apostrophes and Unicode. Targeted security testing was still required. | Gadah |
| 2026-12-02 | v2 (retrospective) | R08 | 16 → 16; L4 × I4 | Insufficient M2 evidence to justify reducing authentication-related risk. | Gadah |
| 2026-12-02 | v2 (retrospective) | R11 | 12 → 8; L3→2, I4 unchanged | Accessibility audit dated 30 November: 14/14 automated scenarios passed and keyboard-only booking completed successfully. Screen-reader testing remained outstanding (#62). | Gadah |
| 2026-12-02 | v2 (retrospective) | R12 | 8 → 8; L4 × I2 | Exploratory testing identified Q3-USE-001 and Q3-USE-002 (#60). Remediation and regression verification remained outstanding. | Gadah |
| 2026-12-02 | v3 | R07 | 10 → 5; L2→1, I5 unchanged | STRIDE T03/T04 passed. Bandit reported no findings and manual B608 review supported safe parameter binding in the inspected query (#65, #66). Untested injection paths remain a residual risk. | Gadah |
| 2026-12-02 | v3 | R08 | 16 → 20; L4→5, I4 unchanged | T01 confirmed no observed throttling or lockout after 20 unsuccessful API login attempts. Defect #64 remains outstanding despite successful session-handling tests. Prioritise remediation and regression testing. | Gadah |
| 2026-12-02 | v3 | R11 | 8 → 8; L2 × I4 | Retained M2 assessment. Automated scans and one keyboard-only journey cannot establish full WCAG 2.2 AA conformance. Further manual and screen-reader testing required. | Gadah |
| 2026-12-02 | v3 | R12 | 8 → 8; L4 × I2 | No verified remediation of the reported usability defects. Successful functional validation does not eliminate confusing feedback or unnecessary user actions. | Gadah |

> Example of an adaptive update: "R01 raised L 3→4 after DEF-003 (concurrent POSTs created two overlapping bookings). Added reliability experiment EXP-02." Or "R06 lowered after mutation score on maintenance.py reached 95%."
