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