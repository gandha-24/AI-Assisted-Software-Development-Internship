# PR Draft — Issue #300

## PR Title
`Add parking_fee unittest suite for issue #300`

## PR Description
### What
Adds 10 `unittest` test methods in `tasks/parking-fee-tests/tests_submission.py` covering `parking_fee(minutes)` using Python 3.11+ standard library only.

### Why
Fixes https://github.com/andrewsiah/agentswarm-data-tasks/issues/300. The existing placeholder test failed; the new suite verifies all tier boundaries (`0-15`, `16-60`, `61-180`, `181-1440`), exact `int` return type, `ValueError` for out-of-range ints, `TypeError` for `bool`/subclasses/floats/strings/`None`/containers, and type-before-range ordering (`-1.0` -> `TypeError`).

### How Tested
Ran:
```bash
python tasks/parking-fee-tests/check.py --solution "$PWD/tasks/parking-fee-tests/tests_submission.py"
```
Result:
```text
PASS parking-fee-tests: reference passed; 10/10 implementation mutants killed
```

### AI Disclosure
AI-assisted: drafted with an AI coding assistant, reviewed and tested by me.
