# Team reflection log: LEMMS (CPS6002 Assessment 2)

One shared file for meeting notes and each person's reflections.

**How to use it**
- **Meeting notes:** add a new entry at the top of the Meetings section after every meeting or chat where we decide something.
- **Reflections:** each person writes ONLY in their own section, in their own words. Part B is marked individually,
  and git history shows who wrote what.
- Fill in reflections soon after each task, while you still remember. Short notes are fine.
- Link evidence (issue/PR numbers, files) so the report can point to it.

Part B criteria these notes feed: C3 defects and regression (15%), C4 critical evaluation (15%), C5 rationale and reflection (10%).

---

# Meetings

Newest first. Copy the template for each new meeting.

<!-- TEMPLATE
## YYYY-MM-DD · <topic>
- **Attendees:**
- **Format:** in person / online / chat
- **Discussed:**
- **Decisions:**
- **Actions:** (who, what, by when)
-->

## 2026-11-26 · Postman for API testing  (please check and correct)
- **Attendees:** Sofia (+ team by message)
- **Format:** chat, following the professor's suggestion in class
- **Discussed:** the professor suggested Postman for API testing.
- **Decisions:** Postman belongs to Q2 (Melisa). Collection to be exported to tests/postman/; password kept in a Postman environment variable, never committed. Sofia to add a Newman stage to CI.
- **Actions:** Melisa: first Postman collection (login + booking flow). Sofia: Newman CI stage once the collection exists.

## 2026-11-15 · Stream allocation  (please check and correct)
- **Attendees:** Sofia, Melisa, Gadah
- **Format:**
- **Discussed:** splitting the four Q areas between three people.
- **Decisions:** Sofia: Q1 unit + mutation + CI + Q4 performance and reliability. Melisa: Q2 functional and integration. Gadah: Q3 exploratory, usability, accessibility + Q4 security. Work on branches, every PR reviewed by a teammate.
- **Actions:** everyone runs the app locally and comments on issue #2 by 21 Nov.

---

# Sofia (Q1 unit testing, mutation analysis, CI, performance and reliability)

