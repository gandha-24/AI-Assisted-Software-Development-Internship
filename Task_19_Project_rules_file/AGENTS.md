# AGENTS.md — Note Keeper Project Rules

## Overview
Small Python CLI note-keeper (`sample_project/`) and compliance experiment.

## Stack & Versions
- Python 3.11+
- `pytest >= 8.0`
- Standard library only for runtime (`pathlib`, `json`, `logging`, `argparse`, `dataclasses`)

## Exact Commands (PowerShell)
- Install: `pip install -r requirements.txt`
- Test: `pytest -v`
- Lint / Compliance check: `python check_compliance.py sample_project`
- Run CLI: `python -m sample_project.cli list`

## Folder Structure
- `sample_project/` — library (`notes.py`) and CLI (`cli.py`)
- `sample_project/tests/` — pytest unit tests (`test_*.py`)
- `experiment/` — Run A (`without_rules/`) vs Run B (`with_rules/`) and `diffs/`
- `docs/` — experiment notes, compliance results, manual guide, `output.txt`

## Coding Style
1. **Type hints:** Every function and method must have parameter and return type annotations.
2. **Docstrings:** Use Google-style docstrings (`Args:`, `Returns:`, `Raises:`) on every module, class, and function.
3. **Logging:** Use `logging` (`logger = logging.getLogger(__name__)`); do NOT use `print()` in library code.
4. **Paths:** Use `pathlib.Path`, never `os.path`.
5. **Exceptions:** Never use bare `except:`; catch specific exceptions.
6. **Function length:** Keep functions concise (<= 40 lines).

## Testing Rules
- Every new function must have at least one unit test in a matching `test_<module>.py` file.
- Name test functions `test_<behavior>_<condition>`.

## Security Rules
- Never hardcode secrets, API keys, tokens, or passwords in source files.
- Always use parameterised queries if SQL is introduced.
- Validate all external/user inputs (e.g., reject empty strings, invalid IDs) and raise `ValueError`.

## Git Rules
- Make small, focused commits with imperative messages prefixed by task number (e.g. `Task 19: Add ...`).

## NEVER
- Never commit `.env` or secret files.
- Never use `eval()` or `exec()`.
- Never add a third-party dependency without documenting why in `README.md`.
- Never edit existing tests just to make them pass.
- Never disable lint or compliance checks.
