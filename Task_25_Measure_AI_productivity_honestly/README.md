Done = an honest, reproducible productivity comparison framework exists with Feature A (AI-written) measured and Feature B (human-written) ready to time.
Result = Feature A passes 7/7 shared cases (34 lines, `radon` max CC 9, `ruff` 0 warnings); Feature B is a stub (`not implemented yet`) awaiting human timing.

## What this does
- Defines an 8-rule contact validator spec (`SPEC.md`) and 7 shared test cases (`tests/shared_cases.json`).
- Implements `feature_a_with_ai.py` and leaves `feature_b_without_ai.py` as a clean stub.
- Provides `tools/stopwatch.py` (`start`, `stop`, `note-bug`) and `tools/measure.py` (runs shared tests, `radon`, `ruff`, and writes `MEASUREMENTS.md`).

## How to run it
From `Task_25_Measure_AI_productivity_honestly` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python tools/measure.py
```

## Output evidence
Real `pytest -v` and `tools/measure.py` output is saved in [`docs/output.txt`](./docs/output.txt) and [`MEASUREMENTS.md`](./MEASUREMENTS.md).

## Human step (exact instructions)
1. Start the timer: `.\.venv\Scripts\python.exe tools\stopwatch.py start`
2. Implement `validate_contacts()` in `feature_b_without_ai.py` by hand (no AI assistance) following `SPEC.md`.
3. Stop the timer: `.\.venv\Scripts\python.exe tools\stopwatch.py stop`
4. Run `.\.venv\Scripts\pytest.exe -v` and log any bugs found with `.\.venv\Scripts\python.exe tools\stopwatch.py note-bug "<description>"`.
5. Run `.\.venv\Scripts\python.exe tools\measure.py` to regenerate `MEASUREMENTS.md`, then add a 4-line conclusion to `REPORT.md`.

## How I used AI
<!-- Draft written from real work; edit in your own words before submitting -->
- The Antigravity AI agent drafted `SPEC.md`, `tests/shared_cases.json`, `feature_a_with_ai.py`, `tools/stopwatch.py`, and `tools/measure.py`.
- I deliberately kept `feature_b_without_ai.py` as a stub so no human timing or hand-written implementation was faked.

## Key decisions
<!-- Draft written from real work; edit in your own words before submitting -->
1. **Shared JSON test cases (`tests/shared_cases.json`) instead of separate test suites:**
   - *Alternative:* Write separate tests for A and B.
   - *Trade-off:* Running the exact same cases against both implementations guarantees an apples-to-apples correctness check.
2. **Use `radon` and `ruff` in `tools/measure.py`:**
   - *Alternative:* Count lines of code only.
   - *Trade-off:* Cyclomatic complexity (`9` on Feature A) and lint counts catch dense branching that line counts miss.

## What I learned
<!-- Draft written from real work; edit in your own words before submitting -->
- Automated measurement scripts (`tools/measure.py`) prevent hand-edited or guessed metrics in `MEASUREMENTS.md`.
- Feature A passed 7/7 tests in 34 lines, but `radon` still flagged complexity `9` because of chained `elif` checks.
- Honest productivity measurement must separate AI generation from human review and account for learning effects between Feature A and Feature B.

## One thing I would do differently next time
<!-- Draft written from real work; edit in your own words before submitting -->
Have a second person implement Feature B first (blind to Feature A) to eliminate the ordering/learning bias.

## Checklist
- [x] `SPEC.md` (8 rules) and `tests/shared_cases.json` (7 cases) created
- [x] `feature_a_with_ai.py` implemented and passing 7/7 shared tests
- [x] `tools/stopwatch.py` and `tools/measure.py` working (`MEASUREMENTS.md`, `docs/output.txt`)
- [ ] `feature_b_without_ai.py` implemented and timed by hand — **PENDING (needs human)**
- [ ] `REPORT.md` final 4-line comparison conclusion added — **PENDING (needs human)**