### 1. CI setup and the two CI defects (15–16 Nov)
**Facts:** DEF-001 (#30) lint failures in the generated scaffold, fixed in #25. DEF-002 (#31) mutation stage green
in 30 s while testing nothing; fixed in #27, verified by a 26-minute run with real results. Baseline 24.4% (#28).

**My reflection:**
- How did I notice that the 30-second mutation stage was wrong?
- What does this tell me about trusting a green CI tick?
- What would I check first next time?

---

### 2. Unit tests for validation.py, booking rules, overdue (22 Nov, #9–#11)
**Facts:** EP + BVA tables before coding. 56 tests for validation.py, 23 for booking rules, 9 for overdue.
Found DEF-003 (#35, trailing junk accepted via `[:16]`) and DEF-004 (#37, `\d` accepts non-ASCII digits).
Evidence: docs/evidence/DEF-003-*, DEF-004-*.

**My reflection:**
- Why did choosing partitions on paper first find bugs that "happy path" tests would miss?
- DEF-004: what did I learn about `\d` in Python? Would I have thought of it without EP?
- The first red CI run for DEF-003 failed for the wrong reason (lint). What did that teach me?

---

### 3. CI timeout DEF-005 (26 Nov, #41, PR #42)
**Facts:** nightly mutation runs failed 3 nights in a row at 60 min. Root cause: scrypt password hashing in every
test fixture (~70 ms per hash). Test suite 29.6 s → 1.4 s (~22×); mutation stage then finished in ~10 min.

**My reflection:**
- Why was "just raise the time limit" not the right first fix?
- How did timing data (`--durations`) change my diagnosis?
- What trade-off did I make (fast hashing in tests only), and is it safe?

---

### 4. Mutation analysis (26 Nov, #13, PR #43)
**Facts:** whole app 24.4% → 43.7%; "no tests" 561 → 250 but survivors flat (~650). validation.py 91 survivors → 3
(97.7%). Remaining 3 are equivalent mutants (internal ValueError text never observable).
Evidence: docs/evidence/mutation-validation-analysis.md.

**My reflection:**
- 56 passing tests but 91 survivors: what does that say about coverage vs test strength?
- How did I decide a mutant was "equivalent" rather than a test gap?
- Which other module would I analyse next, and why?

---

### 5. Property-based tests (26 Nov, #12, PR #44)
**Facts:** 11 properties × 100 generated cases, 0 failures. Includes an independent oracle for overlap.

**My reflection:**
- What do property tests give that my BVA tests don't, and the other way round?
- Did finding no defects mean the work was wasted? Why or why not?

---

### 6. Reliability experiment EXP-02 and DEF-007 (26 Nov, #24, #49, PR #50)
**Facts:** 20 simultaneous clients per round. Before fix: 10/10 rounds double-booked on my Mac (up to 20 bookings
for one slot); 3/10 on Linux. After fix (BEGIN IMMEDIATE): 0/30. Traced via X-Request-ID in JSON logs.
Evidence: docs/experiments/EXP-02-*.

**My reflection:**
- Why did none of the ~200 normal tests find this bug?
- What does the Mac vs Linux difference say about testing concurrency?
- What are the limits of the fix (dev server, SQLite only)?

---

### 7. Performance experiment EXP-01 (#23)
**Facts:** (fill in after the run)

**My reflection:**

---

### 8. Working with AI (ongoing)
**Facts:** see docs/ai-usage-log.md. Problems caught in AI output: lint failures, a wrong survivor count (0 instead
of 5), a patch with a too-long line, a race condition the AI's own run understated.

**My reflection:**
- When was AI most useful, and when did I have to correct it?
- How did I check its output before trusting it?

---

### 9. Team and process
**My reflection:**
- What worked in reviewing Melisa's and Gadah's PRs?
- What would I organise differently from the start?

---

# Melisa (Q2 functional and integration testing, Postman)

### 1. Booking integration tests and decision tables (#33, #46)
**Facts:** booking tests with BVA on duration, status and role decision table, cancellation rules, full
fault → maintenance → booking workflow. Review feedback from #33 addressed in #46.

**My reflection:**
- Why did I choose decision tables for the booking rules?
- What did the review comments change in my tests (e.g. asserting rule IDs)?
- Which rules are still weakly tested?

### 2. DEF-006: Unicode equipment filter causes HTTP 500 (#47)
**My reflection:**
- How did I find it? How did I narrow down the cause?
- Fix and regression test: what did I do and how did I verify it?

### 3. Postman API tests
**My reflection:**
- What does Postman add compared with the pytest integration tests?
- What were its limitations?

### 4. Working with the team and AI
**My reflection:**

---

# Gadah (Q3 exploratory, usability, accessibility; Q4 security)

### 1. Exploratory sessions 1–2 (#40)

**Facts:** I completed 42 checks across three exploratory testing sessions covering equipment search, academic bookings and technician workflows. Two usability defects were identified: Q3-USE-001 (DEF-009, #59) and Q3-USE-002 (DEF-010, #60).

**My reflection:**

What stood out to me during exploratory testing was that the system could work correctly from a technical perspective but still cause confusion for users. For example, the booking form remained available for equipment that was out of service, even though the system correctly rejected the booking afterwards. This showed me why passing automated tests does not necessarily mean the system provides a good user experience.

Testing from different user roles helped me understand how actions performed by a technician could affect an academic user. I used observations from each session to guide further checks, particularly around equipment status and booking restrictions.

If I were to repeat this process, I would introduce exploratory testing earlier and spend more time investigating interactions between different user roles and unexpected system behaviour.

**Evidence:** Issue #40, PR #61, defects #59 and #60, regression PR #68, and the three session reports in `docs/exploratory/`.

### 2. Accessibility (keyboard walkthrough, axe)

**Facts:** All 14 automated axe accessibility scenarios passed. I also completed a manual keyboard-only booking walkthrough and 12 successful Playwright executions across Chromium, Firefox and WebKit.

**My reflection:**

Accessibility testing made me consider how users with different needs might interact with the system. Although all 14 axe scenarios passed, I understood that this did not automatically mean the application was fully accessible.

The keyboard-only walkthrough allowed me to check whether I could navigate through the booking process without using a mouse, including checking the navigation order and visibility of keyboard focus.

Cross-browser testing was also useful because it allowed me to check whether important user journeys behaved consistently across three different browser engines.

One limitation of my testing was that I did not use a screen reader. If I were to carry out further accessibility testing, I would include screen reader testing and more keyboard-only journeys across different user roles. This would provide stronger evidence of accessibility beyond automated checks alone.

**Evidence:** Issues #21 and #22, PRs #62 and #63, `docs/evidence/accessibility/` and `docs/evidence/playwright/`.

### 3. Security testing (threat model T01–T12)

**Facts:** I investigated all 12 threats identified in the STRIDE threat model. Following peer review and regression improvements, the security suite returned 35 passed tests and three strict expected failures. The post-merge local regression suite returned 321 passed tests with no unexpected failures. Bandit and pip-audit reported no findings within their scanned scope.

**My reflection:**

Using STRIDE helped me approach security testing in a more structured way rather than testing vulnerabilities without a clear purpose. It allowed me to link individual tests to identified threats and consider the potential impact of security weaknesses.

One of the most significant findings was the absence of brute-force protection on the API login endpoint. The system continued to accept login attempts after 20 unsuccessful attempts without applying rate limiting or account lockout. This resulted in DEF-011 and an increase in the R08 risk score from 16 to 20.

Following Sofia's review, I strengthened the wildcard search assertions and discovered that searches containing percentage and underscore characters returned unrelated equipment records. This became DEF-012. Reviewing the application source code helped me understand that this was caused by SQL LIKE wildcard handling rather than confirmed SQL injection.

This experience showed me that a test can pass because its assertions are not strong enough. Separating the wildcard regression checks and recording them as strict expected failures allowed the known defect to remain visible without preventing unrelated tests from running successfully. However, expected failures do not mean that the underlying defects have been fixed.

The static security checks also demonstrated the importance of combining different testing techniques. Although Bandit and pip-audit reported no findings, dynamic testing still identified weaknesses that required further investigation.

In future, I would introduce security testing earlier, develop stronger assertions from the beginning and extend the assessment using tools such as OWASP ZAP. I would also verify that remediation had been implemented successfully before reducing the associated risk scores.

At the time of writing, DEF-011 and DEF-012 remain unresolved. PR #65 has passed its executed CI checks but is still awaiting peer approval. The security results therefore represent verified branch-level evidence rather than completed integration into develop.

**Evidence:** Issues #18, #19, #64 and #76, PRs #65, #66, #67, #77, #78 and #79, `docs/threat-model.md`, `docs/risk-register.md`, `docs/defects/DEF-011.md`, `docs/defects/DEF-012.md` and `docs/evidence/security/`.

### 4. Working with the team and AI

**My reflection:**

Working as part of a team helped me understand the importance of communication, organisation and reviewing each other's contributions. Using GitHub issues, separate branches and pull requests allowed us to divide responsibilities while maintaining a record of individual contributions.

Sofia's feedback on my security tests was particularly useful because it encouraged me to reconsider whether my assertions were actually checking the intended behaviour. This helped me identify an additional defect and improve the reliability of my testing evidence.

I also contributed to reviewing shared documentation and updating the traceability matrix so that my testing activities, results and identified defects could be linked to the relevant requirements and risks.

Throughout the project, I used AI to support test development, troubleshooting, documentation and the organisation of evidence. However, I learned that AI-generated suggestions should not be accepted without checking them. I reviewed suggested changes against the application source code, inspected Git differences and executed tests to verify the results.

There were occasions when AI-generated suggestions required correction, including insufficient wildcard assertions and an automated code replacement that did not match the existing source. Recording these limitations in the AI usage log helped maintain transparency about how AI contributed to my work.

If I were to complete a similar project again, I would improve my time management by breaking larger tasks into smaller milestones and requesting feedback earlier. Overall, this project helped me understand that software quality assurance is a continuous and collaborative process rather than simply checking whether tests pass.

**Evidence:** PRs #48, #51, #65, #80 and #81, Git commit history, peer-review comments, `docs/traceability-matrix.md` and `docs/ai-usage-log.md`.
