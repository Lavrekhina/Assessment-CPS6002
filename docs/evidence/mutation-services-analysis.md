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

## bookings.py: 142 survivors, 38 equivalent, 104 killed

Equivalent (cannot be killed, checked one by one):

| Reason | Count | Mutants |
|---|---|---|
| SQL keyword or identifier case changed; SQLite ignores case | 19 | cancel 65; create 116, 145, 146, 148; find_conflicts 7; get 7, 8; list 4, 5, 7, 8, 20, 21, 29, 30, 36, 41, 42 |
| `r["ID"]` for `r["id"]`; sqlite3.Row keys ignore case | 3 | find_conflicts 13, 29, 37 |
| Field name passed when parsing dates already stored in the DB; only visible if the DB held a corrupt date | 9 | find_conflicts 25, 30, 31, 33, 38, 39; cancel 40, 45, 46 |
| `exclude_id` is never passed by any caller (dead parameter from the AI scaffold) | 5 | find_conflicts 10, 11, 12, 14, 15 |
| `.get("purpose", None) or ""` behaves the same as the original | 2 | create 68, 70 |

Real gaps (104), killed by `tests/integration/test_booking_contract.py` (19 tests, 25 cases):

| Gap | Example mutant | Risk |
|---|---|---|
| Error contract: message and `details.rule` never asserted (BR-B1 to B6, DEF-008 paths) | message replaced with None | Clients get an empty or wrong error |
| `purpose` never checked: not stored, default, 200-char limit | `data.get("XXpurposeXX")`, limit 200 to 201 | Data silently lost |
| Who sees which bookings never checked | `if can(user, "booking:view_all")` (inverted) | Academics would see everyone's bookings (T08) |
| Cancel boundary `end_time == now` | `<=` to `<` | A finished booking could be cancelled |
| `booking_created` log event never checked | event name or IDs removed | Observability evidence lost (EXP-02 relied on it) |
| Whole-number float id (1.0) | `and` to `or` in the DEF-008 check | Valid requests rejected; string ids crash |

Result: 343 / 381 killed (90%), 142 to 38 survivors, all 38 equivalent.

## Services total after status.py and bookings.py

| | Killed | Survived | Score |
|---|---|---|---|
| Before (3 Dec baseline) | 710 | 602 | 54% |
| After | 843 | 469 | 64% |
| After, equivalent mutants excluded | 843 | 431 | 66% |

The 70% exit criterion is still not met. The remaining survivors are in
maintenance.py (165), equipment.py (132 + 64 with no tests), reports.py (69) and
faults.py (65 + 67 with no tests). Mutation testing is applied by risk, so the
booking rules (R01, R02) and the state machine (R04) came first. The rest is
recorded as residual risk R14 in the release decision.

## maintenance.py: 152 survivors, 31 equivalent, 121 killed (8 Dec)

Equivalent (31): 23 SQL keyword or identifier case changes; `row["ROLE"]` (sqlite3.Row
ignores case); 3 field names for dates already stored in the DB; 2 `.get` defaults that
behave the same; and `commit=None` in start/complete (None is falsy, exactly like False).

Real gaps (121), killed by `tests/integration/test_maintenance_contract.py` (30 cases):

| Gap | Example mutant | Risk |
|---|---|---|
| Error contract: messages, rule IDs (BR-M1, BR-M2, BR-M5) and field names never asserted | message replaced with None | Wrong or empty errors reach clients |
| `notes` never checked: stored, default, 500-char limit, kept on completion | `notes and task["notes"]` | Data silently lost |
| BR-M5: admin never started a technician's task; nobody tested an unassigned task | `not can(...) and ...` (any technician may start an unassigned task) | Permission bypass |
| List filters by status and technician never tested | `sql = " AND m.status = ?"` | Wrong task lists |
| Start when equipment is already under maintenance | status compared with a wrong string | Valid start rejected |
| R09 partial writes: equipment status committed before the task update | `set_status(..., commit=True)` | Equipment status changed although the task update failed |

The last group could only be killed by fault injection: the tests wrap the DB connection
so that the maintenance UPDATE fails, then check with a separate connection that the
equipment status change was not committed. This is the first fault-injection test for R09.

Result: 353 / 384 killed (92%), 152 to 31 survivors, all 31 equivalent.

## Services total, 8 Dec (local full run, 1,669 mutants)

| Module | 3 Dec | 8 Dec |
|---|---|---|
| status.py | 33% | 100% |
| maintenance.py | 58% | 92% |
| bookings.py | 63% | 90% |
| faults.py | 58% | 72% |
| equipment.py | 49% | 50% |
| reports.py | 22% | 33% |
| **app/services** | **54%** | **75.4%** (1,067 killed / 1,416) |

The 70% exit criterion is met: 75.4%, or 74.3% if the 20 mutants with no tests are
counted as survivors, and 79.2% if the 69 known equivalent mutants are excluded.
faults.py rose without new mutation work, through the fault-lifecycle tests (#69) and the
DEF-008 regression tests (#75). equipment.py and reports.py remain weak and are the next
targets. Evidence: docs/evidence/mutation-2026-12-08/local-full-run-stats.json.

## Pattern across modules
validation.py, status.py, bookings.py and maintenance.py had the same weakness: tests asserted THAT an error
was raised, not WHICH error. The starter test style was copied into new tests.
