# Post-Incident Report

## Summary
`average_order_value([])` crashed with `ZeroDivisionError: division by zero` when given an empty order list, causing HTTP 500 responses in the simulated incident (`sample_app.log`).

## Impact
Any request calculating an average for `0` orders failed unhandled and triggered an elevated 5xx alert.

## Timeline (From `sample_app.log`)
- `2026-11-10 09:00:01,102` — Service started on `worker-1`.
- `2026-11-10 09:01:12` – `09:05:44` — Normal batches of 3 and 2 orders succeeded (`45.00`, `100.00`).
- `2026-11-10 09:12:03,015` — `Calculating average for 0 orders` logged.
- `2026-11-10 09:12:03,016` — Unhandled `ZeroDivisionError` at `app.py` line 16 (`avg = total / len(orders)`).
- `2026-11-10 09:12:03,020` — Request failed with HTTP 500.
- `2026-11-10 09:13:00,000` — Alert triggered: elevated 5xx rate.
- `2026-11-10 09:15:10,410` — On-call engineer acknowledged incident; `09:18:00` — investigation started.

## Root Cause
In `app.py` line 16 (`avg = total / len(orders)`), `average_order_value()` divided by `len(orders)` without checking for `len(orders) == 0`.

## Fix
Fixed in commit `ab58a05`: added an explicit `if count == 0:` guard returning `0.0` with a `WARNING` log, plus `request_id`, `input_size`, and `logger.exception(...)` on unexpected errors.

## Detection & What Went Well / Badly
- **Detection:** Automated 5xx alert fired within 1 minute (`09:13:00`), and `analyze_log.py` extracted `5` `ERROR` lines at `09:12:03,016`.
- **Went well:** Stack trace pointed directly to `app.py` line 16, and the regression test reproduced it immediately (`da1aeeb`).
- **Went badly:** Initial logs lacked `request_id` and `input_size` correlation fields, and no empty-list unit test existed before deployment.

## Prevention Steps
1. **Tests:** Keep `tests/test_empty_orders.py` in CI (`3 passed`).
2. **Input validation:** Guard empty collections (`count == 0`) at function boundaries.
3. **Alerting threshold:** Alert on any `ERROR` spike (`> 0` `ZeroDivisionError` in 1 min) and monitor `WARNING` empty-batch rates.
4. **Code review checklist:** Require boundary-case tests (`[]`, `0`, `None`) for every division or aggregation function.

## What AI Helped With and What I Verified
- The Antigravity AI agent drafted the empty-list guard, structured logging (`request_id`, `input_size`), `analyze_log.py`, and regression tests.
- I reproduced the real `ZeroDivisionError` first (`docs/reproduction.txt`), verified the test failed before the fix (`1 failed, 1 passed`), and verified `3 passed` plus `analyze_log.py` output (`docs/output.txt`) after the fix.
