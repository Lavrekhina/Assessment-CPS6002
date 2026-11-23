# Exploratory Session 01 – Equipment Search

**Charter:** Explore the LEMMS equipment search functionality to assess whether users can locate equipment accurately using full names, partial names, different letter cases and invalid search terms. Investigate usability issues and unexpected behaviour.

**Tester:** Gadah Bengalha
**Date:** 19 November 2026
**Duration:** 49 minutes (actual)
**Session end time:** 12:37 GMT
**Session status:** Completed
**Build/commit:** 15d61f0766852cb5c7aab18df7b37d22b7e58143
**Role used:** Admin
**Browser:** Safari (macOS)

## Session notes (timestamped)
| Time | Action / observation | Bug? | Question? |
|------|----------------------|------|-----------|
| 11:50 | Q3-EXP-001: Searched "Oscilloscope" with status "Any". Expected one matching record (LAB-0001, Room E101, available). Actual: one correct record returned. PASS. Evidence: Q3-EXP-001-Full-Name-Search.png | No | No |
| 11:53 | Q3-EXP-002: Searched "Oscillo" with status "Any". Expected one matching record: Oscilloscope (LAB-0001, Room E101, available). Actual: One correct matching record returned. PASS. Evidence: Q3-EXP-002-Partial-Name-Search.png | No | No |
| 11:56 | Q3-EXP-003: Searched "oscilloscope" (lowercase) with status "Any". Expected one matching record despite different capitalisation: Oscilloscope (LAB-0001, Room E101, available). Actual: One correct matching record returned. PASS. Evidence: Q3-EXP-003-Case-Insensitive-Search.png | No | No |
| 12:01 | Q3-EXP-004: Searched "XYZNONEXISTENT999" with status "Any". Expected zero matching records and a clear no-results message. Actual: 0 item(s) displayed with "No equipment matches your search." PASS. Evidence: Q3-EXP-004-Invalid-Search.png | No | No |
| 12:03 | Q3-EXP-005: Submitted an empty search field with status "Any". Expected all five equipment records to be displayed. Actual: all five records (LAB-0001 to LAB-0005) displayed correctly without errors. PASS. Evidence: Q3-EXP-005-Empty-Search.png | No | No |
| 12:05 | Q3-EXP-006: Searched for equipment tag "LAB-0001" with status "Any". Expected one matching record: Oscilloscope (LAB-0001, Room E101, available). Actual: exactly one correct matching record displayed. PASS. Evidence: Q3-EXP-006-Equipment-Tag-Search.png | No | No |
| 12:06 | Q3-EXP-007: Applied the "available" status filter with an empty search field. Expected all five available equipment records (LAB-0001 to LAB-0005) to appear. Actual: all five records displayed with "available" status. PASS. Evidence: Q3-EXP-007-Available-Status-Filter.png | No | No |
| 12:09 | Q3-EXP-008: Applied the "booked" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-008-Booked-Status-Filter.png | No | No |
| 12:10 | Q3-EXP-009: Applied the "under maintenance" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-009-Under-Maintenance-Filter.png | No | No |
| 12:13 | Q3-EXP-010: Applied the "out of service" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-010-Out-of-Service-Filter.png | No | No |
| 12:19 | Q3-EXP-011: Searched "Oscilloscope" with the "available" status filter selected. Expected exactly one matching equipment record (LAB-0001, Room E101, available). Actual: One correct matching record displayed. PASS. Evidence: Q3-EXP-011-Combined-Search-Available.png | No | No |
| 12:25 | Q3-EXP-012: Searched for "  Oscilloscope  " with two leading and two trailing spaces and status "Any". Expected the system to ignore surrounding whitespace and return the matching Oscilloscope record (LAB-0001, Room E101, available). Actual: One correct matching record displayed. PASS. Evidence: Q3-EXP-012-Whitespace-Search.png | No | No |







## Bugs raised
No confirmed functional defects were identified during this exploratory testing session.

All 12 executed test cases produced results consistent with their expected outcomes. The equipment search functionality correctly handled full and partial equipment names, case-insensitive inputs, invalid search terms, empty searches, equipment tags, status filters, combined filtering and surrounding whitespace.

However, the absence of confirmed defects does not demonstrate that the functionality is entirely defect-free. Testing was limited to the available equipment records and selected input combinations. Additional testing with more varied datasets, edge cases and accessibility scenarios may reveal defects not identified during this session.

No bug reports were raised because no observed behaviour met the criteria for a confirmed defect.
## Issues / usability concerns (Nielsen heuristic violated)
No confirmed usability defects were identified during this exploratory session. However, the following observations were made in relation to Nielsen's usability heuristics.

**1. Visibility of system status**

The equipment search interface displays the number of matching records after a search. During testing, the results count updated correctly, allowing users to identify whether their search returned matching equipment.

**2. Error prevention and recovery**

When an invalid search term was entered (Q3-EXP-004), the system displayed "No equipment matches your search." This provided clear feedback rather than presenting an error or an unexplained empty table.

**3. Flexibility and efficiency of use**

The search functionality supported partial names (Q3-EXP-002), case-insensitive searches (Q3-EXP-003), equipment tags (Q3-EXP-006) and surrounding whitespace (Q3-EXP-012). These behaviours allow users to locate equipment without needing to enter exact equipment names.

**4. Recognition rather than recall**

The equipment results table displayed identifying information, including equipment tags, names, locations and statuses. This allowed users to recognise matching equipment without relying solely on memory.

**Limitations**

These observations are based on the 12 exploratory tests conducted. Keyboard-only navigation, screen-reader compatibility, responsive layouts and broader accessibility requirements were not evaluated. Therefore, no conclusions can be drawn about these aspects of usability.

No confirmed Nielsen heuristic violations were recorded during this session.
### Coverage achieved

During this 49-minute exploratory testing session, 12 test cases were executed against the LEMMS equipment search functionality. All 12 tests passed against their expected results.

The session covered:
- Exact equipment name searches.
- Partial equipment name searches.
- Case-insensitive searching.
- Invalid search terms and no-results handling.
- Empty search inputs.
- Equipment tag searching.
- Status filtering (available, booked, under maintenance and out of service).
- Combined equipment name and status filtering.
- Handling of leading and trailing whitespace.

### Limitations and remaining testing

Although all 12 tests passed, the results only demonstrate the behaviour observed using the available test data and environment.

The following areas require further investigation:
- Search behaviour when multiple equipment records match the same query.
- Search functionality using equipment descriptions.
- Combined searches involving unavailable equipment statuses.
- Special characters and unusual search inputs.
- Keyboard accessibility and usability of the search controls.
- Search performance with larger equipment datasets.

The absence of failures in this session does not establish that the equipment search functionality is defect-free. Further testing using more varied data and input combinations would provide stronger evidence of its reliability.
## Metrics: % time on test design and execution / bug investigation / setup
### Session time allocation

Total session duration: 49 minutes.

| Activity | Time (minutes) | Percentage |
|----------|----------------|------------|
| Test design and execution | 35 | 71.4% |
| Bug investigation | 0 | 0.0% |
| Setup, screenshots and documentation | 14 | 28.6% |
| **Total** | **49** | **100%** |

### Metrics evaluation

The majority of the session (71.4%) was allocated to test design and execution, during which 12 exploratory test cases were completed.

No time was allocated to investigating confirmed defects because all 12 test cases passed and no unexpected functional behaviour was recorded.

The remaining 28.6% was allocated to environment setup, capturing screenshots and documenting test observations.

The time allocation is a retrospective estimate rather than a contemporaneously recorded activity breakdown.

