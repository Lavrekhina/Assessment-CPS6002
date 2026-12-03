# Defect log

| ID | Title | Severity | Found by | Technique | Issue | Status | Regression test |
|----|-------|----------|----------|-----------|-------|--------|-----------------|
| DEF-001 | CI Stage 1 fails: Ruff lint violations in AI-generated scaffold | medium | A | CI pipeline | #30 | Closed (PR #25) | CI Stage 1 lint gate |
| DEF-002 | Mutation stage green but tests no mutants (false confidence) | high | A | CI output review | #31 | Closed (PR #27) | CI guard step: fail if no mutant tested |

Use the GitHub **Defect** issue template for every defect. For non-trivial ones, copy `DEF-000-template.md` to record the full investigation.
| DEF-003 | parse_datetime accepts trailing junk ('2026-12-01T10:00garbage') | medium | Sofia | Unit test, BVA on input length (truncation at 16 chars) | #35 | Closed (PR #34) | test_parse_datetime_rejects_trailing_junk |
| DEF-004 | Asset tag accepts non-ASCII digits ('LAB-０００１' looks like LAB-0001) | medium | Sofia | Unit test, EP partition T9 (Unicode \\d) | #37 | Closed | test_asset_tag_rejects_non_ascii_digits |
| DEF-006 | Invalid Unicode equipment filter causes HTTP 500 | medium | Melisa | Integration testing, equivalence partitioning and Postman | #47 | Fix implemented; pending review | test_booking_filter_rejects_invalid_unicode_digit |
| DEF-008 | Fractional equipment ID incorrectly accepted during booking creation | medium | Melisa | Integration testing, equivalence partitioning and Postman | #56 | Fix implemented; pending review | test_booking_rejects_invalid_equipment_id |
| DEF-011 | Missing brute-force login protection | high | Gadah | STRIDE security testing (T01) | #64 | Open - strict XFAIL | test_t01_brute_force_protection |
| DEF-012 | Equipment search returns unrelated records for SQL wildcard characters | low | Gadah | Security regression testing (T03) | #76 | Open - regression failing | test_t03_search_wildcards |
