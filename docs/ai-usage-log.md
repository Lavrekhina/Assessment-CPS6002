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

## 2026-12-02 · STRIDE security testing for #18

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance and draft automated security tests for STRIDE threats T01–T12, defect investigation, threat model results and security findings documentation.
- How I reviewed it: Inspected the application source code, reviewed individual test assertions, executed tests against the local Flask application and collected 19 evidence screenshots. Ran the combined security suite, which returned 35 passed and 1 failed. Verified the new test file using Ruff.
- Problems found in the AI output:
  - A missing trailing newline caused Ruff violation W292, which was corrected and revalidated.
  - Security conclusions required manual verification against actual test assertions to avoid overstating the effectiveness of existing controls.
  - Test coverage is limited to the selected scenarios and local test environment.
- Defects identified through testing: Q4-SEC-001 (#64), missing detected brute-force protection on the API login endpoint. The failing test and supporting evidence were retained.
- Related files: tests/security/test_stride_threats.py, docs/threat-model.md, docs/evidence/security/gadah-security-findings.md.
- PR: Pending.

---

## 2026-12-03 · STRIDE security testing review and regression improvements

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance and draft changes for strict XFAIL handling of T01, stronger T03 wildcard assertions, defect investigation, threat model updates and security documentation.
- How I reviewed it: Inspected application source code, verified the five seeded equipment records, reviewed Git diffs and executed targeted and combined security tests. The updated security suite returned 33 passed, 2 failed and 1 xfailed.
- Problems found in the AI output:
  - The original wildcard tests checked response validity but did not adequately verify search-result correctness.
  - An initial automated code replacement failed to match the existing source. No changes were made by that attempt, and a targeted replacement was subsequently verified.
  - Wildcard behaviour must not be misrepresented as confirmed SQL injection because parameter binding remains in use.
- Defects: DEF-011 (#64) remains open with a strict XFAIL marker. DEF-012 (#76) remains open with two failing regression cases.
- Limitations: Application remediation has not been completed. The treatment of DEF-012 remains subject to team agreement.
- Related files: tests/security/test_stride_threats.py, docs/threat-model.md, docs/defects/README.md and docs/evidence/security/.
- PR: #65.
