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

## 2026-12-02 · Adaptive risk register V2/V3

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on evidence-based risk reassessment, revision log wording and Markdown formatting for `docs/risk-register.md`.
- How I reviewed it: I reviewed exploratory testing findings, accessibility results, STRIDE security tests, Bandit and pip-audit findings, and existing risk assessments in develop and PR #51.
- Problems found in the AI output: AI initially introduced an unintended change to R14 and revision log formatting issues. These were identified through Git diff inspection and corrected.
- Validation: Confirmed that only R07, R08, R11 and R12 were modified within the risk table. Original V1 scores, risk ownership and revision history were preserved. Whitespace validation passed.
- Limitations: Risk scores represent qualitative judgements rather than measured probabilities. V2 assessments were reconstructed retrospectively. Proposed scores require team review.
- Related defects: Q3-USE-001, Q3-USE-002 (#60) and Q4-SEC-001 (#64).
- PRs: #67. Supporting evidence in #61, #62, #65 and #66.
