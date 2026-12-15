# Pull Request: Add Priority Levels and Case-Insensitive Search (`feature/search-and-priority`)

## Summary

Adds task priority support (`low`, `medium`, `high`) to `add` and `list`, validates priority values, and introduces a `search` subcommand for case-insensitive title keyword matching inside `todo_cli`.

## What Changed

- `todo_cli/cli.py`:
  - Added `--priority` option (default `medium`) to `add` and `--priority` filter to `list`.
  - Added `validate_priority()` enforcing `low`, `medium`, or `high` (raising `ValueError` otherwise).
  - Added `search_todos()` and the `search <query>` subcommand (rejecting blank queries).
- `tests/test_todo.py`:
  - Added 3 new tests covering priority filtering, invalid priority rejection, case-insensitive search, no-match output, and empty search query handling (7 total tests).
- `README.md`:
  - Documented `--priority` and `search` PowerShell usage examples.

## How to Test

From inside the repository root in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
pytest -v
python -m todo_cli.cli add "Study Git branching" --priority high
python -m todo_cli.cli list --priority high
python -m todo_cli.cli search "branching"
```

## Risks

- Existing `todos.json` items created prior to this branch do not have a `"priority"` key; mitigated by defaulting `item.get("priority", "medium")` in `list_todos()` and `format_todos()`.

## Screenshots / Output

- Verified test execution (`7 passed`) and CLI output saved in [`docs/output.txt`](./docs/output.txt).

## AI-Use Disclosure

- AI assisted in drafting the initial `--priority` argument wiring, test skeletons, and raw commit/PR summaries.
- I manually checked backwards compatibility for older JSON records without a `"priority"` field, verified all 7 `pytest` tests before every commit, and corrected inaccurate AI claims in commit messages and this PR description.

## Checklist

- [x] Code read line by line and understood
- [x] All 7 `pytest` tests pass locally
- [x] No secrets, credentials, or personal data included
- [x] `README.md` updated with verified commands

---

## AI Draft vs. Final Comparison

| Section | AI Draft Claimed | Corrected in Final PR |
| :--- | :--- | :--- |
| **Summary** | Claimed tasks are now "sorted by priority and saved in SQLite" | Clarified that `list` *filters* by priority (no sorting) and storage remains `todos.json` |
| **Search** | Described "fuzzy regex search across descriptions and tags" | Corrected to exact case-insensitive substring match on task `title` only |
| **Test Commands** | Used Linux `python3 -m unittest` | Replaced with exact Windows PowerShell `pytest -v` and `python -m todo_cli.cli ...` commands actually run |
| **Risks** | Wrote "No risks at all" | Added real backward-compatibility risk for legacy JSON items missing `"priority"` |
