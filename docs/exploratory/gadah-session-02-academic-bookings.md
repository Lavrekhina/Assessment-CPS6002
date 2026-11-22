# Exploratory Session 02 – Academic Equipment Bookings

**Charter:** Explore the LEMMS equipment booking and cancellation functionality from the perspective of an academic user. Investigate whether users can create valid bookings, understand booking restrictions, identify conflicting or invalid bookings, and cancel existing bookings. Evaluate feedback messages, error prevention, and potential usability problems using Nielsen's usability heuristics.

**Tester:** Gadah Bengalha
**Duration:** 45 minutes (actual)
**Session status:** Completed
**Session start time:** 20:43 GMT
**Session end time:** 21:28 GMT
**Build/commit:** 5fea44e054cbd1df1be589e7733e14ae89ff14ce
**Role used:** Academic (acad1)
**Browser:** Safari (macOS)


## Session notes (timestamped)
| Time | Action / observation | Bug? | Question? |
|------|----------------------|------|-----------|
| 20:44 | Q3-EXP-013: Opened Bookings page as acad1. Active bookings table displayed with Equipment, Start, End and Booked by columns. Message: "No active bookings." | No | No |
| 20:46 | Q3-EXP-014: Opened LAB-0001 Oscilloscope details as acad1. Equipment displayed as available in Room E101, with description, Start/End date-time fields, Purpose field and Book button. Booking form accessible to Academic user; no booking submitted. | No | No |
| 20:49 | Q3-EXP-015: Submitted a valid booking for LAB-0001 Oscilloscope as acad1, from 24 November 2026 10:00 to 11:00. The equipment details page displayed the booking under Upcoming bookings, attributed to Dr Alice Academic. | No | No |
| 20:50 | Q3-EXP-016: Opened the main Bookings page after creating a booking for LAB-0001 Oscilloscope. The booking appeared under Active bookings with the correct start time (24 November 2026 10:00), end time (11:00), and user (Dr Alice Academic). A Cancel button was visible. Result: PASS. | No | No |
| 20:52 | Q3-EXP-017: Clicked Cancel on the existing LAB-0001 Oscilloscope booking as acad1. The system displayed "Booking cancelled." and removed the booking from the Active bookings table, which then showed "No active bookings." Result: PASS. | No | No |
| 20:56 | Q3-EXP-018: Attempted to book LAB-0001 Oscilloscope as acad1 with start time 25 November 2026 15:00 and end time 25 November 2026 14:00. LEMMS rejected the booking and displayed "start_time must be before end_time." Result: PASS for validation; potential usability concern regarding technical error wording. | No | Yes |
| 20:59 | Q3-EXP-019: Created a valid booking for LAB-0001 Oscilloscope as acad1, from 26 November 2026 10:00 to 12:00. Verified that the booking appeared on the main Bookings page with the correct equipment, dates, times and academic user. Result: PASS. Booking retained for subsequent conflict testing. | No | No |
| 21:02 | Q3-EXP-020: Attempted to book LAB-0001 Oscilloscope for 26 November 2026, 11:00–13:00, overlapping an existing booking from 10:00–12:00. LEMMS rejected the booking and displayed "Equipment is already booked for part of that time." Result: PASS. Evidence: Q3-EXP-020-Overlapping-Booking.png | No | No |
| 21:04 | Q3-EXP-021: Attempted to book LAB-0001 Oscilloscope for 27 November 2026, 10:00–11:00, leaving Purpose empty. LEMMS accepted the booking and displayed "Booking confirmed." Potential validation concern if Purpose is required; requirement to be verified. Evidence: Q3-EXP-021-Empty-Purpose.png | No confirmed bug | Yes — investigate |
| 21:06 | Q3-EXP-022: Attempted to book LAB-0002 Centrifuge for 28 November 2026, 10:00–10:00, using the purpose "Academic laboratory testing". LEMMS rejected the zero-duration booking and displayed "start_time must be before end_time." Result: PASS. No functional defect. Repeated usability concern Q3-USE-001 regarding technical error wording. Evidence: Q3-EXP-022-Zero-Duration-Booking.png | No | Yes — Q3-USE-001 |
| 21:08 | Q3-EXP-023: Attempted to book LAB-0002 Centrifuge for 20 November 2026, 10:00–11:00, using purpose "Academic laboratory testing". LEMMS rejected the past-date booking and displayed "Bookings cannot start in the past." Result: PASS. No functional defect or usability concern identified. Evidence: Q3-EXP-023-Past-Date-Booking.png | No | No |
| 21:11 | Q3-EXP-024: Attempted a consecutive booking for LAB-0001 Oscilloscope on 26 November 2026, 12:00–13:00, immediately after an existing booking from 10:00–12:00. LEMMS accepted the booking, and both reservations appeared under Upcoming bookings without overlapping. Result: PASS. Evidence: Q3-EXP-024-Consecutive-Booking.png | No | No |
| 21:12 | Q3-EXP-025: Booked LAB-0001 Oscilloscope as acad1 for 26 November 2026, 09:00–10:00, immediately before an existing booking at 10:00–12:00. LEMMS accepted the booking and displayed both reservations under Upcoming bookings without overlap. Result: PASS. Evidence: Q3-EXP-025-Booking-Before-Existing.png | No | No |
| 21:18 | Q3-EXP-026: Submitted a booking for LAB-0003 (3D Printer) on 30 November 2026, 10:00–11:00, leaving Purpose blank. The booking appeared under Upcoming bookings, attributed to Dr Alice Academic. Result: ACCEPTED. Evidence: Q3-EXP-026-Blank-Booking-Purpose.png. Whether Purpose is mandatory requires confirmation against requirements. | No confirmed bug | Yes |
| 21:21 | Q3-EXP-027: Attempted to book LAB-0003 (3D Printer) for 1 December 2026, 10:00–10:00, with purpose "Academic laboratory testing". LEMMS rejected the zero-duration booking and displayed "start_time must be before end_time." Result: PASS. Evidence: Q3-EXP-027-Zero-Duration-Booking.png. | No | Yes |


