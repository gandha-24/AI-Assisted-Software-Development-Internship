Done means `SPEC.md` drove the "Habit Tracker API" Flask + SQLite implementation, all 22 acceptance-criteria conformance tests ran against it, every spec mismatch was logged and fixed in its own commit, and all 22 tests pass on a fresh clone.

## What this does

The Habit Tracker API provides `POST /habits`, `GET /habits`, `GET /habits/<id>`, `POST /habits/<id>/checkins`, and `DELETE /habits/<id>` backed by SQLite (`habits` and `checkins` tables with cascade delete and streak calculation).

## How to run it

From the repository root in Windows PowerShell (after cloning):

```powershell
cd Task_14_Spec_driven_development
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python run.py
```

Test creating and viewing a habit in a second PowerShell window:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:5000/habits" -Method Post -ContentType "application/json" -Body '{"name":"Read 20 pages"}'
Invoke-RestMethod -Uri "http://127.0.0.1:5000/habits" -Method Get
```

## Output evidence

- **Initial conformance run (5 failed, 17 passed):** [`docs/first_run_output.txt`](./docs/first_run_output.txt)
- **Final conformance run (22 passed):** [`docs/output.txt`](./docs/output.txt)
- **Mismatch & clarification log:** [`docs/SPEC_MISMATCHES.md`](./docs/SPEC_MISMATCHES.md)

## Traceability Table (User Story -> Acceptance Criteria -> Test)

| User Story | Acceptance Criteria | Conformance Tests (`tests/test_spec_conformance.py`) |
| :--- | :--- | :--- |
| **US-01** Create habit | `AC-01`, `AC-02`, `AC-03` | `test_ac_01_create_habit_success`, `test_ac_02_create_habit_trims_whitespace`, `test_ac_03_create_habit_boundary_lengths_1_and_50` |
| **US-02** List habits | `AC-08` | `test_ac_08_list_habits_returns_list_and_count` |
| **US-03** Habit detail & streak | `AC-09`, `AC-10`, `AC-17`, `AC-18`, `AC-19` | `test_ac_09_...`, `test_ac_10_...`, `test_ac_17_...`, `test_ac_18_...`, `test_ac_19_...` |
| **US-04** Log check-in | `AC-11`, `AC-12` | `test_ac_11_checkin_with_date_returns_201`, `test_ac_12_checkin_without_date_defaults_to_today` |
| **US-05** Validation & errors | `AC-04`, `AC-05`, `AC-06`, `AC-07`, `AC-13`, `AC-14`, `AC-15`, `AC-16`, `AC-22` | `test_ac_04_...` to `test_ac_07_...`, `test_ac_13_...` to `test_ac_16_...`, `test_ac_22_...` |
| **US-06** Delete habit | `AC-20`, `AC-21` | `test_ac_20_delete_habit_cascades_checkins`, `test_ac_21_delete_nonexistent_habit_returns_404_with_code` |

## How I used AI

- The AI agent in **Antigravity** drafted `SPEC.md`, the initial Flask + SQLite implementation (`app/db.py`, `app/models.py`, `app/app.py`), and the 22 AC-derived tests in `tests/test_spec_conformance.py`.
- I kept `SPEC.md` locked while implementing, ran the AC tests first to uncover 5 real spec mismatches (case-sensitive duplicates, unpadded `2026-1-5` dates, yesterday-streak reset, and missing `"code"` on `DELETE` 404), clarified `SPEC.md` in its own commit, and fixed each mismatch in a separate commit.

## Key decisions

- Enforced `PRAGMA foreign_keys = ON` on every SQLite connection so `ON DELETE CASCADE` actually removes check-ins when a habit is deleted.
- Used a strict regex `^\d{4}-\d{2}-\d{2}$` before `datetime.strptime` because Python's `strptime` accepts unpadded single-digit months/days.
- Checked `LOWER(name) = LOWER(?)` in `create_habit` instead of relying on SQLite's default binary `UNIQUE` constraint.

## What I learned

<!-- Edit in your own words before submitting -->

- Implementing directly from a spec without tests yet still produces subtle bugs—writing AC tests afterward caught 5 real mismatches immediately.
- SQLite `TEXT UNIQUE` is case-sensitive by default, so `"Read"` and `"read"` will both insert unless checked explicitly.
- Python's `datetime.strptime("%Y-%m-%d")` accepts `"2026-1-5"`, so enforcing strict `YYYY-MM-DD` requires checking string length/format too.
- Streak logic has an easy-to-miss edge case: before today's check-in happens, a user who checked in yesterday still has an active streak.
- Keeping a Spec Change Log makes requirement clarifications visible instead of silently changing expectations.

## One thing I would do differently next time

Specify exact zero-padding and empty-request-body behaviour in the initial `SPEC.md` before starting implementation.

## Done Checklist

- [x] [`SPEC.md`](./SPEC.md) written and committed before code (with 6 user stories, data model, API, limits, and 22 ACs)
- [x] Implementation built in small commits before writing conformance tests
- [x] [`tests/test_spec_conformance.py`](./tests/test_spec_conformance.py) has 1 test per AC (`AC-01`–`AC-22`)
- [x] First run saved to [`docs/first_run_output.txt`](./docs/first_run_output.txt) (5 real failures)
- [x] [`docs/SPEC_MISMATCHES.md`](./docs/SPEC_MISMATCHES.md) documents every mismatch and spec clarification
- [x] All 22 tests pass in [`docs/output.txt`](./docs/output.txt) and on a fresh clone
