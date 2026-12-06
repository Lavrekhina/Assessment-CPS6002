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

### 7. Performance experiment EXP-01 (#23, PR #54)
**Facts:** Locust at 5 / 20 / 50 users with 5 and 1,005 equipment items, 3 runs each. Every read endpoint met
NFR-02 with p95 of 90 ms or less, and 0 failures in every run. Login p95 grew to 1.7–8.8 s at 50 users (scrypt).
Method correction: v1 judged on the aggregated p95, which flipped between FAIL and PASS because logins were about 5%
of requests; v2 reports each endpoint separately. The server was never saturated, so maximum capacity is unknown.
Evidence: docs/experiments/EXP-01-*.

**My reflection:**
- Why was the aggregated p95 misleading, and how did I notice?
- What does "target met" tell me, and what does it not tell me (capacity)?
- Is slow login under load a problem or a feature (scrypt vs brute force, R08)?

---

### 8. Working with AI (ongoing)
**Facts:** see docs/ai-usage-log.md. Problems caught in AI output: lint failures, a wrong survivor count (0 instead
of 5), a patch with a too-long line, a race condition the AI's own run understated, a wrong first explanation of the
CI/local mutation difference (it was an old commit, not a tool fault), and an overclaim about EXP-01 in the DEF-007
write-up. DEF-006, DEF-007 and DEF-008 were all in AI-generated code (R13 stays at 20).

**My reflection:**
- When was AI most useful, and when did I have to correct it?
- How did I check its output before trusting it?

---

### 9. Team and process
**My reflection:**
- What worked in reviewing Melisa's and Gadah's PRs?
- What would I organise differently from the start?

---

### 10. Services mutation analysis (3 Dec, PR #72)
**Facts:** services baseline 54% (710 killed / 1,312). status.py 29 survivors, 0 equivalent → 100%. bookings.py 142
survivors: 38 equivalent (SQL case, sqlite Row keys, dead `exclude_id` parameter), 104 killed → 90%. Services total
64% (66% excluding equivalents), below the 70% exit criterion. Found that no test checked who sees which bookings
(a privacy rule, T08). The nightly CI showed old validation numbers because it ran on a commit from before #43 was
merged; a manual run (47096218410) reproduced my local numbers exactly.
Evidence: docs/evidence/mutation-services-analysis.md, docs/evidence/mutation-2026-12-03/.

**My reflection:**
- Why did the same weakness (asserting THAT, not WHICH) appear in three modules?
- How did I decide which mutants were equivalent, and could I defend each one?
- Is 64% against a 70% target a failure? How do I justify stopping where I did?
- What did the CI/local difference teach me about where evidence comes from?

---

