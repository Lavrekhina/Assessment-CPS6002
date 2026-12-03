# Mutation analysis: app/services (Sofia, R04, R14)

Exit criterion (test-plan section 4): mutation score at least 70% on `app/services`.

## Baseline, 3 Dec (local full run, 206 tests)

| Module | Killed | Survived | No tests | Score |
|---|---|---|---|---|
| status.py | 14 | 29 | 0 | 33% |
| reports.py | 19 | 69 | 0 | 22% |
| equipment.py | 125 | 132 | 64 | 49% |
| faults.py | 89 | 65 | 67 | 58% |
| maintenance.py | 224 | 165 | 0 | 58% |
| bookings.py | 239 | 142 | 0 | 63% |
| **services total** | **710** | **602** | **131** | **54%** |

For comparison, validation.py is 125 / 128 (98%) and auth.py 38 / 56 (68%).
Statement coverage of the same code is about 90%, so high coverage is hiding
weak assertions here too.

## status.py: 29 survivors, 0 equivalent

| Group | Mutants | Why they survived |
|---|---|---|
| Message removed or changed | 11, 13, 24, 26 | Tests used `pytest.raises(ValidationError)` without checking the message |
| `details` broken (`field`, `allowed`) | 3, 5-9, 12, 14-18, 25, 27-33, 35 | No test read `details`, although the API returns it to clients |
| Unknown current status | can_transition 3, 5; check_transition 36, 38 | No test used a status outside the state machine, so `.get(current, None)` was never reached |

Fix: `tests/unit/test_status_messages.py` (4 tests, 9 cases) asserts the exact
message and details, the sorted `allowed` list, and that an unknown current
status gives a 422 ValidationError rather than a TypeError (500).

Result: 43 / 43 killed (100%), 29 to 0 survivors.

## Pattern across modules
validation.py and status.py had the same weakness: tests asserted THAT an error
was raised, not WHICH error. The starter test style was copied into new tests.
