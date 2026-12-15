# Spec Mismatches & Clarifications Log – Task 14

## Mismatches Found on First Conformance Run (`docs/first_run_output.txt`)

On the initial run of `tests/test_spec_conformance.py`, **5 of 22 tests failed** (`AC-06`, `AC-14`, `AC-18`, `AC-21`, `AC-22`). Each real mismatch and its fix commit are listed below:

| AC ID | What the Spec Says | What the Code Actually Did | Root Cause | Fix Commit |
| :--- | :--- | :--- | :--- | :--- |
| `AC-06` | Duplicate habit names are rejected case-insensitively (`"Read"` vs `"  read  "`) with `409 DUPLICATE_HABIT` | Allowed `"  read  "` and returned `201 Created` | SQLite `name TEXT UNIQUE` uses case-sensitive binary collation by default | `5f017ad` (`Task 14: Enforce case-insensitive duplicate habit check`) |
| `AC-14` | Check-in dates must strictly match `YYYY-MM-DD` (4-digit year, 2-digit month, 2-digit day) | Accepted `"2026-1-5"` and returned `201 Created` | `datetime.strptime(raw_date, "%Y-%m-%d")` accepts single-digit month/day in Python | `4414bac` (`Task 14: Require strict 10-char YYYY-MM-DD check-in dates`) |
| `AC-18` | `current_streak` keeps yesterday's streak alive if today has not yet been checked in | Returned `0` instead of `2` when checked in for the last 2 days ending yesterday | `calculate_streak()` always started counting from `today` instead of checking `yesterday` as a fallback | `4feba25` (`Task 14: Keep yesterday streak alive before today's check-in`) |
| `AC-21`, `AC-22` | `DELETE /habits/<id>` on a missing ID returns `404` with both `"error"` and `"code": "HABIT_NOT_FOUND"` | Returned `{"error": "Habit not found."}` without `"code"` (`KeyError: 'code'`) | Forgot `"code": "HABIT_NOT_FOUND"` in `delete_habit()` 404 payload | `81e0222` (`Task 14: Include error code in DELETE /habits/<id> 404 response`) |

---

## Places Where `SPEC.md` Needed Clarification

| Section | Ambiguity in Initial `SPEC.md` | Clarification Recorded in `SPEC.md` (`142599c`) |
| :--- | :--- | :--- |
| `POST /habits/<id>/checkins` | Did not specify whether an empty body (no `Content-Type`) is valid or must return `400 INVALID_JSON` | Clarified that an empty body or `{}` defaults `date` to today, while non-empty non-JSON text returns `400 INVALID_JSON` |
| Validation (`YYYY-MM-DD`) | Stated `YYYY-MM-DD` without noting zero-padding for single-digit months/days | Explicitly specified strict 10-character `^\d{4}-\d{2}-\d{2}$` format |
