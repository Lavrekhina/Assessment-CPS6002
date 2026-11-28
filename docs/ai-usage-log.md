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

## 2026-11-28 · M2 test improvements and adaptive risk assessment

- **Who:** Melisa
- **Tool:** ChatGPT (OpenAI)
- **Generated:** Guidance on improving persistence testing, identifying redundant tests, updating the traceability matrix and reassessing risks R01, R03 and R05.
- **How I reviewed it:** I inspected the application factory and pytest fixtures before implementing a persistence test using a separate application instance connected to the same SQLite database. I compared the standalone technician test against the existing decision table before removing the duplicate. All 32 booking tests passed in 0.50 seconds, and Ruff reported no issues. I reviewed the proposed risk scores against defect findings and integration testing evidence.
- **Problems found in the AI output:**
  - Incorrect indentation when applying the persistence test prevented pytest from discovering it. This was corrected and the test was rerun successfully.
  - Creating a second application instance simulates a restart but does not verify a complete process restart.
  - Proposed risk scores rely on qualitative judgement rather than measured failure probabilities.
  - Passing workflow tests do not eliminate residual risks associated with concurrency, partial failures or untested authorisation scenarios.
- **PRs:** Pending.