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

## 2026-12-02 · SAST and dependency review for #19

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on interpreting Bandit and pip-audit
  results, investigating the B608 suppression and drafting
  the SAST and dependency review documentation.
- How I reviewed it: I independently inspected GitHub
  Actions CI #85, downloaded the original Bandit JSON
  artifact, verified the scan metrics and examined the
  update_equipment() function at commit 7931531.
  I also checked the pip-audit output and captured four
  screenshots as supporting evidence.
- Problems found in the AI output: The initial evidence
  plan assumed both security reports might be included
  in the downloadable artifact. Inspection confirmed
  that only the Bandit JSON report was included.
  The documentation was adjusted accordingly.
- Limitations: Successful static analysis and dependency
  checks do not establish complete application security.
  Defect #64 remains outstanding. The optional OWASP ZAP
  baseline scan was not performed.
- PRs: Pending submission.

## 2026-12-02 – Adaptive risk register V2/V3

- **Contributor:** Gadah Bengalha
- **AI tool:** ChatGPT
- **Purpose:** Assistance with evidence-based risk reassessment, revision log wording and Markdown formatting.
- **Files affected:** `docs/risk-register.md`.
- **Verification:** Reviewed exploratory testing findings, accessibility results, STRIDE security tests, Bandit and pip-audit findings, and existing risk assessments in develop and PR #51.
- **Corrections:** AI initially introduced an unintended change to R14 and revision log formatting issues. These were identified through Git diff inspection and corrected.
- **Validation:** Confirmed that only R07, R08, R11 and R12 were modified within the risk table. Whitespace validation passed.
- **Limitations:** Risk scores represent qualitative judgements rather than measured probabilities. V2 assessments were reconstructed retrospectively. Proposed scores require team review.
- **Related PRs:** #61, #62, #65 and #66.
- **Related defects:** Q3-USE-001, Q3-USE-002 (#60) and Q4-SEC-001 (#64).