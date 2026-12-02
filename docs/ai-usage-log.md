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

## 2026-12-02 · SAST and dependency review for #19

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on interpreting Bandit and pip-audit results, investigating the B608 suppression and drafting the security review documentation.
- How I reviewed it: I inspected GitHub Actions CI #85, verified the original Bandit JSON artifact, examined the update_equipment() function at commit 7931531, checked pip-audit results and captured four supporting screenshots.
- Problems found in the AI output: The initial evidence plan assumed both reports might be available in the artifact. Inspection confirmed that only the Bandit JSON report was included. The documentation was adjusted accordingly.
- Limitations: Successful static analysis and dependency checks do not establish complete application security. Defect #64 remains outstanding. The optional OWASP ZAP baseline scan was not performed.
- PRs: Pending submission.
