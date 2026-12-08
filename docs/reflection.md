# Team reflection log: LEMMS (CPS6002 Assessment 2)

# Meetings

## 2026-12-06 · Scope for the final days

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** Sofia asked Gadah to open her reflection PR and to say by the evening whether she could fix DEF-011 before the 8 Dec meeting. Gadah is travelling on 7 Dec.
- **Decisions:** Gadah focuses on the mandatory tasks only. The DEF-011 and DEF-012 fixes are optional; if they are not done, they are recorded as accepted residual risks in the release decision. No additional tasks were added.
- **Actions:** Gadah: reflection PR and her Part B corrections, that evening. Sofia: release decision updated accordingly.

## 2026-12-05 · Merges and remaining tasks

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** Melisa merged develop into #75 and moved her traceability rows (334 tests passed, 3 expected failures). Sofia merged #75 and #84 (DEF-008 closed) and #65 and #81 (#18 closed). Gadah asked what else she could do.
- **Decisions:** Melisa: R03 and R05 v3 scores, review #82, export the Postman collection to `postman/` with no password (a `{{password}}` variable), then her reflection. Gadah: approve #51, then optional DEF-012 fix, DEF-011 fix and an evidence index.
- **Actions:** Melisa and Gadah as above; Sofia to add a Newman stage to CI once the collection exists (done in #87).

## 2026-12-04 · DEF-012 and reflections

- **Attendees:** Sofia, Gadah, Melisa
- **Format:** group chat
- **Discussed:** Gadah asked whether to fix DEF-012 in a separate PR or mark the wildcard regression tests as strict xfail in #65. In the evening Gadah finished her reflection on a branch built on #51 and shared her Part B draft.
- **Decisions:** Both, in order: split the wildcard check into its own strict-xfail test in #65 so CI stays green, then fix DEF-012 in a separate PR. Reflections go through PRs into develop once #51 is merged. Deadlines: Sunday 6 Dec for open tasks; 7-8 Dec for reflections and the report.
- **Actions:** Gadah: update #65 (done 4 Dec). Melisa: R01 v3 row and Postman collection.

## 2026-12-03 · Review split, remaining work and the report

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** Sofia merged her approved PRs and Melisa's #55, #57 and #58. Review of Gadah's security PR #65 (32 tests across 12 STRIDE threats). Gadah asked what she had left for the whole project. Sofia shared "CPS6002 Project Overview & Remaining Work (3 Dec)". Questions about the report and submission.
- **Decisions:** Review split: Sofia reviews Melisa's #55, #57, #58 and Gadah's #65, #68; Melisa reviews Gadah's #61, #62, #63, #66; Gadah reviews Sofia's #48 and #51. #67 is merged after #48 and combined by Sofia. #65: T01 marked strict xfail, wildcard result checked. DEF-008 follow-up: a shared `validate_int()` for faults and maintenance; #56 stays open until then. Gadah asked to fix #64 (brute force, R08 = 20) by Saturday, or it becomes an accepted residual risk. Report: one report of 3,000 words (about 900 shared Part A, about 700 each for Part B). Sofia submits on Moodle as group lead. The lecturer will publish a report template by Sunday.
- **Actions:** all reviews by Saturday 5 Dec; Gadah aims to finish by Sunday 6 Dec.

## 2026-12-02 · STRIDE security results

- **Attendees:** Gadah, Sofia
- **Format:** group chat
- **Discussed:** Gadah completed STRIDE testing for #18: 32 new automated tests covering all 12 threats. The security suite returned 35 passed and 1 failed; the failure is T01 (no brute-force protection), reported as #64.
- **Decisions:** reviewed by Sofia on 3 Dec (see above).
- **Actions:** none new.

## 2026-11-30 · Gadah's M2 progress

- **Attendees:** Gadah, Sofia
- **Format:** group chat
- **Discussed:** Gadah completed all three exploratory sessions (42 scenarios) with screenshots, including the technician session; raised Q3-USE-002 as defect #60 and opened PR #61 for session 3; her local setup results are on issue #2. She was working through accessibility and Playwright before the M2 deadline.
- **Decisions:** Sofia to review the next day.
- **Actions:** Gadah: accessibility and Playwright.

## 2026-11-27 · Weekend update and M2 tasks

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** progress before the weekend (CI green, 7 defects logged). Follow-up from the review of #52: `equipment_id=abc` still returned all bookings.
- **Decisions:** Melisa: validate any value, not only digits (DEF-006 follow-up), and add v2 scores for R01, R03 and R05 (R01 up because of DEF-007). Gadah, by Sunday: comment on issue #2, log Q3-USE-001 as an issue, session 3 as tech1, keyboard walkthrough and axe scan; Playwright can move if it is too much; v2 scores for R07, R08, R11 and R12. Everyone writes a few reflection lines after each task.
- **Actions:** as above, by Sunday 29-30 Nov.

## 2026-11-26 · Postman for API testing

- **Attendees:** Sofia, Melisa
- **Format:** group chat, after the lecture
- **Discussed:** the lecturer covered Postman in class and said using it for API testing helps achieve a good mark. API testing is Melisa's area (Q2).
- **Decisions:** Melisa uses Postman for the API tests and takes screenshots in Postman for the appendices.
- **Actions:** Melisa: install Postman and build the collection. Outcome: collection in `postman/` with no password committed (#85), run in CI by Newman as stage 3b (#87).

## 2026-11-26 · Status update and M2 actions

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** CI green again after the nightly timeout fix (tests about 22x faster, DEF-005). Mutation score 24.4% to 43.7%, partly thanks to Melisa's integration tests. Melisa's new commits on `test/melisa-booking-tests` were not visible because that branch was already merged in #33. Gadah still had M1 items overdue.
- **Decisions:** Melisa opens a new PR for those commits. Gadah prioritises: log Q3-USE-001, session 3 as tech1, keyboard-only walkthrough, axe scan; Playwright moves to the next week if needed, as long as it is agreed.
- **Actions:** both by M2 (Sunday 30 Nov); Gadah works on fresh branches from develop.

## 2026-11-23 · Session 2 review

- **Attendees:** Sofia, Gadah
- **Format:** group chat
- **Discussed:** Sofia approved and merged Gadah's PR #40 (exploratory session 2), with follow-ups in the review comment.
- **Decisions:** new work starts on a fresh branch from develop: `git switch develop && git pull && git switch -c test/<issue#>-<short-name>`.
- **Actions:** Gadah: next tasks on new branches.

## 2026-11-22 · M1 check and M2 plan

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** Sofia asked Melisa to review her PRs #36, #38 and #39. Gadah asked for feedback: her search session write-up was thorough. M1 items (due 21 Nov) were overdue for Gadah.
- **Decisions:** Gadah: comment setup results on issue #2, open her first PR, commit the 12 session screenshots to `docs/evidence/`. For M2 (30 Nov): sessions 2 (acad1) and 3 (tech1), keyboard-only walkthrough, Playwright journeys, axe scan, at least 2 defects logged. Cross-browser testing can be dropped if it is too much. Try special characters in the search box.
- **Actions:** Gadah to reply with what she will have done by Wednesday 26 Nov.

## 2026-11-17 · Repository access and team guide

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** group chat
- **Discussed:** GitHub usernames for repository access (melisasistek8, gadahbengalha). Sofia shared `LEMMS-Team-Guide.docx` explaining the project and who does what. There was still uncertainty about the report and submission.
- **Decisions:** invitations sent to both. Tasks are independent, so everyone starts their own part straight away. Report questions to be clarified at Thursday's lecture.
- **Actions:** Melisa starts the next day; progress check on Thursday 19 Nov.

## 2026-11-15 · Stream allocation (please check and correct)

- **Attendees:** Sofia, Melisa, Gadah
- **Format:** online
- **Discussed:** splitting the four Q areas between three people.
- **Decisions:** Sofia: Q1 unit + mutation + CI + Q4 performance and reliability. Melisa: Q2 functional and integration. Gadah: Q3 exploratory, usability, accessibility + Q4 security. Work on branches, every PR reviewed by a teammate.
- **Actions:** everyone runs the app locally and comments on issue #2 by 21 Nov.

---

# Sofia (Q1 unit testing, mutation analysis, CI, performance and reliability)

### 1. CI setup and the two CI defects (15–16 Nov)

Facts: DEF-001 (#30) lint failures in the generated scaffold, fixed in #25. DEF-002 (#31) mutation stage green
in 30 s while testing nothing; fixed in #27, verified by a 26-minute run with real results. Baseline 24.4% (#28).

My reflection:

The 30-second mutation stage looked wrong as soon as I compared it with what mutmut actually does. A real run on this codebase takes tens of minutes, not half a minute. I opened the job log and saw that the stage had finished with a green tick while reporting that it had tested nothing, or almost nothing. That was DEF-002. The pipeline had been configured so that the mutation command succeeded even when it had no mutants to run, which is the opposite of a quality gate.

A green tick only means the job exited zero. It does not mean the check measured what I think it measured. DEF-001 was the more obvious kind of failure (lint on the generated scaffold), so it was easy to trust. DEF-002 was worse because it looked healthy. I would have shipped a 24.4% mutation baseline thinking CI was already watching mutation, when it was not.

Next time I add a CI stage I will treat the first green run as suspicious until I have read the log. I want to see a non-zero number of cases, a runtime that matches a local run, and an artefact I can point to. If a stage that should take 20 minutes finishes in 30 seconds, I assume it is broken until I can explain why.

---

### 2. Unit tests for validation.py, booking rules, overdue (22 Nov, #9–#11)

Facts: EP + BVA tables before coding. 56 tests for validation.py, 23 for booking rules, 9 for overdue.
Found DEF-003 (#35, trailing junk accepted via `[:16]`) and DEF-004 (#37, `\d` accepts non-ASCII digits).
Evidence: docs/evidence/DEF-003-_, DEF-004-_.

My reflection:

Writing the EP and BVA tables before the tests forced me to name the invalid classes instead of only checking that a normal date and a normal asset tag work. Happy-path tests would have used values the parser already expected, so they would never have sent a datetime with trailing junk after the 16th character, or a tag with non-ASCII digits. Those two cases only existed because I had written "too long / extra characters" and "digit-like but not ASCII 0-9" as partitions. DEF-003 and DEF-004 came from those rows, not from exploring the code after the fact.

DEF-004 taught me that Python's `\d` in a regular expression is Unicode-aware by default, so it matches digits such as ², not only 0-9. I would not have thought of that from reading the requirement, which just said "digits". The partition "looks numeric but is not ASCII" put the character in the test; then the failure made me look up what `\d` actually matches. Without EP I would probably have used `\d` myself and believed the format was locked down.

The first red CI run for DEF-003 failed on lint, not on the failing test I had added. That was annoying, but it was useful. It reminded me that a red job is not a diagnosis: I have to read which check failed. It also showed that I needed a clean lint pass before I could even see whether the regression test was doing its job. I now treat "the pipeline is red" as a queue of independent checks, not as proof that the bug I care about has been caught.

---

### 3. CI timeout DEF-005 (26 Nov, #41, PR #42)

Facts: nightly mutation runs failed 3 nights in a row at 60 min. Root cause: scrypt password hashing in every
test fixture (~70 ms per hash). Test suite 29.6 s → 1.4 s (~22×); mutation stage then finished in ~10 min.

My reflection:

Raising the 60-minute timeout would have made the nightly job pass without telling me why three nights in a row had hit the cap. A longer limit hides a cost that every test pays. Mutation multiplies that cost by hundreds of mutants, so a slow fixture is not a scheduling problem, it is a design problem. I wanted the suite itself to be cheap enough that mutation could finish, not a pipeline that simply waited longer.

pytest --durations showed the real picture. The tests were not slow because of assertions or the database. Almost every expensive call was password hashing in the seed fixture, about 70 ms of scrypt each time. Once I saw that, the 29.6 s suite and the 60-minute mutation timeout were the same bug. Switching the test hash to pbkdf2 with one iteration brought the suite to about 1.4 s, and mutation finished in around 10 minutes. The timeout was never the defect.

The trade-off is that tests no longer use production hashing. That is safe only because the fast hash is confined to fixtures and never used by the live app. Production still uses scrypt. I would not have been comfortable changing the default in auth.py. The risk I accepted is that a hashing-configuration bug in production would not be caught by these unit tests; that belongs to a separate security check, not to every booking test paying 70 ms.

---

### 4. Mutation analysis (26 Nov, #13, PR #43)

Facts: whole app 24.4% → 43.7%; "no tests" 561 → 250 but survivors flat (~650). validation.py 91 survivors → 3
(97.7%). Remaining 3 are equivalent mutants (internal ValueError text never observable).
Evidence: docs/evidence/mutation-validation-analysis.md.

My reflection:

Fifty-six passing tests and 91 survivors in validation.py is the clearest evidence I have that coverage is not strength. Those tests executed the functions. They mostly asked whether a ValidationError was raised, not which message, which field, or which rule. Mutmut could blank the message or skip require_fields and the tests still passed. Statement coverage would have looked fine. The mutation score of 29% was the honest one.

I only labelled a mutant equivalent after I could not write a test that would fail if the mutant were present, because the changed value never leaves the function. The three remaining parse_datetime mutants change the text of an internal ValueError that is immediately caught and replaced with a user-facing ValidationError. No client, log, or test can see that string. If I could have asserted on the public error, I treated it as a gap and wrote a test. I would defend those three in a review by pointing at the except ValueError line.

I analysed the services next, starting with status.py and bookings.py, because the booking rules and the state machine sit on R01, R02 and R04. That is where a weak assertion would actually hurt a lab. I would not have spent the same effort first on reports.py even though its score was lower.

---

### 5. Property-based tests (26 Nov, #12, PR #44)

Facts: 11 properties × 100 generated cases, 0 failures. Includes an independent oracle for overlap.

My reflection:

BVA gave me the exact edges the rules name: 29 versus 30 minutes, 168 hours, start equal to now, intervals that touch. Those cases are few, chosen, and easy to explain in a report. Property tests gave me volume and relations I would not have typed by hand: overlap is symmetric, a non-overlapping set of windows never conflicts, generated datetimes still round-trip through the parser. The independent oracle for overlap was the important part, because it did not reuse the production function as its own expected result.

Finding no failures did not make the work wasted. The properties are a regression net over a much larger input space than the 23 booking-rule tests, and they sit next to those tests rather than replacing them. A green property run is evidence that the chosen invariants held for 1,100 generated cases. It is not evidence that every requirement is implemented. I would still have started with the paper partitions; the properties were there to shake the same code with inputs I had not imagined.

---

### 6. Reliability experiment EXP-02 and DEF-007 (26 Nov, #24, #49, PR #50)

Facts: 20 simultaneous clients per round. Before fix: 10/10 rounds double-booked on my Mac (up to 20 bookings
for one slot); 3/10 on Linux. After fix (BEGIN IMMEDIATE): 0/30. Traced via X-Request-ID in JSON logs.
Evidence: docs/experiments/EXP-02-\*.

My reflection:

The ordinary tests never found DEF-007 because they are sequential. Each test creates one booking, then another, and the second correctly sees the first. The bug is a check-then-act race: many requests pass the conflict check before any insert commits. You only see that if several clients hit the same slot at the same moment. About 200 passing tests were a false sense of safety for R01.

The Mac versus Linux split (10/10 double bookings on my laptop, 3/10 on Linux) is the other warning. Timing is part of the environment. One passing concurrent run proves almost nothing. I needed repeated rounds, two machines, and the JSON log with X-Request-ID so I could show that four different request IDs had each created a booking in the same second, not that a client had retried.

The fix is BEGIN IMMEDIATE around the check and the insert, which uses SQLite's single-writer lock. That is enough for this Flask dev server and this database. It would not be enough for several worker processes against Postgres without a unique constraint or an equivalent lock. Writes are also serialised now, so booking throughput under heavy load could suffer. EXP-01 did not saturate the server, so I cannot claim we measured that cost. For an internal pilot on SQLite I think the fix is the right one; for a multi-node deployment I would want a database constraint as well.

---

### 7. Performance experiment EXP-01 (#23, PR #54)

Facts: Locust at 5 / 20 / 50 users with 5 and 1,005 equipment items, 3 runs each. Every read endpoint met
NFR-02 with p95 of 90 ms or less, and 0 failures in every run. Login p95 grew to 1.7–8.8 s at 50 users (scrypt).
Method correction: v1 judged on the aggregated p95, which flipped between FAIL and PASS because logins were about 5%
of requests; v2 reports each endpoint separately. The server was never saturated, so maximum capacity is unknown.
Evidence: docs/experiments/EXP-01-\*.

My reflection:

Locust's single aggregated p95 mixed a small number of scrypt logins with a large number of cheap GET requests. Logins were about 5% of the mix, which is exactly where a 95th percentile flips depending on whether a slow login sits just inside or just outside that tail. The same setup therefore failed NFR-02 in one run and passed it in the next. I noticed because the pass/fail result was unstable while the server felt fine, so I dumped per-endpoint timings. Every read was tens of milliseconds; POST /api/login was several seconds. v1 was measuring the request mix, not the reads the NFR talks about.

"Target met" in v2 means that, on this laptop, with this Flask server, at 5, 20 and 50 users and at 5 and 1,005 items, every read endpoint stayed at 90 ms p95 or below with zero failures. Throughput still rose with users, so we never found the knee of the curve. I cannot say how many students the lab could support, only that we did not miss NFR-02 in the range we tried.

Slow login under load is both a problem and a feature. scrypt is meant to be expensive so that guessing passwords is costly, which is the right side of R08. The same cost means a class logging in together waits seconds, and we still have no lockout or rate limit (DEF-011). I would keep scrypt, but I would not treat login latency as a reason to weaken hashing. The missing piece is throttling, not a faster hash.

---

### 8. Working with AI (ongoing)

Facts: see docs/ai-usage-log.md. Problems caught in AI output: lint failures, a wrong survivor count (0 instead
of 5), a patch with a too-long line, a race condition the AI's own run understated, a wrong first explanation of the
CI/local mutation difference (it was an old commit, not a tool fault), and an overclaim about EXP-01 in the DEF-007
write-up. DEF-006, DEF-007 and DEF-008 were all in AI-generated code (R13 stays at 20).

My reflection:

AI was most useful as a drafter: scaffold, first-cut tests, YAML for CI, tables in a mutation write-up, Locust and concurrency scripts. That saved time on boilerplate I still had to understand. It was least trustworthy on numbers, on "why CI disagrees with my laptop", and on claims that went beyond the evidence. It once reported 0 survivors instead of 5, blamed mutmut for a nightly that had simply run an old commit, and wrote that EXP-01 showed "no measurable slowdown" from the DEF-007 fix when EXP-01 has no before/after comparison. DEF-006, DEF-007 and DEF-008 were all in AI-generated application code, which is why I have not lowered R13.

I do not merge AI output because it looks plausible. I run the tests, read the CI log, compare counts with the raw mutmut or Locust files, and read the diff. For equivalent mutants I opened each surviving mutant myself. For Newman I checked that 72 assertions actually ran. The usage log is there so that "I used AI" is not the same sentence as "I accepted what it said".

---

### 9. Team and process

My reflection:

Reviewing Melisa's PRs worked when I looked at what the tests asserted, not only whether they passed. On the booking work, asking for the business-rule id and for a check that a rejected request did not write a row made the tests describe the rule instead of the status code. That is the same lesson I had from mutation on my own code, so it was easy to see in someone else's. With Gadah, the useful part of review was keeping security and accessibility claims tied to a specific test or scan, and not letting a passing axe run stand in for a screen-reader check she had already marked as outstanding.

What I would change from the start is the stream split and the review rota. We decided who owned Q1, Q2 and Q3/Q4 early, which was right for the 70% individual mark, but we were slow to put shared files (risk register, traceability, CI) on a single person per week. I also generated the app before we had tests, so DEF-001 to DEF-004 arrived as cleanup of my own scaffold. Next time I would write the partition tables and the CI log checks in the same week as the first commit, and I would agree that nobody merges a quality-gate job without pasting the line from the log that shows how many tests or mutants actually ran.

---

### 10. Services mutation analysis (3 Dec, PR #72)

Facts: services baseline 54% (710 killed / 1,312). status.py 29 survivors, 0 equivalent → 100%. bookings.py 142
survivors: 38 equivalent (SQL case, sqlite Row keys, dead `exclude_id` parameter), 104 killed → 90%. Services total
64% (66% excluding equivalents), below the 70% exit criterion. Found that no test checked who sees which bookings
(a privacy rule, T08). The nightly CI showed old validation numbers because it ran on a commit from before #43 was
merged; a manual run (47096218410) reproduced my local numbers exactly.
Evidence: docs/evidence/mutation-services-analysis.md, docs/evidence/mutation-2026-12-03/.

My reflection:

validation.py, status.py and bookings.py all had tests that used pytest.raises and then stopped. That style came from the starter tests and I copied it, and so did later tests. Mutation kept finding the same gap: the exception type is checked, the message, details and who-sees-what are not. Once I had seen it in validation I should have searched for every pytest.raises in services before writing more of the same. The privacy miss (T08: an academic could have seen everyone's bookings if the permission check were inverted) is the serious version of that habit.

Equivalent mutants were the ones I could not kill without changing production code or inventing a corrupt database. SQLite ignores SQL identifier case, sqlite3.Row keys are case-insensitive, exclude_id is never passed, and date-field names on values already in the database only matter if the stored date is already invalid. I read each of the 38 remaining bookings.py survivors before accepting the label. If a reviewer asked me to defend one, I would show the mutant, the SQLite behaviour, and the absence of a caller. I would not call a mutant equivalent just because writing the test looked awkward.

64% against a 70% exit criterion is a missed target, not a rounding error. I stopped after status.py (100%) and bookings.py (90% of killable mutants) because those modules carry the booking and state-machine risks. The remaining survivors sit in maintenance, equipment, reports and faults. Stopping is a resource choice recorded as residual R14, not a claim that 64% is 70%. For the release decision that means services mutation is not met, and I would rather say that plainly than average in the equivalent mutants to look closer.

The nightly CI showing old validation numbers was not mutmut lying. It had run a 27 November commit from before PR #43. My local mutants/ folder was also stale at one point and mutmut refused to collect stats. Evidence comes from a commit hash plus a log, not from "I ran it on my machine" or "CI is green". The manual run 47096218410 matching my laptop is what I trust, because both names point at the same code.

---

### 11. CI pipeline: coverage gate, Node 24, Newman (PRs #69, #82, #87)

Facts: coverage 79% → 90% with tests for the BR-F3/F4 fault lifecycle and 14 HTML form flows; gate raised to
85% (ratchet 60 / 75 / 85). Actions moved to Node 24 versions to remove the deprecation warning (#14). Added stage
3b: Newman runs Melisa's Postman collection (15 requests, 72 assertions) against a seeded server, with a password
generated per run. I checked the log to confirm the 72 assertions really ran, after the DEF-002 lesson.
Evidence: .github/workflows/ci.yml, PR #87 run 47536152627.

My reflection:

Raising the coverage gate 60 → 75 → 85, instead of jumping to 85% on day one, meant each step was a ratchet the current suite could already pass. An 85% gate on a 60% codebase would have blocked every PR, including bug fixes, until someone wrote a large dump of tests in a hurry. The steps also made it visible when we actually earned the next number: 79% to 90% came from the BR-F3/F4 fault lifecycle and the HTML form flows, and then the gate moved to 85%. A gate you cannot fail is theatre; a gate that fails every build is noise.

I read the Newman log for the same reason I read the mutation log after DEF-002. A green stage 3b could have meant Newman started, or that the collection file was empty, or that assertions were skipped. The log for run 47536152627 showing 15 requests and 72 assertions is the evidence. The password is generated per run and not stored, which I also checked in the YAML rather than assuming.

Next I would keep an artefact for the mutation score on the same commit as the coverage report, so the nightly cannot quietly test an old SHA, and I would add a small brute-force/rate-limit check once DEF-011 is fixed. I would not add more locust to every PR; that belongs on a schedule, not on the critical path.

---

### 12. Release decision (PR #83)

Facts: draft proposes GO WITH CONDITIONS for an internal pilot, NO-GO for an internet-facing release until
DEF-011 is fixed. 3 of 6 exit criteria met (coverage 90%, 0 axe violations, read p95 of 90 ms or less); not met:
services mutation 64%, one open high defect (DEF-011), high risks R08 and R13 at 20.

My reflection:

I treated the six exit criteria as a list of claims, not as a score to average. Coverage, axe and read-endpoint p95 are met, and they matter for an internal pilot: the main paths are tested, pages are not obviously broken for automated a11y, and browsing stays fast on the hardware we have. The three misses are not equal. Services mutation at 64% is a test-strength gap I can explain module by module; I would not block a staff-only trial on that alone. R13 staying at 20 is a process warning we already mitigate with review. DEF-011 and R08 are different: there is no lockout, scrypt only slows guessing, and an internet-facing login page would be a gift to brute force. That is why the draft is GO WITH CONDITIONS for a lab-internal pilot and NO-GO until DEF-011 is fixed if the app is reachable from the internet.

If I were the lab manager I would make the same split. I would let technicians and academics use it on the university network, with a named owner watching the concurrency regression and the booking logs, and I would not put it on a public URL. What would change my mind toward a fuller GO is a merged rate limit or lockout with a regression test, and a services mutation score at or above 70% or a written accept of R14 by the module owners. What would change me to a full NO-GO even internally is another DEF-007-style integrity bug, or evidence that bookings leak across users in production data, not only as a surviving mutant.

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

### 1. Exploratory sessions 1–3 (#40)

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

PR #65 has passed its executed CI checks and has been merged into develop. The traceability update (PR #81) has also been merged. DEF-011 and DEF-012 remain open pending remediation and regression verification.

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
