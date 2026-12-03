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
- Generated: Guidance on EP/BVA partitions for validation.py (#9); draft unit tests test_booking_rules.py (#10) and test_overdue.py (#11)
- How I reviewed it: I compared every boundary in the tests with the actual code, ran all the tests on my laptop and in CI, and checked that each failing case gave the correct rule ID.
- Problems found in the AI output: None in these tests. Separately, my own tests found two bugs (DEF-003, DEF-004) in the AI-generated app code.
- PRs: #34, #36, #38, #39


## 2026-11-28 · DEF-008 booking equipment ID validation

- **Who:** Melisa
- **Tool:** ChatGPT (OpenAI)
- **Generated:** Guidance on defect investigation, regression test implementation, input validation correction, database verification and manual API testing using Postman.
- **How I reviewed it:** I reproduced the defect through pytest and Postman, confirming that a fractional equipment ID of 1.9 was incorrectly converted to 1. I committed the failing regression test before implementing the correction. I subsequently verified that both fractional and Boolean inputs returned HTTP 422 without increasing the number of booking records. Both regression tests passed, and the full selected pytest suite returned 189 passed and 6 deselected. Manual Postman testing independently confirmed the corrected API response.
- **Problems found in the AI output:**
  - The initial regression test checked the HTTP response but did not verify database state. This was strengthened by comparing booking counts before and after each invalid request.
  - Indentation difficulties occurred when applying the suggested correction manually. A targeted file replacement was used instead, and the Git diff was inspected.
  - The correction retains support for numeric strings and whole-valued floats for compatibility. This decision requires peer review because the requirements do not explicitly define these input types.
- **Related issue:** #56
- **PRs:** Pending.
---

## 2026-11-28 · DEF-006 booking filter validation follow-up

- Who: Melisa
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on root cause analysis, regression test implementation, booking filter validation correction and manual API testing using Postman.

- How I reviewed it: I reproduced the remaining validation defect by submitting a non-numeric equipment ID (`abc`), which returned HTTP 200 instead of HTTP 422. I committed the failing regression test before implementing the correction. Following the fix, both DEF-006 regression tests passed, alongside the full pytest suite and Ruff checks. I also performed four manual Postman checks covering non-numeric, empty, valid and omitted equipment ID parameters. All returned the expected HTTP status codes.

- Problems found in the AI output:

  - The original AI-assisted correction in PR #52 was too narrow because it retained the `isdigit()` condition, allowing non-numeric input to bypass validation. This limitation was identified through peer review.

  - The correction was revised to use the existing `_int_arg()` helper whenever the equipment ID parameter is supplied.

  - Manual testing confirmed the expected HTTP responses, but the successful requests returned empty booking lists, limiting verification of filtering accuracy with populated data.

- Related issue: #47

- PRs: #52; follow-up PR pending.
## 2026-11-27 · Performance experiment EXP-01 (#23)

- Who: Sofia
- Generated: scripts exp01_performance.py and seed_bulk_equipment.py, a per-endpoint diagnostic command, and a draft write-up
- How I reviewed it: Ran every experiment myself (3 runs x 3 user levels x 2 data volumes). Questioned the erratic results instead of accepting them, ran a per-endpoint diagnostic, and re-ran with the corrected method.
- Problems found in the AI output: The first script judged NFR-02 on Locust's aggregate p95, which mixed slow logins with browsing and gave opposite verdicts on the same setup (FAIL, then PASS). The file transfer twice delivered a stale version of a file; I caught it because the output format did not match.
- PRs: #54

---

## 2026-11-26 · Reliability experiment EXP-02 and DEF-007 fix (#24, #49)

- Who: Sofia
- Generated: Experiment script exp02_concurrent_bookings.py, regression test test_concurrent_booking.py, the BEGIN IMMEDIATE fix for create_booking, and a draft write-up
- How I reviewed it: Ran the experiment myself on my Mac before the fix (10/10 rounds double-booked, up to 20 bookings per slot) and after (0/30). Traced the duplicates in the server's JSON log by request ID. Ran the full suite and lint.
- Problems found in the AI output: The script failed lint (S310, urllib URL scheme), fixed by checking for http/https explicitly. The AI's own run showed only 3/10 failures on Linux, so a single environment would have understated the defect.
- PRs: #50
## 2026-11-26 · Mutation analysis and fixes for #13 and DEF-005

- Who: Sofia
- Generated: Diagnosis help for the nightly CI timeout (DEF-005) and the fast-hashing fix; draft test file test_validation_messages.py based on my mutation survivor analysis (#13)
- How I reviewed it: Measured the test suite before and after the DEF-005 fix (29.6 s to 1.4 s). Inspected each surviving mutant with mutmut show and classified it myself. Re-ran mutmut after adding the tests to confirm the survivors were killed (91 to 3).
- Problems found in the AI output: My first count of remaining survivors showed 0 because the command searched for the wrong text; I corrected it and found 5. The first DEF-005 patch failed the lint check (line too long) and needed a follow-up fix.
- PRs: #42, #43
---

## 2026-11-26 · Property-based tests (#12)
- Who: Sofia
- Generated: Draft property tests in test_properties.py (symmetry, independent oracle, back-to-back bookings, every valid duration and tag, round trip, idempotence)
- How I reviewed it: Ran them with hypothesis on my machine (11 tests x 100 generated cases, 0 failures; statistics saved in docs/evidence/property-tests-2026-11-26.txt). Checked that each property matches a business rule in docs/requirements.md.
- Problems found in the AI output: The AI could not run hypothesis itself (no internet in its workspace) and only sanity-checked the rules with random sampling, so my local run was the real verification. Domain limits (years 2000-2100, whole minutes) are an assumption, documented in the file.
- PRs: (this PR)
