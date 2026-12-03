# AI Usage Log

The brief requires us to acknowledge AI use and critically review its output. Add an entry every time an AI tool produces code, tests, data or text that we keep.

---

## 2026-11-15 · Initial application scaffold

- Who: Sofia
- Tool: Claude (Anthropic)
- Generated: Flask app, services, templates, test fixtures, starter example tests (one per stream), CI workflow, planning doc templates
- How we reviewed it: Ran 58 starter tests (all pass). Reviewed through systematic testing in #9–#11, which found DEF-003 and DEF-004.
- Problems found in the AI output:
  - Lint violations (DEF-001, #30)
  - Mutation CI config silently tested nothing (DEF-002, #31)
  - parse_datetime accepted trailing junk (DEF-003, #35)
  - Asset tag accepted non-ASCII digits (DEF-004, #37)
  - All found by our CI checks and testing, not by the AI.
- Commits: initial commits

---

## 2026-11-22 · Unit tests for #9–#11

- Who: Sofia
- Tool: Claude (Anthropic)
- Generated: Guidance on EP/BVA partitions for validation.py (#9); draft unit tests test_booking_rules.py (#10) and test_overdue.py (#11)
- How I reviewed it: I compared every boundary in the tests with the actual code, ran all the tests on my laptop and in CI, and checked that each failing case gave the correct rule ID.
- Problems found in the AI output: None in these tests. Separately, my own tests found two bugs (DEF-003, DEF-004) in the AI-generated app code.
- PRs: #34, #36, #38, #39

---

## 2026-11-26 · Property-based tests (#12)
- Who: Sofia
- Generated: Draft property tests in test_properties.py (symmetry, independent oracle, back-to-back bookings, every valid duration and tag, round trip, idempotence)
- How I reviewed it: Ran them with hypothesis on my machine (11 tests x 100 generated cases, 0 failures; statistics saved in docs/evidence/property-tests-2026-11-26.txt). Checked that each property matches a business rule in docs/requirements.md.
- Problems found in the AI output: The AI could not run hypothesis itself (no internet in its workspace) and only sanity-checked the rules with random sampling, so my local run was the real verification. Domain limits (years 2000-2100, whole minutes) are an assumption, documented in the file.
- PRs: (this PR)