## Bugs raised
No confirmed functional defects were identified during this exploratory session. Booking creation, cancellation, time validation and overlapping-booking prevention behaved as expected in the scenarios tested.

One potential requirements issue was identified in Q3-EXP-026: LEMMS accepted a booking with an empty Purpose field. This requires verification against the system requirements before it can be classified as a defect.

A separate usability concern, Q3-USE-001, documents technical wording in booking validation messages.
## Issues / usability concerns (Nielsen heuristic violated)
### Q3-USE-001 — Technical wording in booking validation error

- **Related test:** Q3-EXP-018
- **Role:** Academic (acad1)
- **Observation:** When the booking end time was earlier than the start time, LEMMS displayed "start_time must be before end_time."
- **Nielsen heuristic:** Match between system and the real world.
- **Impact:** The error uses internal field names rather than natural language, which may be less understandable to non-technical users.
- **Suggested improvement:** Display "The booking end time must be later than the start time."
- **Severity:** Low (usability concern; validation functions correctly).
- **Evidence:** Q3-EXP-018-Invalid-Booking-Time.png
## Coverage achieved & what's left to explore
### Coverage achieved

Exploratory Session 02 investigated equipment booking and cancellation functionality from the perspective of an Academic user (acad1).

The following areas were explored:

- Viewing active bookings before and after creating a reservation.
- Accessing the equipment booking form.
- Creating a valid equipment booking.
- Confirming booking details and ownership.
- Cancelling an existing booking.
- Rejecting bookings where the end time precedes the start time.
- Rejecting bookings starting in the past.
- Preventing overlapping reservations.
- Testing adjacent booking time boundaries.
- Submitting a booking with an empty Purpose field.
- Rejecting a zero-duration booking.

### Limitations and remaining coverage

- Testing was performed using the Academic role only.
- Booking behaviour for other user roles remains untested.
- Booking restrictions for equipment undergoing maintenance or marked out of service were not investigated.
- Concurrent booking attempts by multiple users were not tested.
- Whether Purpose is a mandatory field requires verification against the requirements.
- Further testing is needed to establish whether all validation messages are understandable to non-technical users.

### Session outcome

The scenarios tested demonstrated functioning booking creation, cancellation and several booking validation controls. No confirmed functional defects were identified. One usability concern relating to technical validation messages was documented as Q3-USE-001.
### Metrics: % time on test design and execution / bug investigation / setup

**Total session duration:** 45 minutes (20:43–21:28 GMT)

| Activity | Estimated duration | Percentage |
|---|---:|---:|
| Test design and execution | 35 minutes | 77.8% |
| Bug investigation | 5 minutes | 11.1% |
| Environment setup | 5 minutes | 11.1% |
| **Total** | **45 minutes** | **100%** |

**Measurement limitation:** The total session duration was recorded, but individual activities were not timed separately. The breakdown above is an approximate retrospective allocation based on the session activities, rather than independently measured timings.

