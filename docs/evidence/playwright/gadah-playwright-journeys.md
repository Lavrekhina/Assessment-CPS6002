# Q3 – Cross-Browser Playwright User Journeys

## 1. Overview

- **Tester:** Gadah Bengalha
- **Date:** 30 November 2026
- **GitHub issue:** #21
- **Requirement:** NFR-05
- **Branch:** `test/21-playwright-journeys`
- **Test file:** `tests/e2e/test_user_journeys.py`

## 2. Testing Objectives

The objective was to verify that four core LEMMS user
journeys function consistently across Chromium, Firefox
and WebKit. The tests cover realistic interactions
performed by academic, technician and administrator users.

## 3. Testing Environment

| Component | Details |
|---|---|
| Operating system | macOS 26.6.2 ARM64 |
| Python | 3.11.18 |
| pytest | 9.2.0 |
| pytest-playwright | 0.10.0 |
| Browsers | Chromium, Firefox and WebKit |
| Database | Temporary seeded test database |
| Testing approach | Automated end-to-end testing |

## 4. Test Design and Methodology

Playwright was used to automate browser interactions
through the application's user interface.

The tests were implemented in a separate test file to
preserve the existing shared test suite and minimise
interference with other team members' work.

Application templates, routes and role permissions were
reviewed before implementation to ensure that the tests
used appropriate selectors and authorised user accounts.

Browser-specific test data was used where necessary to
reduce conflicts between executions.

## 5. Automated User Journeys

| ID | Journey | Role | Expected outcome |
|---|---|---|---|
| Q3-E2E-001 | Book and cancel equipment | Academic | Booking appears and is removed after cancellation |
| Q3-E2E-002 | Report a fault | Academic | Submitted fault appears in equipment fault history |
| Q3-E2E-003 | Complete maintenance | Administrator and Technician | Maintenance progresses to completed status |
| Q3-E2E-004 | Add equipment | Administrator | New equipment is successfully created and displayed |

## 6. Cross-Browser Results

| Journey | Chromium | Firefox | WebKit |
|---|---|---|---|
| Book and cancel equipment | PASS | PASS | PASS |
| Report a fault | PASS | PASS | PASS |
| Complete maintenance | PASS | PASS | PASS |
| Add equipment | PASS | PASS | PASS |

### Execution Summary

| Metric | Result |
|---|---|
| Total user journeys | 4 |
| Browser engines | 3 |
| Test combinations | 12 |
| Passed | 12 |
| Failed | 0 |
| Pass rate | 100% |
| First full execution | 8.18 seconds |
| Second full execution | 7.68 seconds |
| Warnings per execution | 1 |

All 12 test combinations passed in two consecutive
full executions, providing evidence of repeatability
under the tested conditions.

## 7. Reproduction Instructions

Run the following command from the project root:

```bash
python -m pytest tests/e2e/test_user_journeys.py -m e2e --browser chromium --browser firefox --browser webkit -v
```

To generate the standalone HTML report:

```bash
python -m pytest tests/e2e/test_user_journeys.py -m e2e --browser chromium --browser firefox --browser webkit -v --html=docs/evidence/playwright/cross-browser-report.html --self-contained-html
```

## 8. Supporting Evidence

- [Cross-browser execution screenshot](Q3-E2E-004-Full-Cross-Browser-Results.png)
- [Automated HTML test report](cross-browser-report.html)
- [Playwright test implementation](../../../tests/e2e/test_user_journeys.py)

## 9. Limitations and Observations

A pytest deprecation warning relating to session-scoped
fixtures was observed during execution. This did not
prevent the tests from passing but should be reviewed
before upgrading to pytest 10.

The tests cover selected functional user journeys rather
than every possible interaction, input combination or
error condition.

Testing was conducted on macOS using three browser
engines. This does not establish compatibility across
all operating systems, physical devices or browser versions.

No functional failures were observed within the tested
journeys.

## 10. Conclusion

All four automated user journeys passed across Chromium,
Firefox and WebKit, achieving a 100% pass rate across
the 12 tested combinations.

The results provide evidence supporting NFR-05 and the
cross-browser testing objectives of Issue #21.

The automated tests also provide a reusable regression
testing resource for future application changes.
