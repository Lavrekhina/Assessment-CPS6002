# Defect log

| ID | Title | Severity | Found by | Technique | Issue | Status | Regression test |
|----|-------|----------|----------|-----------|-------|--------|-----------------|
| DEF-001 | CI Stage 1 fails: Ruff lint violations in AI-generated scaffold | medium | Sofia | CI pipeline | #30 | Closed (PR #25) | CI Stage 1 lint gate |
| DEF-002 | Mutation stage green but tests no mutants (false confidence) | high | Sofia | CI output review | #31 | Closed (PR #27) | CI guard step: fail if no mutant tested |
| DEF-003 | parse_datetime accepts trailing junk ('2026-12-01T10:00garbage') | medium | Sofia | Unit test, BVA on input length (truncation at 16 chars) | #35 | Closed (PR #34) | test_parse_datetime_rejects_trailing_junk |
| DEF-004 | Asset tag accepts non-ASCII digits ('LAB-０００１' looks like LAB-0001) | medium | Sofia | Unit test, EP partition T9 (Unicode \\d) | #37 | Closed | test_asset_tag_rejects_non_ascii_digits |
| DEF-005 | Nightly mutation stage times out after 60 min, uploads no results | medium | Sofia | CI log review (mutmut debug output) | #41 | Closed | CI: fast test hashing, 85 min mutmut timeout + no-mutant guard |
| DEF-006 | Invalid Unicode equipment filter causes HTTP 500 | medium | Melisa | Integration testing, equivalence partitioning and Postman | #47 | Closed | test_booking_filter_rejects_invalid_unicode_digit |
| DEF-007 | Concurrent requests double-book the same slot (race condition) | high | Sofia | Reliability experiment EXP-02 (12 clients x 10 rounds) | #49 | Closed (PR #50) | tests/reliability/test_concurrent_booking.py |
| DEF-008 | Fractional equipment ID incorrectly accepted during booking creation | medium | Melisa | Integration testing, equivalence partitioning and Postman | #56 | Closed (PRs #57, #75) | test_booking_rejects_invalid_equipment_id, test_fault_rejects_invalid_equipment_id, test_maintenance_rejects_invalid_equipment_id, test_integer_validation.py |
| DEF-009 | Technical wording in booking validation error (Q3-USE-001) | low | Gadah | Exploratory / usability testing | #59 | Closed (PR #96) | `test_def009_booking_validation_message`, `test_def009_valid_booking_remains_functional` |
| DEF-010 | Booking form remains enabled for out-of-service equipment (Q3-USE-002) | low | Gadah | Exploratory / usability testing | #60 | Closed (PR #68) | Added in PR #68 |
| DEF-011 | Missing brute-force protection on API login (Q4-SEC-001, T01) | high | Gadah | STRIDE threat modelling, security test T01 | #64 | Closed (PR #94); in-memory limiter, single server only | Previously strict XFAIL in PR #65; T01 now passes normally; 11 DEF-011 regression cases passed |
| DEF-012 | Equipment search returns unrelated records for SQL LIKE wildcard characters | low | Gadah | Security regression testing (T03) | #76 | Closed (PR #95) | `test_t03_wildcards_are_literal`; `test_equipment_wildcards.py` (19 extended cases passed) |

Use the GitHub **Defect** issue template for every defect. For non-trivial ones, copy `DEF-000-template.md` to record the full investigation.
