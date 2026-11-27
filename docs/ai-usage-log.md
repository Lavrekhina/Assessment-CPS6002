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

## 2026-11-27 · Performance experiment EXP-01 (#23)

- Who: Sofia
- Generated: scripts exp01_performance.py and seed_bulk_equipment.py, a per-endpoint diagnostic command, and a draft write-up
- How I reviewed it: Ran every experiment myself (3 runs x 3 user levels x 2 data volumes). Questioned the erratic results instead of accepting them, ran a per-endpoint diagnostic, and re-ran with the corrected method.
- Problems found in the AI output: The first script judged NFR-02 on Locust's aggregate p95, which mixed slow logins with browsing and gave opposite verdicts on the same setup (FAIL, then PASS). The file transfer twice delivered a stale version of a file; I caught it because the output format did not match.
- PRs: #54
