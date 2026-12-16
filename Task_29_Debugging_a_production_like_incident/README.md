Done = a production-like `ZeroDivisionError` incident is reproduced, regression-tested, fixed with structured logging, analyzed via `analyze_log.py`, and documented in `POST_INCIDENT_REPORT.md`.
Result = bug reproduced (`docs/reproduction.txt`), fixed in `ab58a05`, 3/3 pytest tests passing, and `analyze_log.py` verified (`docs/output.txt`).

## What this does
- Reproduces the empty-order `ZeroDivisionError` in `app.py` (`docs/reproduction.txt`).
- Fixes `average_order_value()` to return `0.0` safely with `request_id` and `input_size` logging.
- Parses `sample_app.log` via `analyze_log.py` to report level counts (`INFO: 9, ERROR: 5, WARNING: 1`) and first/last error timestamps.

## How to run it
From `Task_29_Debugging_a_production_like_incident` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python app.py
python analyze_log.py sample_app.log
```

## Output evidence
Real reproduction traceback is in [`docs/reproduction.txt`](./docs/reproduction.txt), and final test + `analyze_log.py` output is in [`docs/output.txt`](./docs/output.txt).

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted the failing regression test, the empty-list fix with `request_id`/`input_size` logging, `analyze_log.py`, and `POST_INCIDENT_REPORT.md`.
- I reproduced the crash before fixing, confirmed the regression test failed (`1 failed, 1 passed`), then verified `3 passed` after commit `ab58a05`.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Return `0.0` with a `WARNING` log on empty orders instead of raising `ValueError`:**
   - *Alternative:* Raise `ValueError("orders cannot be empty")`.
   - *Trade-off:* Returning `0.0` prevents HTTP 500 crashes for callers with zero-order days while still surfacing empty batches in logs.
2. **Add `request_id` and `input_size` to every log line:**
   - *Alternative:* Log only the final result or exception.
   - *Trade-off:* Slightly more verbose logs, but makes tracing which request caused an error immediate.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Writing a failing regression test before fixing a bug proves the test actually catches the incident.
- `logger.exception()` and correlation IDs (`request_id`) turn vague 500 logs into actionable timelines.
- Simple log-parsing scripts (`analyze_log.py`) quickly surface error counts and exact incident windows.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Write logs in JSON lines format so log analyzers do not depend on regex parsing.

## Checklist
- [x] Bug reproduced and saved to `docs/reproduction.txt`
- [x] Failing regression test committed first (`da1aeeb`)
- [x] `app.py` fixed with structured logging (`ab58a05`) and 3/3 tests passing
- [x] `analyze_log.py` created, tested, and saved to `docs/output.txt`
- [x] `POST_INCIDENT_REPORT.md` completed with real log timeline and commit hash
