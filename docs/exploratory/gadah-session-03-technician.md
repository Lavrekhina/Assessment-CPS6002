# Exploratory Session 03 – Technician Equipment Management

**Charter:** Explore the LEMMS application from the perspective of a technician user. Investigate equipment search behaviour using special characters, unexpected inputs and boundary conditions. Examine equipment deletion controls, role-based permissions, error handling and user feedback. Identify potential functional, security and usability defects, supported by reproducible evidence.

**Tester:** Gadah Bengalha
**Date:** 30 November 2026
**Duration:** 46 minutes (45 minutes planned; 1 minute overrun)
**Session status:** Completed
**Session start time:** 14:32 GMT
**Session end time:** 15:18 GMT
**Build/commit:** 79315318a68d238d626e8cfeaf28432696495309
**Role used:** Technician (tech1), with Academic (acad1) for cross-role booking restriction verification.
**Browser:** Safari (macOS)
**Related GitHub issue:** #20

## Session notes (timestamped)

| Time | Action / observation | Bug? | Question? |
|------|----------------------|------|-----------|
| 14:35 | Q3-EXP-028 – Searched for special characters `!@#$%^&*()` as technician (tech1), with status set to Any. Expected no matching equipment and graceful input handling. Actual: 0 items returned with the message "No equipment matches your search." No visible application error. PASS. Evidence: Q3-EXP-028-Special-Characters-Search.png. | No | No |
| 14:38 | Q3-EXP-029 – Entered a single quotation mark (') into the equipment search field with status set to Any. The system returned 0 items and displayed "No equipment matches your search." No visible application crash or database error occurred. PASS. Risk: R07. Evidence: Q3-EXP-029-Single-Quote-Search.png. | No | No |
| 14:39 | Q3-EXP-030 – Entered Unicode characters and an emoji (测试🔧é) into the equipment search field with status set to Any. The system returned 0 items and displayed "No equipment matches your search." Unicode input was retained correctly, with no visible application crash or encoding error. PASS. Evidence: Q3-EXP-030-Unicode-Search.png. | No | No |
| 14:42 | Q3-EXP-031 – Inspected LAB-0001 Oscilloscope details as tech1. Equipment editing, deletion and booking creation controls were not displayed. Status modification and fault reporting controls were available. Verified expected behaviour against the PERMISSIONS matrix in app/auth.py (lines 14–29). PASS at UI level. Server-side authorisation was not independently tested. References: REQ-06, R03. Evidence: Q3-EXP-031-Technician-Equipment-Controls.png, Q3-EXP-031-Technician-Equipment-Controls-2.png, Q3-EXP-031-Permission-Matrix.png. | No | No |
| 14:45 | Q3-EXP-032 – Attempted to report a low-severity fault for LAB-0001 using the six-character description "Broken". The system rejected the submission and displayed "description must be at least 10 character(s)." PASS. Validation behaved as expected, although the wording could be more user-friendly. References: REQ-03 (BR-F1), R12. Evidence: Q3-EXP-032-Short-Fault-Description.png. | No | No |
| 14:47 | Q3-EXP-033 – Submitted a low-severity fault for LAB-0001 using the description "Loose wire" (exactly 10 characters). The system accepted the minimum-length input and displayed "Fault reported. Thank you." Equipment status remained available. PASS – consistent with REQ-03 (BR-F1). Evidence: Q3-EXP-033-Minimum-Length-Fault.png. | No | No |
| 14:49 | Q3-EXP-034 – Verified the fault history for LAB-0001 following successful fault submission. The system displayed "[low] Loose wire (open)", confirming that the description, severity and initial fault status were displayed correctly. PASS – consistent with REQ-03. Evidence: Q3-EXP-034-Fault-History.png. | No | No |
| 14:52 | Q3-EXP-035 – As tech1, updated the low-severity fault "Loose wire" for LAB-0001 from open to in_progress. The system displayed "Fault updated." and correctly reflected the new status in the faults table. PASS – consistent with REQ-03 (BR-F3) and REQ-06. Evidence: Q3-EXP-035-Fault-In-Progress.png. | No | No |
| 14:54 | Q3-EXP-036 – Attempted to resolve the fault using four-character notes ("Done"). The system rejected the input with "resolution_notes must be at least 5 character(s)." The fault remained in_progress. Functional PASS – consistent with REQ-03 (BR-F4). Potential usability concern identified due to technical field naming in the validation message (R12). Evidence: Q3-EXP-036-Short-Resolution-Notes.png. | No (functional) | Yes |
| 14:56 | Q3-EXP-037 – Resolved the fault for LAB-0001 using exactly five characters ("Fixed") as resolution notes. The system accepted the minimum valid boundary, displayed "Fault updated." and changed the fault status to resolved. Resolution notes were displayed correctly and status update controls were removed. PASS – consistent with REQ-03 (BR-F3 and BR-F4). Evidence: Q3-EXP-037-Minimum-Resolution-Notes.png. | No | No |
| 15:01 | Q3-EXP-038 – Refreshed the Faults page after resolving the low-severity fault for LAB-0001. The fault remained resolved, the resolution note "Fixed" persisted, and no reopening or update controls were displayed. PASS – resolved fault state persisted and UI controls were appropriately restricted. Evidence: Q3-EXP-038-Resolved-Fault-Controls.png. | No | No |
| 15:03| Q3-EXP-039 – Reported a critical fault for LAB-0001 using the description "Electrical fault detected during equipment testing." The system displayed "Fault reported. Thank you." and automatically changed the equipment status from available to out of service. Fault submission successful; automatic status transition appears appropriate but requires confirmation against REQ-03. Evidence: Q3-EXP-039-Critical-Fault-Reporting.png. | No | Yes |
| 15:05 | Q3-EXP-040 – Applied the out-of-service status filter as tech1 following critical fault reporting. The equipment catalogue returned exactly one item, LAB-0001 Oscilloscope, with the correct out-of-service status. PASS – confirms consistency between equipment details and catalogue filtering. Evidence: Q3-EXP-040-O
| 15:06 | Q3-EXP-041 – Switched to acad1 to investigate booking restrictions following critical fault reporting. LAB-0001 displayed an out-of-service status, but the booking form and Book button remained available. Potential usability concern relating to Nielsen's error prevention heuristic. Server-side booking restrictions require further testing. Evidence: Q3-EXP-041-Out-Of-Service-Booking-Form.png. | Potential | Yes |
| 15:09 | Q3-EXP-042 – Attempted to book out-of-service equipment LAB-0001 as acad1 for 1 December 2026, 10:00–11:00. The system rejected the request and displayed "Equipment is out of service and cannot be booked." Functional validation PASS. However, the booking form remains available, allowing users to attempt an invalid action unnecessarily. Usability defect identified under Nielsen's error prevention heuristic (H5). Evidence: Q3-EXP-042-Out-Of-Service-Booking-Attempt.png. | Yes (usability) | No |
## Bugs raised
- **Q3-USE-002 – Booking form remains enabled for out-of-service equipment**
  - GitHub issue: #60
  - Severity: Low
  - Related tests: Q3-EXP-041 and Q3-EXP-042
  - Classification: Usability defect
  - Functional booking restriction passed; however, the interface allows users to attempt an unavailable action.
  - Status: Reported, awaiting triage.
  - Evidence:
    - Q3-EXP-041-Out-Of-Service-Booking-Form.png
    - Q3-EXP-042-Out-Of-Service-Booking-Attempt.png

## Issues / usability concerns (Nielsen heuristic violated)
### Q3-USE-002 – Booking form enabled for unavailable equipment

- **Related tests:** Q3-EXP-041 and Q3-EXP-042.
- **Nielsen heuristic:** H5 – Error prevention.
- **Observation:** The booking form remains enabled when equipment is out of service.
- **Impact:** Users may unnecessarily complete a booking form before discovering that the equipment cannot be booked.
- **Suggested improvement:** Disable or hide the booking form and display a clear explanation of equipment unavailability.
- **Severity:** Low.
- **GitHub issue:** #60.
- **Functional behaviour:** Booking restriction correctly enforced.

## Coverage achieved & what's left to explore
### Coverage achieved

- Equipment search using special characters, apostrophes and Unicode input.
- Technician role permissions and equipment controls.
- Fault description minimum-length boundary validation.
- Successful fault reporting and fault history verification.
- Fault status transitions from open to in progress and resolved.
- Resolution notes validation.
- Automatic equipment status change following critical fault reporting.
- Equipment filtering by out-of-service status.
- Cross-role verification of booking restrictions.
- Identification and reporting of usability defect Q3-USE-002 (GitHub issue #60).

### Remaining coverage

- Additional equipment status transitions.
- Concurrent fault reporting by multiple users.
- Fault reporting with excessively long descriptions.
- Cross-browser compatibility.
- Further maintenance workflow scenarios.

These areas were not fully explored within this session and remain candidates for future testing.

## Metrics: % time on test design and execution / bug investigation / setup
| Activity | Estimated percentage |
|---|---:|
| Test design and execution | 70% |
| Bug investigation and reporting | 20% |
| Session setup | 10% |
| **Total** | **100%** |

The percentages are retrospective estimates based on the activities undertaken during the 46-minute exploratory session, rather than individually timed measurements.

- Total session duration: 46 minutes.
- Total exploratory tests completed: 15 (Q3-EXP-028 to Q3-EXP-042).
- New usability defects reported: 1 (Q3-USE-002, GitHub issue #60).
- Evidence: Timestamped session notes and supporting screenshots.
