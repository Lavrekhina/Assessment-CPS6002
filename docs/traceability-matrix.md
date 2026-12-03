# Traceability Matrix: Requirements → Risks → Tests → Results

Update this whenever you add a test file or close a defect. Test IDs are pytest node IDs, so anyone can run them.

| Req | Risks | Test level | Test(s) | Technique | Owner | Last result | Defects |
|-----|-------|-----------|---------|-----------|-------|-------------|---------|
| REQ-01 | R07 | Integration | `tests/test_smoke.py::test_seeded_equipment_visible` | Smoke | Group | Pass | |
| REQ-02 | R01, R02 | Integration | `tests/test_smoke.py::test_booking_happy_path` | Smoke | Group | Pass | |
| REQ-03 | R05 | Integration | `tests/test_smoke.py::test_fault_happy_path` | Smoke | Group | Pass | |
| REQ-04 | R06 | Integration | `tests/test_smoke.py::test_maintenance_happy_path` | Smoke | Group | Pass | |
| REQ-05 | R04 | Unit | `tests/unit/test_status_transitions.py` | State transition (16 pairs) | A | Pass | |
| REQ-06 | R03 | Integration | `tests/integration/test_permissions_decision_table.py` | Decision table (7 actions × 3 roles) | B | Pass | |
| REQ-07 | | Integration | `tests/test_smoke.py::test_report_summary` | Smoke | Group | Pass | |
| NFR-01 | R07, R08 | Security | `tests/security/test_security_baseline.py` | Threat-based | B | Pass | |
| NFR-02 | R10 | Performance | `tests/performance/locustfile.py` | Load experiment | C | Not run | |
| NFR-04 | R11 | E2E / a11y | `tests/e2e/test_journeys.py` | axe-core WCAG scan | C | Not run | |
| NFR-05 | | CI | CI matrix py3.11–3.13 | Compatibility | A | | |
| NFR-06 | R13, R14 | Mutation | `mutmut` (CI stage 4) | Mutation analysis | A | Not run | |
| REQ-01 | | Integration | `tests/integration/test_bookings.py` | Equipment deletion protection | Melisa | Pass | |
| REQ-02 | R01, R02 | Integration | `tests/integration/test_bookings.py` | BVA, EP, decision tables, business rule testing | Melisa | Pass (32 tests in file) | |
| REQ-03 | R05 | Integration | `tests/integration/test_faults.py` | Critical fault workflow testing | Melisa | Pass | |
| REQ-04, REQ-05 | R04, R05 | Integration | `tests/integration/test_faults.py` | Fault-maintenance-booking workflow and state transitions | Melisa | Pass | |
| REQ-06 | R03 | Integration | `tests/integration/test_bookings.py` | Role-based decision table and cancellation permissions | Melisa | Pass | |
| REQ-08 | | Integration | `tests/integration/test_bookings.py::test_booking_persists_across_app_restart` | Persistence across application instances | Melisa | Pass | |
| REQ-08 | R12 | Integration | `tests/integration/test_api_errors.py` | Negative testing and structured error validation | Melisa | Pass | |
| REQ-02, REQ-08 | R12, R15 | Integration | `tests/integration/test_booking_filter_regression.py` | EP, regression and Postman | Melisa | Pass; follow-up PR #55 pending merge | DEF-006 (#47) |
| REQ-02, REQ-08 | R09, R12, R15 | Integration | `tests/integration/test_booking_equipment_id_regression.py` | EP, regression, database verification and Postman | Melisa | Pass on defect branch; PR #57 pending merge | DEF-008 (#56) |
| REQ-03, REQ-08 | R05, R09, R15 | Integration | `tests/integration/test_fault_equipment_id_regression.py::test_fault_rejects_invalid_equipment_id` | EP, regression, database and equipment status verification | Melisa | 2 failed before fix; 2 passed after fix | DEF-008 (#56) |
| REQ-04, REQ-08 | R09, R15 | Integration | `tests/integration/test_maintenance_equipment_id_regression.py::test_maintenance_rejects_invalid_equipment_id` | EP, regression and database verification | Melisa | 2 failed before fix; 2 passed after fix | DEF-008 (#56) |
| REQ-08 | R15 | Unit | `tests/unit/test_integer_validation.py` | EP, type conversion and structured validation errors | Melisa | 9 passed | DEF-008 (#56) |
