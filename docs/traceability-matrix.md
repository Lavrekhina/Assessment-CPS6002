# Traceability Matrix: Requirements → Risks → Tests → Results

Update this whenever you add a test file or close a defect. Test IDs are pytest node IDs, so anyone can run them.
"Pass (PR #NN)" means the test passes on that PR's branch and is waiting to be merged. "TBC" rows are for the owner to confirm.

## Shared smoke tests

| Req | Risks | Test level | Test(s) | Technique | Owner | Last result | Defects |
|-----|-------|-----------|---------|-----------|-------|-------------|---------|
| REQ-01 | R07 | Integration | `tests/test_smoke.py::test_seeded_equipment_visible` | Smoke | Group | Pass | |
| REQ-02 | R01, R02 | Integration | `tests/test_smoke.py::test_booking_happy_path` | Smoke | Group | Pass | |
| REQ-03 | R05 | Integration | `tests/test_smoke.py::test_fault_happy_path` | Smoke | Group | Pass | |
| REQ-04 | R06 | Integration | `tests/test_smoke.py::test_maintenance_happy_path` | Smoke | Group | Pass | |
| REQ-07 | | Integration | `tests/test_smoke.py::test_report_summary` | Smoke | Group | Pass | |

## Functional requirements

| Req | Risks | Test level | Test(s) | Technique | Owner | Last result | Defects |
|-----|-------|-----------|---------|-----------|-------|-------------|---------|
| REQ-01, REQ-08 | R12, R14 | Unit | `tests/unit/test_validation.py` | EP + BVA (string lengths 0/1/max/max+1, asset tag, dates) | Sofia | Pass | DEF-003 (#35), DEF-004 (#37) |
| REQ-01, REQ-08 | R12, R14 | Unit | `tests/unit/test_validation_messages.py` | Mutation-driven exact message and details assertions | Sofia | Pass; validation.py mutation 98% | |
| REQ-01, REQ-02 | R02, R14 | Unit | `tests/unit/test_properties.py` | Property-based (hypothesis) with an independent overlap oracle | Sofia | Pass | |
| REQ-02 | R02 | Unit | `tests/unit/test_booking_rules.py` | BVA (29/30 min, 168 h, start == now, touching intervals) | Sofia | Pass | |
| REQ-02, REQ-06, REQ-08 | R02, R03, R14 | Integration | `tests/integration/test_booking_contract.py` | Mutation-driven: error contract, purpose BVA 200/201, visibility by role, cancel boundary end == now | Sofia | Pass; bookings.py mutation 90% (PR #72) | |
| REQ-02 | R01 | Reliability | `tests/reliability/test_concurrent_booking.py` | Concurrency regression (12 clients x 10 rounds) | Sofia | Pass (failed 3/3 before fix) | DEF-007 (#49) |
| REQ-03 | R05 | Integration | `tests/integration/test_fault_lifecycle.py` | State transition (BR-F3, 9 pairs) + BVA (BR-F4, 4/5 chars) | Sofia | Pass (PR #69) | |
| REQ-01 to REQ-04 | R03, R12 | Integration | `tests/integration/test_web_flows.py` | HTML form flows with CSRF tokens (14 tests) | Sofia | Pass (PR #69) | |
| REQ-04 | R06 | Unit | `tests/unit/test_overdue.py` | BVA with injected clock (yesterday / today / tomorrow / completed) | Sofia | Pass | |
| REQ-04 | R04, R09, R14 | Integration | `tests/integration/test_maintenance_contract.py` | Mutation-driven: error contract (BR-M1/M2/M5), notes BVA 500/501, permissions, filters, fault injection | Sofia | Pass (30 cases); maintenance.py mutation 92% | |
| REQ-05 | R04 | Unit | `tests/unit/test_status_transitions.py` | State transition (16 pairs) | Sofia | Pass | |
| REQ-05 | R04 | Unit | `tests/unit/test_status_messages.py` | Mutation-driven exact errors, unknown state | Sofia | Pass; status.py mutation 100% (PR #72) | |
| REQ-06 | R03 | Integration | `tests/integration/test_permissions_decision_table.py` | Decision table (7 actions x 3 roles) | Melisa | Pass | |
| REQ-01 | | Integration | `tests/integration/test_bookings.py` | Equipment deletion protection | Melisa | Pass | |
| REQ-02 | R01, R02 | Integration | `tests/integration/test_bookings.py` | BVA, EP, decision tables, business rule testing | Melisa | Pass (32 tests in file) | |
| REQ-03 | R05 | Integration | `tests/integration/test_faults.py` | Critical fault workflow testing | Melisa | Pass | |
| REQ-04, REQ-05 | R04, R05 | Integration | `tests/integration/test_faults.py` | Fault-maintenance-booking workflow and state transitions | Melisa | Pass | |
| REQ-06 | R03 | Integration | `tests/integration/test_bookings.py` | Role-based decision table and cancellation permissions | Melisa | Pass | |
| REQ-08 | | Integration | `tests/integration/test_bookings.py::test_booking_persists_across_app_restart` | Persistence across application instances | Melisa | Pass | |
| REQ-08 | R12 | Integration | `tests/integration/test_api_errors.py` | Negative testing and structured error validation | Melisa | Pass | |
| REQ-02, REQ-08 | R12, R15 | Integration | `tests/integration/test_booking_filter_regression.py` | EP, regression and Postman | Melisa | Pass (follow-up merged in #55) | DEF-006 (#47) |
| REQ-02, REQ-08 | R09, R12, R15 | Integration | `tests/integration/test_booking_equipment_id_regression.py` | EP, regression, database verification and Postman | Melisa | Pass (merged in #57; follow-up open) | DEF-008 (#56) |
| REQ-03, REQ-08 | R05, R09, R15 | Integration | `tests/integration/test_fault_equipment_id_regression.py::test_fault_rejects_invalid_equipment_id` | EP, regression, database and equipment status verification | Melisa | 2 failed before fix; 2 passed after fix | DEF-008 (#56) |
| REQ-04, REQ-08 | R09, R15 | Integration | `tests/integration/test_maintenance_equipment_id_regression.py::test_maintenance_rejects_invalid_equipment_id` | EP, regression and database verification | Melisa | 2 failed before fix; 2 passed after fix | DEF-008 (#56) |
| REQ-08 | R15 | Unit | `tests/unit/test_integer_validation.py` | EP, type conversion and structured validation errors | Melisa | 9 passed | DEF-008 (#56) |

## Non-functional requirements

| Req | Risks | Test level | Test(s) | Technique | Owner | Last result | Defects |
|-----|-------|-----------|---------|-----------|-------|-------------|---------|
| NFR-02 | R10 | Performance | EXP-01: `tests/performance/locustfile.py`, `scripts/exp01_performance.py` | Load experiment, per-endpoint p95 | Sofia | Pass: read p95 <= 90 ms at 50 users, 1,005 items | |
| NFR-02, NFR-01 | R08, R10 | Performance | EXP-03: `scripts/exp03_login_burst.py` | Concurrency experiment, before/after a fix | Sofia | Login burst p95 1,256 → 413 ms after the lock fix | DEF-011 (#64) follow-up |
| NFR-03 | R01, R09 | Reliability | EXP-02: `scripts/exp02_concurrent_bookings.py` | Concurrency experiment, 20 clients x 30 rounds | Sofia | Pass after fix (0/30 double bookings) | DEF-007 (#49) |
| NFR-05 | | CI | CI test matrix, Python 3.11 / 3.12 / 3.13 | Compatibility | Sofia | Pass | |
| NFR-06 | R13, R14 | CI | Ruff (stage 1), coverage gate 85% (stage 2) | Static analysis, coverage ratchet 60 / 75 / 85 | Sofia | Pass: coverage 90% (PR #69) | DEF-001 (#30) |
| NFR-06 | R13, R14 | Mutation | `mutmut` (CI stage 4), `docs/evidence/mutation-services-analysis.md` | Mutation analysis, survivor classification | Sofia | Partly met: services 64% (target 70%) | DEF-002 (#31), DEF-005 (#41) |
| NFR-07 | R09 | Integration | `tests/integration/test_booking_contract.py::test_booking_created_event_is_logged` | Observability: structured log event checked | Sofia | Pass (PR #72) | |

## Q3 / Q4 security, accessibility and exploratory

| Req | Risks | Test level | Test(s) | Technique | Owner | Last result | Defects |
|-----|-------|-----------|---------|-----------|-------|-------------|---------|
| NFR-01 | R07, R08 | Security | `tests/security/test_security_baseline.py` | Threat-based (starter) | Gadah | Pass | |
| NFR-01 | R03, R07, R08 | Security | `tests/security/test_stride_threats.py`; `tests/security/test_login_rate_limiting.py`; `tests/security/test_equipment_wildcards.py` | STRIDE T01-T12 | Gadah | DEF-011 (PR #94) and DEF-012 (PR #95) remediated: T01 and T03 pass without XFAIL; 11 DEF-011 and 19 DEF-012 regression cases passed locally | DEF-011 (#64), DEF-012 (#76) |
| REQ-01, NFR-01 | R07 | Security regression | `tests/security/test_stride_threats.py::test_t03_wildcards_are_literal`; `tests/security/test_equipment_wildcards.py` | T03: literal wildcard validation | Gadah | PASS locally: 2 original and 19 extended regression cases passed; strict XFAIL removed | DEF-012 (#76), CI and review pending |
| NFR-01 | R07, R13 | Static | Bandit, pip-audit (CI stage 1) | SAST + dependency review | Gadah | Bandit: no findings; pip-audit: no known vulnerabilities at scan time; B608 manually reviewed (PR #66) | |
| NFR-04 | R11 | E2E / a11y | `tests/e2e/test_accessibility.py` | axe-core WCAG scan + keyboard-only booking | Gadah | 14 axe scenarios passed; keyboard-only booking passed; screen reader not tested (PR #62) | |
| NFR-05 | R11, R12 | E2E | `tests/e2e/test_user_journeys.py` | Cross-browser user journeys (Playwright) | Gadah | 12/12 executions passed across Chromium, Firefox and WebKit (PR #63) | |
| REQ-01 to REQ-05, REQ-08 | R12 | Exploratory | `docs/exploratory/gadah-session-0*.md` | Charter-based sessions (3 roles) | Gadah | 42 checks across 3 sessions; two usability defects identified (PR #61) | DEF-009 (#59), DEF-010 (#60) |
| REQ-02 | R12 | Integration | `tests/integration/test_usability_regression.py::test_booking_form_respects_equipment_status` | Regression for usability defect | Gadah | 4/4 passed; closed in PR #68 | DEF-010 (#60) |
| REQ-02, REQ-08 | R12 | Integration | `tests/integration/test_usability_regression.py` | DEF-009: reversed, equal and valid booking times; user-facing feedback | Gadah | 3/3 passed locally; API contract preserved; CI and peer review pending | DEF-009 (#59) |
