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