### 11. CI pipeline: coverage gate, Node 24, Newman (PRs #69, #82, #87)
**Facts:** coverage 79% → 90% with tests for the BR-F3/F4 fault lifecycle and 14 HTML form flows; gate raised to
85% (ratchet 60 / 75 / 85). Actions moved to Node 24 versions to remove the deprecation warning (#14). Added stage
3b: Newman runs Melisa's Postman collection (15 requests, 72 assertions) against a seeded server, with a password
generated per run. I checked the log to confirm the 72 assertions really ran, after the DEF-002 lesson.
Evidence: .github/workflows/ci.yml, PR #87 run 47536152627.

**My reflection:**
- Why raise the coverage gate in steps instead of all at once?
- Why did I check the Newman log instead of trusting the green tick?
- What would I add to the pipeline next?

---

### 12. Release decision (PR #83)
**Facts:** draft proposes GO WITH CONDITIONS for an internal pilot, NO-GO for an internet-facing release until
DEF-011 is fixed. 3 of 6 exit criteria met (coverage 90%, 0 axe violations, read p95 of 90 ms or less); not met:
services mutation 64%, one open high defect (DEF-011), high risks R08 and R13 at 20.

**My reflection:**
- How did I weigh "criteria not met" against the risk of each gap?
- Would I make the same decision if I were the lab manager? What would change it?

---

# Melisa (Q2 functional and integration testing, Postman)

### 1. Booking integration tests and decision tables (#33, #46)
**Facts:** booking tests with BVA on duration, status and role decision table, cancellation rules, full
fault → maintenance → booking workflow. Review feedback from #33 addressed in #46.

**My reflection:**

I chose decision table testing because the outcome of a booking depends on several conditions, including the user's role, equipment availability and whether an existing booking overlaps with the requested time. This allowed me to test combinations of conditions systematically rather than testing individual requirements in isolation.

Following peer review, I improved my tests by asserting specific business rule identifiers rather than relying solely on HTTP status codes. I also expanded my coverage to include equipment under maintenance, technician booking restrictions and additional boundary conditions. This taught me that a passing test does not necessarily demonstrate that the correct business rule has been enforced.

Although my integration tests provide evidence that booking rules operate correctly under the tested conditions, sequential testing alone cannot establish reliability during concurrent requests. In future projects, I would incorporate concurrency testing earlier and document decision tables before implementation.

**Evidence:** PRs #33, #46 and #58.

### 2. DEF-006: Unicode equipment filter causes HTTP 500 (#47)
**My reflection:**

During API validation testing, I discovered that supplying the Unicode character `²` as an equipment identifier caused an HTTP 500 response instead of a controlled validation error. Investigating the implementation revealed that Python's `isdigit()` accepted the character, although `int()` could not convert it.

I reproduced the defect through a failing regression test before implementing the correction. However, peer review identified that my initial fix did not adequately handle other invalid inputs, such as alphabetic characters. I subsequently strengthened the validation and expanded the regression testing.

This experience taught me that correcting one failing input does not necessarily address the underlying validation weakness. In future, I would examine related input partitions before implementing a correction, rather than concentrating only on the original defect.

**Evidence:** Issue #47; PRs #52 and #55.

### 3. DEF-008: Incorrect integer validation (#56)
**My reflection:**

I discovered that supplying a fractional equipment identifier, such as `1.9`, resulted in a successful booking because Python's `int()` silently converted it to `1`. Further investigation identified similar validation weaknesses in the fault and maintenance services.

I introduced shared integer validation and regression tests covering fractional and Boolean values. I also strengthened the tests by checking that rejected requests did not create unintended database records or modify equipment status where applicable.

During refactoring, an incorrect implementation initially went undetected by the targeted tests. Reviewing the Git diff helped identify and correct this mistake. This demonstrated the importance of combining automated testing with source code inspection.

Although the correction improved consistency across three services, technician identifier validation remained outside its scope. In future, I would investigate equivalent validation paths earlier to reduce the possibility of related defects remaining undetected.

**Evidence:** Issue #56; PRs #57 and #75; docs/defects/DEF-008.md.

### 4. Postman API tests
**My reflection:**

Using Postman allowed me to examine API behaviour through actual HTTP requests and inspect structured JSON responses. I developed an automated regression collection containing 15 requests and successfully executed 72 assertions without failures locally.

I learned that reliable API testing requires appropriate session handling, controlled test data and meaningful assertions. Using an isolated database reduced the risk of interfering with existing application data, while environment variables allowed authentication credentials to remain outside version control.

However, successful response assertions do not independently establish database integrity or exhaustive input coverage. The collection complements the pytest integration suite rather than replacing it. Sofia subsequently integrated the collection into CI through Newman in Stage 3b (#87), improving repeatability and providing continuous API regression evidence.

**Evidence:** PRs #85 and #87; postman/lemms.postman_collection.json.

### 5. Working with the team and AI
**My reflection:**

Peer review played an important role in improving my testing approach. Feedback helped me identify missing scenarios, strengthen assertions and improve persistence testing by creating a separate application instance rather than simply creating another client.

I used ChatGPT to support test design, debugging, code implementation and documentation. However, generated suggestions required verification through test execution, Git diff inspection and peer review. I documented mistakes and limitations in the AI usage log rather than treating generated output as automatically correct.

Updating the risk register also taught me that passing tests do not automatically justify reducing every risk score. Risk assessments must reflect the available evidence and remaining uncertainties.

In future projects, I would establish stronger test design documentation earlier, review related implementation paths before correcting defects and maintain traceability throughout development rather than updating it retrospectively.

**Evidence:** PRs #46, #58, #75, #84 and #85; peer review of #82; docs/ai-usage-log.md and docs/risk-register.md.

---

# Gadah (Q3 exploratory, usability, accessibility; Q4 security)

### 1. Exploratory sessions 1–2 (#40)
**Facts:** session 1 equipment search (12 checks), session 2 academic bookings (15 checks). Usability finding
Q3-USE-001: technical error wording ("start_time must be before end_time").

**My reflection:**
- What did exploratory testing find that scripted tests didn't?
- How did I choose what to try next during a session?

### 2. Accessibility (keyboard walkthrough, axe)
**My reflection:**
- What did axe find, and what could it NOT check?

### 3. Security testing (threat model T01–T12)
**My reflection:**
- Which threats were confirmed, and which remain as residual risk?

### 4. Working with the team and AI
**My reflection:**
