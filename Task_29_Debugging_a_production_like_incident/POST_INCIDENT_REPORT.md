# Post-Incident Report

## Summary
`average_order_value([])` raised `ZeroDivisionError: float division by zero` when given an empty order list.

## Timeline
- `09:12:03` — `Calculating average for 0 orders` logged, followed by `ZeroDivisionError` at `app.py` line 16.
- `09:13:00` — Alert triggered for elevated 5xx rate; `09:15:10` — acknowledged.
- Resolution timestamp: TODO (fill after you fix and verify).

## Root cause
`average_order_value()` divides `total / len(orders)` without guarding `len(orders) == 0`.

## Fix
TODO (fill after you do it: guard empty list and return `0.0` or raise `ValueError`).

## Prevention
TODO (fill after you do it: add unit test for empty list).

## What AI helped with
TODO (fill after you do it).
