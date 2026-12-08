# AI Usage Log

The brief requires us to acknowledge AI use and critically review its output. Add an entry every time an AI tool produces code, tests, data or text that we keep.

## 2026-12-08 · EXP-03 login burst and the rate-limiter lock fix (R10)

- Who: Sofia
- Tool: Claude
- Generated: Review finding on PR #94 (lock held during password hashing), scripts/exp03_login_burst.py, the change to authenticate() in app/auth.py and the EXP-03 write-up
- How I reviewed it: Measured before and after myself on a live server with real scrypt (p95 1,256 to 413 ms); ran the full suite (400 passed, including the 11 DEF-011 regression cases) before committing.
- Problems found in the AI output: The fix weakens the limit slightly under concurrent attack (in-flight guesses are still checked); this trade-off is documented rather than hidden.
- PRs: (this PR)
---

## 2026-12-08 · Mutation analysis: maintenance.py and fault injection (R09, R14)

- Who: Sofia
- Tool: Claude
- Generated: Classification of the 152 maintenance.py survivors, the test file test_maintenance_contract.py including the fault-injection tests, and updates to the mutation analysis, risk register (R09, R14), release decision and traceability matrix
- How I reviewed it: Ran the tests (30 passed) and re-ran mutmut myself: maintenance.py 152 to 31 survivors, then a full run for the services total (75.4%). Checked that the 31 left matched the equivalent list.
- Problems found in the AI output: The first classification listed 29 equivalent mutants; two more (commit=None, which behaves like False) turned out to be equivalent when checked against the run.
- PRs: (this PR)
---

## 2026-12-05 · CI stage 3b: Newman runs the Postman collection

