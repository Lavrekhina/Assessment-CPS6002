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
| REQ-08 | R09 | | | | | | |
| NFR-01 | R07, R08 | Security | `tests/security/test_security_baseline.py` | Threat-based | B | Pass | |
| NFR-02 | R10 | Performance | `tests/performance/locustfile.py` | Load experiment | C | Not run | |
| NFR-04 | R11 | E2E / a11y | `tests/e2e/test_journeys.py` | axe-core WCAG scan | C | Not run | |
| NFR-05 | | CI | CI matrix py3.11–3.13 | Compatibility | A | | |
| NFR-06 | R13, R14 | Mutation | `mutmut` (CI stage 4) | Mutation analysis | A | Not run | |
