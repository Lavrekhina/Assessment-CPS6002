# Q3 – Accessibility Audit

## 1. Audit Overview

- **Tester:** Gadah Bengalha
- **Date:** 30 November 2026
- **GitHub issue:** #22
- **Milestone:** M2 – Core Testing
- **Requirement:** NFR-04
- **Associated risk:** R11
- **Accessibility standard:** WCAG 2.2 Level AA
- **Operating system:** macOS
- **Automated testing browser:** Chromium
- **Manual testing browser:** Safari
- **Tools:** Playwright, pytest and axe-core 4.12.1

## 2. Objectives

The purpose of this audit was to evaluate the accessibility of LEMMS through automated accessibility scanning and manual keyboard-only testing. Particular attention was given to navigation, visible keyboard focus, form interaction and the ability of academic users to complete an equipment booking without using a mouse.

## 3. Testing Methodology

A combined automated and manual testing approach was adopted.

The existing accessibility tests were initially executed to establish a baseline. Coverage was then expanded through a separate test file, `tests/e2e/test_accessibility.py`, without modifying the existing shared testing scaffold.

The expanded audit covered nine identified application pages across 14 test scenarios, including selected admin, academic and technician views and the unauthenticated login page.

Manual keyboard testing was subsequently performed using Safari to evaluate interactions that automated accessibility tools alone cannot fully assess.

## 4. Automated Accessibility Results

| Metric | Baseline | Expanded audit |
|---|---:|---:|
| Test scenarios executed | 5 | 14 |
| Passed | 5 | 14 |
| Failed | 0 | 0 |
| Pass rate | 100% | 100% |
| Execution time | 3.83s | 4.86s |
| Warnings | 1 | 1 |

The expanded audit increased automated test coverage from five to fourteen scenarios, representing a 180% increase in the number of scenarios executed.

All expanded accessibility tests passed. The pytest deprecation warning did not prevent successful execution but should be monitored for future compatibility.

The detailed axe audit log records the tested pages, user roles, axe engine version and detected violations.

## 5. Manual Keyboard-Only Walkthrough

**User role:** Academic (acad1)

**Equipment:** LAB-0002 – Centrifuge

**Booking start:** 1 December 2026, 10:00

**Booking end:** 1 December 2026, 11:00

**Purpose:** Keyboard accessibility

| Test activity | Actual result | Status |
|---|---|---|
| Navigate from dashboard to equipment | Equipment link received visible keyboard focus | PASS |
| Select available equipment | Centrifuge selected using keyboard navigation | PASS |
| Access booking form | Date and time controls were accessible | PASS |
| Complete booking fields | Required booking information entered | PASS |
| Activate Book button | Button received visible focus and booking was submitted | PASS |
| Verify booking | Confirmation displayed and booking appeared in active bookings | PASS |

The booking journey was successfully completed using keyboard navigation. Visible focus indicators supported identification of the currently selected interactive element.

## 6. WCAG 2.2 AA Evaluation

| Success criterion | Evaluation | Outcome |
|---|---|---|
| 2.1.1 Keyboard | Equipment booking completed using keyboard controls | Supported |
| 2.1.2 No Keyboard Trap | No keyboard trap encountered during the tested journey | Supported |
| 2.4.3 Focus Order | Navigation and booking controls followed a usable sequence | Supported |
| 2.4.7 Focus Visible | Visible focus indicators observed on links and buttons | Supported |
| 3.3.2 Labels or Instructions | Booking fields displayed identifiable labels | Supported |

These findings provide evidence towards the selected success criteria within the tested journey. They do not establish complete WCAG 2.2 AA conformance.

## 7. Requirements and Risk Traceability

| Reference | Testing contribution |
|---|---|
| NFR-04 | Automated accessibility scanning and manual keyboard interaction |
| R11 | Evaluation of accessibility barriers affecting user interaction |
| Issue #22 | Expanded axe audit and keyboard-only walkthrough |

The results provide evidence towards reducing accessibility-related risk. Residual risk remains because automated tools and a single manual walkthrough cannot identify every possible accessibility barrier.

## 8. Evidence Register

| Evidence ID | Evidence file |
|---|---|
| Q3-A11Y-001 | [Baseline axe results](Q3-A11Y-001-Baseline-Axe-Results.png) |
| Q3-A11Y-002 | [Expanded axe results](Q3-A11Y-002-Expanded-Axe-Results.png) |
| Q3-A11Y-003 | [Detailed axe audit log](Q3-A11Y-003-Axe-Audit-Log.txt) |
| Q3-A11Y-004 | [Keyboard navigation focus](Q3-A11Y-004-Keyboard-Navigation-Focus.png) |
| Q3-A11Y-005 | [Keyboard equipment selection](Q3-A11Y-005-Keyboard-Equipment-Selection.png) |
| Q3-A11Y-006 | [Keyboard booking form](Q3-A11Y-006-Keyboard-Booking-Form.png) |
| Q3-A11Y-007 | [Completed booking form](Q3-A11Y-007-Keyboard-Booking-Completed-Form.png) |
| Q3-A11Y-008 | [Keyboard booking submission](Q3-A11Y-008-Keyboard-Booking-Submission.png) |
| Q3-A11Y-009 | [Keyboard booking verification](Q3-A11Y-009-Keyboard-Booking-Verification.png) |

## 9. Reproducibility

The expanded automated accessibility tests can be reproduced using:

```bash
python -m pytest tests/e2e/test_accessibility.py -m a11y -v
```

Detailed audit output can be generated using:

```bash
python -m pytest tests/e2e/test_accessibility.py -m a11y -v -s
```

## 10. Limitations and Recommendations

- Automated accessibility scanning cannot establish complete WCAG compliance.
- Manual testing was limited to the academic equipment booking journey.
- Screen reader compatibility was not evaluated.
- Additional manual testing across browsers, user roles and application workflows is recommended.
- The pytest deprecation warning should be reviewed to maintain future test compatibility.

## 11. Conclusion

The accessibility audit successfully expanded the existing automated test coverage and demonstrated that an academic user could complete an equipment booking using keyboard navigation.

All fourteen expanded automated scenarios passed, and the manual booking journey was completed successfully. The findings provide positive evidence towards NFR-04 and the mitigation of R11, while recognising the limitations of the testing scope and the need for continued accessibility evaluation.