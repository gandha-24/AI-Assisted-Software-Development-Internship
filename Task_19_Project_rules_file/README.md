Done = a project rules file (AGENTS.md) exists with stack, commands, style and never-do rules, and the effect on the agent's output is measured.
Result = `AGENTS.md` (52 lines) and `check_compliance.py` were built and verified; simulated Run A scored 2/8–3/8 while rule-guided Run B scored 8/8 across all 3 modules (11/11 pytest tests passing).

## What this does
- Provides a sample note-keeper CLI (`sample_project/`) and a concise project rules file (`AGENTS.md`, linked from `CLAUDE.md`).
- Implements `check_compliance.py` (using Python `ast` + regex) to score modules against 8 mechanical rules: type hints, docstrings, no `print()`, no bare `except:`, no `eval`/`exec`, no hardcoded secrets, `pathlib` usage, and matching `test_*.py` files.
- Compares three identical features (`tags`, `exporter`, `search`) generated without rules (`experiment/without_rules/`) vs with rules (`experiment/with_rules/`), with real diffs in `experiment/diffs/`.

## How to run it
From `Task_19_Project_rules_file` in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python check_compliance.py experiment/without_rules
python check_compliance.py experiment/with_rules
```

## Output evidence
Raw `pytest -v` and `check_compliance.py` output is saved in [`docs/output.txt`](./docs/output.txt) and summarized in [`docs/compliance_results.md`](./docs/compliance_results.md).

## Rule-to-Effect Table

| Rule in `AGENTS.md` | What changed in Run B vs Run A | Confirmed by `check_compliance.py`? |
| :--- | :--- | :--- |
| Type hints on all functions | Every parameter and return type annotated in Run B; none in Run A | Yes (`FAIL` -> `PASS`) |
| Google-style docstrings | Module + function docstrings added in Run B; absent in Run A | Yes (`FAIL` -> `PASS`) |
| Use `logging`, not `print()` | Run B uses `logger.info`/`warning`; Run A uses `print()` | Yes (`FAIL` -> `PASS`) |
| Use `pathlib.Path`, not `os.path` | Run B uses `Path.exists()`/`read_text()`; Run A uses `os.path.exists()` | Yes (`FAIL` -> `PASS`) |
| No bare `except:` | Run A `tags.py` used bare `except:`; Run B avoids it | Yes (`FAIL` -> `PASS` on `tags.py`) |
| Every new function needs a test | Run B includes `test_tags.py`, `test_exporter.py`, `test_search.py` | Yes (`FAIL` -> `PASS`) |
| Never use `eval()`/`exec()` & no secrets | Both Run A and Run B already avoided `eval`/`exec` and hardcoded secrets | Yes (unchanged: `PASS` in both) |

## How I used AI
- The Antigravity AI agent drafted `sample_project/`, `AGENTS.md`, `check_compliance.py`, and both Run A and Run B feature implementations.
- Because both runs came from the same agent, Run A is explicitly documented as a simulated baseline in `docs/EXPERIMENT.md`, and `docs/MANUAL_EXPERIMENT.md` provides steps for a true two-workspace manual control.
- I ran `pytest -v` and `check_compliance.py` directly on all folders and verified `sample_project/cli.py` honestly scored 7/8 because it lacks a dedicated `test_cli.py`.

## Key decisions
1. **Use Python `ast` in `check_compliance.py` instead of regex-only checks:**
   - *Alternative:* Match `def ` and `:` with regular expressions.
   - *Trade-off:* `ast` reliably distinguishes bare `except:`, `print()` calls, and missing return annotations without false positives in comments or strings.
2. **Require matching `test_<module>.py` filenames per module:**
   - *Alternative:* Check only that at least one test file exists in the folder.
   - *Trade-off:* Enforces 1:1 module-to-test traceability (which immediately caught `sample_project/cli.py` missing `test_cli.py`).

## What I learned
<!-- Edit in your own words before submitting -->
- Writing `AGENTS.md` under 120 lines forces rules to be concrete and testable rather than vague advice.
- Mechanical checks via `ast` catch style drift immediately, whereas security rules like "no `eval()`" didn't change output because the baseline already avoided them.
- Having the same agent simulate "without rules" is useful for demonstrating diffs, but a true control requires two separate chats with `AGENTS.md` at the workspace root.
- `sample_project/cli.py` scored 7/8 on the checker because I only wrote `test_notes.py` initially—proof that automated checkers catch gaps humans overlook.
- Subfolder `AGENTS.md` files may not be auto-loaded by IDEs unless placed at the workspace root.

## One thing I would do differently next time
Add a `test_cli.py` for `sample_project/cli.py` from the start and run `check_compliance.py` as part of every commit check.

## Checklist
- [x] `sample_project/` note-keeper CLI with pytest (`3 passed`)
- [x] `AGENTS.md` (< 120 lines) and `CLAUDE.md` pointer
- [x] `check_compliance.py` and `tests/test_compliance.py`
- [x] Run A (`experiment/without_rules/`) vs Run B (`experiment/with_rules/`) + `experiment/diffs/`
- [x] `docs/EXPERIMENT.md`, `docs/compliance_results.md`, `docs/output.txt`
- [ ] True two-workspace manual control (`docs/MANUAL_EXPERIMENT.md`) — **PENDING (needs human)**
- [x] Fresh-clone verification passed
