Done means `messy_orders.py` is refactored from a monolithic function into small, clean, typed helper functions through small commits with all 12 characterization tests passing unchanged after every step.

## What this does

`messy_orders.py` parses newline-separated order lines (`Customer,Product,Quantity,UnitPrice,Tier`), validates fields, applies tier/bulk discounts and 8% sales tax, prints skipped-line warnings and summary counts, and returns a formatted text order report.

> **Folder Naming Note:** Followed the existing `Task 3`–`Task 7` folder convention in the repository root (`Task 8`).

## How to run it

From a fresh clone in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python messy_orders.py
```

## Screenshot

Real terminal output from running `pytest -v` and `python messy_orders.py` is saved in [`docs/output.txt`](./docs/output.txt).

## Prompt I would use

```text
I have a 150-line Python script (`messy_orders.py`) containing one giant `process(data)` function, and a passing `pytest` characterization suite in `tests/test_characterization.py`.

Refactor ONLY `messy_orders.py` to extract `parse_line()` and `validate_order()` while keeping `process(data)` behaviour, printed messages, and report formatting 100% identical.

Constraints:
- Do not modify `tests/test_characterization.py`.
- Keep all existing validation order and edge cases (empty input, malformed lines, negative quantities).
- Add Python 3 type hints and short docstrings to the extracted functions.
- After the change, explain which lines moved and confirm `pytest -v` still passes.
```

## How I used AI

- AI drafted the initial messy baseline script, the characterization test structure, and each incremental refactoring step (`parse_line`, `validate_order`, `calculate_discount`, `calculate_tax`, `format_report`).
- I verified every step personally by running `pytest -v` before every commit without editing `tests/test_characterization.py`, checking that validation order, stdout messages, and `GOLD`/`SILVER`/bulk discount precedence remained unchanged, and logging each step in [`REFACTOR_LOG.md`](./REFACTOR_LOG.md).

## What I learned

<!-- Edit in your own words before submitting -->

- Writing characterization tests before touching messy code gives immediate confidence that small refactors did not silently change behaviour.
- Extracting pure helpers like `calculate_discount` and `calculate_tax` makes business rules easy to read and verify in isolation.
- Keeping validation order identical matters because a line with both a bad quantity and a bad price must still report the original first error.
- Unifying duplicated `SKIP:` print statements into one error-handling block shrinks the main loop without altering stdout output.
- Small, single-purpose commits make it easy to revert a single mistake if a test suddenly breaks.
- Real-world AI refactoring prompts work best when you forbid modifying the test file so the AI cannot "fix" tests to hide regressions.

## Done Checklist

- [x] `messy_orders.py` started as a ~150-line monolithic `process(data)` script
- [x] `tests/test_characterization.py` locks in 12 behaviour cases and was never edited during refactoring
- [x] Refactored in 6+ small commits with `pytest` passing before each commit
- [x] [`REFACTOR_LOG.md`](./REFACTOR_LOG.md) documents every step, test count, and AI risk checked
- [x] Output captured in [`docs/output.txt`](./docs/output.txt)
- [x] Fresh-clone setup and test verification passed
