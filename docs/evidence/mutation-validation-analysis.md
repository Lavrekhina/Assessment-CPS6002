# Mutation analysis: app/validation.py (issue #13)

| Run | Killed | Survived | Score |
|---|---|---|---|
| Before (26 Nov, after #9 tests) | 37 / 128 | 91 | 29% |
| After test_validation_messages.py | 125 / 128 | 3 | 97.7% (100% of killable) |

## Why 91 survived
Most survivors replaced an error message with None or dropped the field name.
The #9 tests only asserted THAT a ValidationError was raised, not WHICH one.
require_fields had no unit tests (19 survivors). Default limits (min_len=1,
max_len=255) were never exercised because every test passed explicit limits.

## Remaining survivors: equivalent mutants (cannot be killed)
parse_datetime mutants 11, 12, 13 change the text of the internal
ValueError("not a date-time"). It is caught on the next line by
`except ValueError:` and replaced with the user-facing ValidationError,
so its text is never observable.

## Lessons
- Coverage is not strength: the code was executed by 56 tests, yet 91 mutants survived.
- Substring assertions are weaker than exact ones (asset_tag mutant 21).
- A boundary nobody tested (length 1) hid mutant 13.
