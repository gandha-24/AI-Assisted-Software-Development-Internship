Done = a 2008-style Python inventory script (`legacy/inventory_report.py`) is modernized step by step into `modern/inventory_report.py` with golden-master and equivalence tests passing.
Result = 15/15 pytest tests pass, `compare_old_new.py` reports `7/7` identical outputs (`0` unexpected diffs), and type-hint coverage rose from `0/7` to `9/9`.

## What this does
- Preserves `legacy/inventory_report.py` untouched alongside 12 golden-master tests (`tests/golden/test_golden_master.py`) and 3 equivalence tests (`tests/test_modern_equivalence.py`).
- Modernizes `modern/inventory_report.py` across small commits: `pathlib.Path`, `with open`, `csv.reader`, `argparse`, `@dataclass`, full type hints, f-strings, `logging`, specific exceptions, no globals, and `Decimal` money math.
- Provides `compare_old_new.py` and `metrics.py` to verify behaviour and measure code quality.

## How to run it
From `Task_24_Legacy_code_modernisation` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python compare_old_new.py
python metrics.py
```

## Metrics Comparison (Real Measured Output)

| Metric | `legacy/inventory_report.py` | `modern/inventory_report.py` |
| :--- | :---: | :---: |
| Lines of code | 187 | 205 |
| Functions | 7 | 9 |
| Longest function (lines) | 72 | 60 |
| Type-hint coverage | 0/7 | 9/9 |
| Total pytest tests passing | 15/15 | 15/15 |

### Before / After Snippet
Before (`legacy/inventory_report.py`):
```python
f = open(filepath, "r")
lines = f.readlines()
f.close()
```
After (`modern/inventory_report.py`):
```python
with path.open("r", encoding="utf-8") as handle:
    return handle.readlines()
```

## Output evidence
Real `pytest -v`, `compare_old_new.py`, and `metrics.py` output is saved in [`docs/output.txt`](./docs/output.txt).

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted the legacy script, golden-master tests, step-by-step `modern/` rewrites, `compare_old_new.py`, and `metrics.py`.
- When I actually ran `compare_old_new.py` after switching to `Decimal`, I discovered that `edge_cases.csv` (`X003`: `3 * 0.335`) already printed `$1.01` in legacy float due to `1.0050000000000001`, so I corrected `BEHAVIOUR_CHANGE_REGISTER.md` to match the real observed output (`7/7` identical).

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Preserve legacy quirks (clamping negative qty to 0, coercing blank SKU to `UNKNOWN`) during modernisation:**
   - *Alternative:* Change validation to reject those rows immediately.
   - *Trade-off:* Preserving quirks keeps `compare_old_new.py` 100% compatible with existing downstream consumers; breaking changes can be scheduled separately.
2. **Use `Decimal` with `ROUND_HALF_UP` for money math:**
   - *Alternative:* Keep binary `float`.
   - *Trade-off:* Eliminates IEEE-754 drift in monetary sums at the cost of slightly more verbose arithmetic.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Writing 12 golden-master tests before touching any legacy code lets you modernize `pathlib`, `csv`, `argparse`, dataclasses, and `Decimal` with confidence.
- Running `compare_old_new.py` caught an assumption I had made about `3 * 0.335` in Python floats—always verify with real runs.
- Removing global state (`LAST_STATS`) by returning `(items, skipped)` makes functions pure and easier to test.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Split `parse_and_build` (60 lines) into smaller helpers (`parse_row`, `calculate_net`) so the longest function drops below 30 lines.

## Checklist
- [x] Golden-master tests (`12`) and equivalence tests (`3`) passing (`15/15`)
- [x] `modern/inventory_report.py` rewritten with `pathlib`, `with`, `csv`, `argparse`, `dataclass`, type hints, f-strings, `logging`, specific exceptions, no globals, `Decimal`
- [x] `compare_old_new.py` reports `0` unexpected differences (`docs/output.txt`)
- [x] `metrics.py` before/after table recorded in `README.md`
- [x] `docs/REFACTOR_LOG.md`, `docs/RISKS.md`, `docs/BEHAVIOUR_CHANGE_REGISTER.md` completed