- Who: Sofia
- Generated: The new CI job in .github/workflows/ci.yml that seeds a temporary database, starts the app and runs Melisa's Postman collection with Newman
- How I reviewed it: Checked that no password is stored anywhere: it is generated per run, masked in the logs and passed in as {{password}}; the environment file keeps an empty value. Validated the YAML and confirmed the job passes in the PR's CI run before merging.
- Problems found in the AI output: The job had to be built on top of the Node 24 branch (#82) to avoid a conflict in ci.yml.
- PRs: (this PR)

---

## 2026-12-08 · Final release decision and R08/R12 re-scores

- Who: Sofia
- Tool: Claude
- Generated: Edits to finalise docs/release-decision.md (status FINAL, decision record, sign-off) and suggested R08 (20 → 12) and R12 (8 → 4) re-scores with revision-log reasons in docs/risk-register.md
- How I reviewed it: The decision and the scores are mine as release owner. Checked the evidence for each score: DEF-011 merged in #94/#99 with T01 and 11 regression cases passing in CI; DEF-009 merged in #96 and DEF-010 in #68. Test count (400 passed) reproduced locally and from a fresh clone at 8c1851b.
- Problems found in the AI output: None in the numbers. The high-risk criterion is recorded as "Partly" met, not "Yes", because R13 stays at 20.
- PRs: (this PR)

---

## 2026-12-05 · Release decision draft

- Who: Sofia
- Tool: Claude
- Generated: Draft v1-v3 of docs/release-decision.md: exit-criteria table, residual-risk table and conditions, from the risk register, defect log, CI results and experiment reports on develop
- How I reviewed it: Checked every number against its source file (coverage in the PR #69 run, mutation in mutation-services-analysis.md, axe in the accessibility audit, p95 in EXP-01). The decision itself is a proposal for the team meeting on 8 Dec, not final.
- Problems found in the AI output: None in the numbers so far. Limitation: Melisa's R01, R03 and R05 have no v3 scores yet, so the "high risks mitigated" row is incomplete until she adds them.
- PRs: (this PR)
---

## 2026-12-03 · Traceability matrix update

- Who: Sofia
- Generated: Restructured docs/traceability-matrix.md into sections and drafted the rows for my own tests and experiments, plus draft rows for Gadah's open PRs marked TBC
- How I reviewed it: Checked every test path I own exists and passes, and that each result matches the evidence files. Melisa's rows were kept as she wrote them; only the two "pending merge" notes were updated because #55 and #57 are now merged.
- Problems found in the AI output: None found so far; Gadah must confirm her rows.

## 2026-12-03 · DEF-007 investigation write-up

- Who: Sofia
- Tool: Claude
- Generated: Draft of docs/defects/DEF-007.md from my EXP-02 results, the JSON server log and the fix commit, including the explanation of why the duplicates produced no errors and the table of alternative fixes
- How I reviewed it: Checked the numbers against the raw files (176 booking_created events in the log = 4 + 12 + 8 x 20 from the results table). Read every section and kept the warm-up explanation for rounds 3-10 marked as an unproven hypothesis.
- Problems found in the AI output: The first draft said EXP-01 showed "no measurable slowdown" from the fix, but EXP-01 has no before/after comparison, so I changed it to report only what was measured.
- PRs: #73

## 2026-12-03 · Services mutation analysis: status.py and bookings.py (R04, R14)

- Who: Sofia
- Tool: Claude
- Generated: Per-module breakdown of the local mutmut results, a diff of each surviving status.py mutant, the draft test files test_status_messages.py and test_booking_contract.py, a proposed classification of the 142 bookings.py survivors (38 equivalent) and the first draft of mutation-services-analysis.md
- How I reviewed it: Ran the new tests (9 and 25 passed), then re-ran mutmut myself: status.py 29 to 0 survivors, bookings.py 142 to 38. Checked that the 38 left were exactly the mutants classified as equivalent, and read each of them myself before accepting the equivalent label. Checked the CI log to confirm which commit the nightly run used before accepting any explanation for the CI/local difference.
- Problems found in the AI output: The AI first suggested that CI or mutmut was faulty. The real cause was simpler: the nightly ran on a 27 Nov commit that did not contain my validation tests yet. It also missed at first that my local mutants/ folder was a stale copy from 26 Nov, which made mutmut stop with "failed to collect stats".
- PRs: (this PR)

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

---

## 2026-12-02 · SAST and dependency review for #19

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on interpreting Bandit and pip-audit results, investigating the B608 suppression and drafting the security review documentation.
- How I reviewed it: I inspected GitHub Actions CI #85, verified the original Bandit JSON artifact, examined the update_equipment() function at commit 7931531, checked pip-audit results and captured four supporting screenshots.
- Problems found in the AI output: The initial evidence plan assumed both reports might be available in the artifact. Inspection confirmed that only the Bandit JSON report was included. The documentation was adjusted accordingly.
- Limitations: Successful static analysis and dependency checks do not establish complete application security. Defect #64 remains outstanding. The optional OWASP ZAP baseline scan was not performed.
- PRs: Pending submission.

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
- **PRs:** #58.

## 2026-11-28 · Retrospective record of booking and workflow integration testing

- Who: Melisa
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on booking integration tests, boundary value analysis, equivalence partitioning, decision table testing, cancellation permissions and the critical fault-to-maintenance workflow.
- How I reviewed it: I compared the proposed tests against the documented requirements and business rules, executed the tests locally and incorporated peer review feedback. I strengthened assertions to verify business rule identifiers, HTTP response codes and equipment status changes.
- Problems found in the AI output:
  - The initial persistence assertion expected timestamps containing seconds, whereas the API returned timestamps without seconds. I corrected the assertion after inspecting the response.
  - The original persistence test verified persistence across clients rather than separate application instances.
  - A standalone technician permission test duplicated an existing decision table scenario.
  - Sequential booking tests did not establish reliability under concurrent requests.
- PRs: #33, #46, #58

## 2026-11-28 · API error response testing

- Who: Melisa
- Tool: ChatGPT (OpenAI)
- Generated: Guidance on parametrised integration tests for HTTP 401, 403, 404, 409 and 422 responses.
- How I reviewed it: I executed all five scenarios locally and verified the expected HTTP status, JSON response structure, error code, non-empty error message and absence of exposed traceback information.
- Problems found in the AI output:
  - The selected scenarios provide representative error response coverage rather than exhaustive coverage of every endpoint.
  - Unexpected internal server errors and all possible malformed requests were not covered by these five tests.
- PRs: #53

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

---

## 2026-12-03 · R07 adaptive risk evidence correction

- Who: Gadah
- Generated: Suggested wording for the R07 evidence correction and follow-up revision entry following the discovery of DEF-012.
- How I reviewed it: Compared the latest develop risk register against the original V3 assessment and reviewed the Git diff to confirm that only R07 evidence and its revision history were changed.
- Problems found in the AI output: The existing likelihood score of 1 remains a qualitative judgement. The score is retained provisionally pending team review because incorrect wildcard handling does not establish SQL injection.
- PRs: #65, #67; follow-up PR pending.

## 2026-12-03 · DEF-012 detailed defect investigation (#76)

- Who: Gadah
- Generated: Draft defect investigation following the team's DEF-000 template, including root cause analysis, proposed remediation and regression testing recommendations.
- How I reviewed it: Retrieved the failing test results, source-code evidence and seeded equipment data. Compared the investigation against the strengthened T03 test assertions and existing security findings.
- Problems found in the AI output: Literal substring searching must be treated as an assumption until confirmed by the team. The investigation distinguishes incorrect wildcard handling from SQL injection because parameter binding remains in use. No successful remediation is claimed.
- PRs: #65; defect investigation PR pending.

## 2026-12-03 · DEF-011 detailed defect investigation (#64)

- Who: Gadah
- Generated: Draft defect investigation using the team's existing DEF-000 template, including diagnostic reasoning, proposed remediation, regression protection and residual risk evaluation.
- How I reviewed it: Retrieved the original security findings, strict XFAIL execution evidence and relevant commit history from the security testing branch. Compared the investigation against the documented test results and existing threat assessment.
- Problems found in the AI output: The initial whitespace validation did not include the untracked investigation file. The document also required clarification that strict XFAIL does not demonstrate successful remediation and may conceal unrelated failures within the marked test. The original discovery date requires confirmation against issue #64.
- PRs: #65, #67; defect investigation PR pending.

## 2026-12-03 · Retrospective record of exploratory and usability testing

- Who: Gadah
- Generated: Assistance with exploratory charters, test scenarios, evidence organisation, defect descriptions and usability regression tests.
- How I reviewed it: Manually executed 42 checks across three exploratory sessions, captured screenshots and compared observed behaviour against requirements.
- Problems found in the AI output: Functional success alone did not establish usability. The booking interface allowed an unnecessary booking attempt for unavailable equipment.
- Validation: Four equipment-status regression scenarios passed following the booking form visibility change. Clear explanatory feedback requires further verification.
- Evidence: docs/exploratory/, PR #61, issues #59 and #60.

---

## 2026-12-03 · Retrospective record of accessibility testing

- Who: Gadah
- Generated: Assistance with axe-core test expansion, keyboard walkthrough planning and accessibility documentation.
- How I reviewed it: Executed 14 automated accessibility scenarios and manually completed a keyboard-only booking journey.
- Problems found in the AI output: Automated accessibility results cannot establish complete WCAG 2.2 AA conformance.
- Validation: All 14 automated scenarios passed. Screen-reader testing and wider manual accessibility testing remain outstanding.
- Evidence: PR #62, issue #22, docs/evidence/accessibility/.

---

## 2026-12-03 · Retrospective record of cross-browser testing

- Who: Gadah
- Generated: Assistance with Playwright test implementation, browser execution commands and evidence documentation.
- How I reviewed it: Executed four user journeys across Chromium, Firefox and WebKit and reviewed the generated test results.
- Problems found in the AI output: Ruff identified a missing final newline, which was corrected. Passing selected journeys does not establish complete browser compatibility.
- Validation: All 12 cross-browser executions passed.
- Evidence: PR #63, issue #21, docs/evidence/playwright/.

---

## 2026-12-03 · Q3/Q4 traceability matrix

- Who: Gadah
- Generated: Python scripts and suggested traceability entries linking requirements, risks, tests, results and defects.
- How I reviewed it: Checked requirement IDs, actual test function names, evidence paths and existing team documentation.
- Problems found in the AI output: The initial approach used the older matrix structure. A newer team branch contained a dedicated Q3/Q4 section, requiring coordination before integration.
- Validation: 23 entries prepared and preserved in local commit 6b2581e. Final integration and reference validation remain pending.

---

## 2026-12-03 · Individual reflection preparation

- Who: Gadah
- Generated: Suggested reflection structure and draft wording covering exploratory testing, accessibility, security and teamwork.
- How I reviewed it: Compared factual claims against recorded testing outcomes and project evidence.
- Limitations: Personal reflections require my own review and must accurately represent my experience.
- Status: Draft prepared; submission pending integration of the shared reflection document.

---

## 2026-12-03 · Individual Part B report preparation

- Who: Gadah
- Generated: AI-assisted report structure, draft wording and Word document formatting covering the five individual marking criteria.
- How I reviewed it: Initial draft based on recorded test results, defect investigations, risk assessments and the team guide.
- Limitations: Final personal review, evidence verification and confirmation of outstanding PR statuses are required before submission.
- Status: Draft prepared; final submission pending.

## 2026-12-03 · Coverage gap tests for #14 (fault lifecycle, HTML form flows)

- Who: Sofia
- Tool: Claude (Anthropic)
- Generated: Draft tests test_fault_lifecycle.py (BR-F3 state-transition table, BR-F4 boundary) and test_web_flows.py (every HTML form handler, including error paths)
- How I reviewed it: Used the per-file coverage report to choose WHERE to test (faults.py 64%: BR-F3/F4 had no tests at all; web.py 54%: error paths untested anywhere). Checked each test asserts an outcome (database state and the message shown), not just that a page loads. Ran lint and the full suite: 256 passed, coverage 79% to 90%.
- Problems found in the AI output: The first draft left a stray placeholder line and a misleading test name; both removed before commit. Coverage alone does not prove these tests are strong; a mutation run on web.py and faults.py would confirm it.
- PRs: (this PR)

---

## 2026-12-04 · Q3/Q4 traceability integration

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Scripts and guidance for integrating Q3/Q4 testing results into the shared traceability matrix.
- How I reviewed it: Inspected the Git diff, checked recorded test results and defect references, and executed structural validation checks.
- Problems found: The earlier draft used an outdated matrix structure and security results. These were updated to preserve the team's latest structure and reflect the strict XFAIL cases.
- Validation: Eight data rows, eight columns per row, no identical rows, no outstanding Gadah TBC placeholders, and other team sections unchanged.
- Limitations: DEF-011 and DEF-012 remain open. Security results are locally verified on PR #65 and remain subject to integration and review.
- Related files: docs/traceability-matrix.md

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

---

## 2026-12-04 · STRIDE peer review follow-up

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Guidance and scripts for separating wildcard
  regression tests, resolving documentation merge conflicts
  and recording updated security evidence.
- How I reviewed it: Inspected the Git diff, ran targeted
  and full security tests, compared AI log entries and
  verified the post-merge regression results.
- Problems found: The previous combined wildcard test
  caused unexpected CI failures. Following peer review,
  the literal-result assertion was moved into a separate
  strict XFAIL regression test.
- Results: 35 security tests passed with 3 expected failures.
  Post-merge regression returned 321 passed, 3 xfailed
  and 24 deselected. Ruff passed.
- Limitations: Strict XFAIL does not remediate either
  defect and may mask unrelated failures within a marked
  test. DEF-012 requires a separate application fix.
- Related PR: #65.

---

### 3 December 2026 — DEF-008: Shared integer validation follow-up

**AI tool used:** ChatGPT

**Purpose:** Assisted with investigating inconsistent equipment ID validation across the booking, fault and maintenance services, designing regression tests and implementing a reusable validation function.

**How I used the output:** I reproduced the defect using fractional and Boolean equipment IDs in the fault and maintenance endpoints. All four regression cases initially failed because the application accepted invalid IDs and returned HTTP 201 rather than HTTP 422. I committed the failing tests before implementing the correction (commit `4888556`).

I introduced a shared `validate_int()` function and updated all three services to use consistent integer validation. I also implemented nine parametrised unit test cases covering representative valid and invalid input partitions.

**How I reviewed and verified it:** I inspected the Git diffs, executed regression and unit tests, and checked database integrity through assertions verifying that rejected requests did not create unwanted records. The fault regression tests also verified that equipment status remained unchanged.

The selected full-suite run produced 240 passing tests, zero failures and six deselected tests. Ruff checks passed after correcting formatting issues.

**Problems and limitations:** The initial manual refactoring attempt accidentally duplicated an exception-handling block. Although the booking regression tests passed, inspection of the Git diff revealed that the intended refactoring had not been implemented correctly. I restored the affected file and applied a targeted replacement before retesting.

The correction preserves compatibility with integer strings and whole-number floats. Technician ID validation remains outside the scope of this correction, and the representative test partitions do not establish correctness for every possible integer input. The six deselected tests were not verified by the reported test run.

**Related defect:** DEF-008 (#56).

---

### 5 December 2026 — Merge resolution, adaptive risk and API regression testing

**AI tool used:** ChatGPT (OpenAI)

**Purpose:** Assisted with resolving documentation merge conflicts, revising the R01 risk assessment and generating an automated Postman API regression collection.

**How I used and reviewed the output:**

- PR #75: Resolved conflicts in the traceability matrix and AI usage log, preserving existing team contributions and relocating my three regression entries into the functional requirements section. The selected regression suite returned 334 passed, 3 expected failures and 24 deselected tests.
- PR #84: Revised R01 from 20 to 10 following the DEF-007 correction and EXP-02 results of zero double bookings across 30 trials. Impact remained unchanged because the consequences of a double booking remain significant.
- Postman: Generated 15 API requests covering authentication, DEF-006, DEF-008, valid and omitted filters, and missing required fields. Reviewed request payloads against existing integration tests and used dynamic dates to prevent time-dependent failures.
- Executed the collection against an isolated seeded SQLite database after PR #75 was merged. All 72 assertions passed, with zero failures, skipped assertions or execution errors.
- Verified both JSON files were syntactically valid, the collection contained 15 requests and the exported environment password was empty.

**Problems found in the AI output and workflow:**

The initial script execution failed because the terminal paste combined the closing delimiter with another command. I subsequently imported generated JSON files directly into Postman and verified them through execution.

The collection required correct request ordering, session handling and environment configuration. A separate database and server port were used to protect existing application data.

**Limitations:**

The revised R01 likelihood score is a qualitative judgement rather than a statistically established probability. The Postman collection verifies representative API responses but does not independently establish database integrity or exhaustive input coverage. The valid filter assertions verify response status and structure rather than complete filtering correctness.

The 72 assertions represent 15 API requests, not 72 independent test cases. Newman CI integration remains pending.

**Related defects:** DEF-006 (#47), DEF-008 (#56).

**Related PRs:** #52, #55, #57, #75 and #84.

### 5 December 2026 — Individual reflection

**AI tool used:** ChatGPT (OpenAI)

**Purpose:** Assisted with structuring and drafting my individual reflection using evidence from my testing, defect investigations, peer reviews and risk assessments.

**How I used and reviewed the output:** I reviewed the draft against my technical contributions and shared it with the team for feedback. Following Sofia's feedback, I added evidence references, included a separate DEF-008 section and updated the Postman reflection to acknowledge Newman CI integration in Stage 3b (#87).

**Limitations:** AI-assisted reflection must accurately represent my own experiences and understanding. The Newman integration update was based on Sofia's confirmation rather than independent verification of PR #87.

**Related PRs:** #33, #46, #52, #55, #57, #58, #75, #84, #85 and #87.

### 6 December 2026 — DEF-009 usability remediation

**AI tool used:** ChatGPT (OpenAI)

**Purpose:** Assisted with regression test design, diagnosis,
browser validation message remediation and defect documentation
for DEF-009 (#59).

**How I used and reviewed the output:**

- Inspected the booking service, browser route and existing API
  contract tests before implementing the fix.
- Created regression cases for reversed, equal and valid booking times.
- Confirmed two expected failures and one passing case before remediation.
- Committed failing regression tests separately in c881a72.
- Restricted the implementation change to the browser booking route,
  preserving the shared service and API error contract.
- Verified three targeted regression cases and 46 integration tests.
- Executed the default regression suite: 337 passed, 24 deselected
  and 3 expected failures.
- Ruff and Git whitespace checks passed.

**Problems found in the AI output:**

The initial generated script inserted a literal newline escape,
causing a Python syntax error. This was corrected and compilation
was verified.

The initial regression tests also omitted CSRF tokens, causing
three HTTP 400 responses. The existing CSRF implementation was
inspected and legitimate session tokens were included in the tests.
Security protection was not disabled.

**Limitations:**

The remediation depends on matching the original service error
message. Structured error identifiers could improve maintainability.

The three expected failures concern DEF-011 and DEF-012, which
are being remediated on separate branches.

Local regression success does not establish complete usability
coverage. R12 remains at 8 pending integrated verification and
team reassessment. CI verification and peer review remain pending.

**Related defect:** DEF-009 (#59).
### 6 December 2026 — DEF-012 remediation

**AI tool used:** ChatGPT (OpenAI)

**Purpose:** Assisted with root cause analysis, regression
test design, SQLite wildcard escaping, documentation
updates and interpretation of test results for DEF-012.

**How I used and reviewed the output:**

- Reproduced the original wildcard failures before
  implementing the correction.
- Committed the failing tests separately in `0fb416b`.
- Reviewed the implementation diff to confirm that SQL
  parameter binding was retained.
- Expanded regression coverage to include the escape
  character itself and combined character sequences.
- Removed only the DEF-012 strict XFAIL marker after
  confirming both original regression tests passed.
- Verified 19 extended regression cases, 56 passing
  security tests and 355 passing default application tests.
- Verified Ruff and Git whitespace checks.
- Reviewed documentation diffs to preserve historical
  evidence and unrelated team contributions.

**Problems found in the AI output and workflow:**

The additional-test update script was executed twice.
Its assertion prevented a duplicate modification because
the first execution had already updated the file.
A terminal command also contained a truncated traceback
option. The corrected test execution confirmed all 19
extended regression cases passed.

**Limitations:**

The new tests do not independently verify asset-tag-specific
matching or combined search filters. The remaining expected
failure concerns DEF-011, which is handled separately.

Local regression results do not replace CI or peer review.
The R07 score remains unchanged pending team reassessment.

**Related defect:** DEF-012 (#76).

**Related commit:** `0fb416b`.
### 6 December 2026 – DEF-011 remediation (Gadah)

**AI tool used:** ChatGPT (OpenAI)

**Purpose:** Assisted with implementing temporary login rate limiting, developing regression tests, removing the original T01 expected-failure marker and updating the associated security documentation.

**How I used and reviewed the output:** I executed the regression tests locally and checked the implementation against the expected authentication behaviour. The extended regression suite achieved 11 passed tests. The original T01 test passed after removing its strict XFAIL marker without weakening its assertions.

A duplicate application-isolation test definition was identified. Both definitions were compared using Python's abstract syntax tree before removing the identical duplicate. Ruff checks subsequently passed.

An initial AI-generated traceability update script failed because of a dash-character mismatch. The script stopped before modifying the file. The matching logic was corrected and the resulting Git diff was inspected.

**Verification results:** The security suite achieved 47 passed and 2 xfailed. The default application regression suite achieved 346 passed, 24 deselected and 2 xfailed. Ruff and Git whitespace checks passed. Both remaining expected failures relate to DEF-012.

**Limitations:** The rate limiter stores counters in memory per application instance and does not persist across server restarts or multiple workers. Temporary username restrictions may introduce account availability risks. The 24 deselected tests were not verified in the default regression run. R08 remains at 20 pending team reassessment. CI verification and peer review remain outstanding.

**Related defects:** DEF-011 (#64), DEF-012 (#76).

**Related PRs:** #65; DEF-011 remediation PR pending submission.
---

## 2026-12-04 · Individual reflection integration

- Who: Gadah Bengalha
- Tool: ChatGPT (OpenAI)
- Generated: Draft reflection wording, evidence references and document validation scripts.
- Verification: Compared the shared reflection document against the original branch and confirmed that other team members' contributions and meeting notes remained unchanged.
- Problems found: Missing final newline, corrected during validation.
- Limitations: Personal reflections require individual review to ensure they accurately represent personal experience. DEF-011 and DEF-012 remain unresolved, and PR #65 is awaiting approval.
- Related file: docs/reflection.md
