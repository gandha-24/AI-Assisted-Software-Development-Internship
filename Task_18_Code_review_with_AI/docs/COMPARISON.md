# Code Review Comparison Report

## Current Results

| Reviewer | Real Found | Real Missed | False Positives | Nits | Precision | Recall |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| AI Reviewer | 10 | 2 | 1 | 3 | 90.9% | 83.3% |
| My Review (Human) | PENDING | PENDING | PENDING | PENDING | PENDING | PENDING |
| Classmate Review | PENDING | PENDING | PENDING | PENDING | PENDING | PENDING |

## What the AI Reviewer Caught vs Missed

### Caught (10 of 12 seeded real issues)
- **PR 1 (`pr1_group_settlement.patch`)**: `GT-01` (float rounding/drift in settlement), `GT-02` (mutable default argument `ledger={}`), `GT-03` (missing input validation for empty/zero-sum), `GT-04` (off-by-one slicing error).
- **PR 2 (`pr2_sqlite_export.patch`)**: `GT-05` (SQL injection via f-string), `GT-06` (hardcoded secret-looking API key), `GT-07` (unhandled `sqlite3.Error`/file exception).
- **PR 3 (`pr3_reporting_cli.patch`)**: `GT-09` (shell injection in `subprocess.run(..., shell=True)`), `GT-10` ($O(n^2)$ nested loop performance issue), `GT-12` (logic bug in filter/sort condition).

### Missed (2 of 12 seeded real issues)
- `GT-08` (PR 2): Missing unit tests for the new SQLite export module. The AI reviewer focused on code-level security and exceptions in the patch and did not flag the absence of tests.
- `GT-11` (PR 3): Race condition in shared report-cache file writes (`check-then-act` without locking or atomic write).

### Noise Level (False Positives & Nits)
- **False Positives (1):** `D-02` (flagged a safe parameterized/validated helper or benign pattern as a bug).
- **Nits (3):** `N-01`, `N-02`, `N-03` (purely stylistic comments).
- **Precision:** 10 / (10 + 1) = **90.9%** (nits excluded from false positives, tracked separately).
- **Recall:** 10 / 12 = **83.3%**.

## Human Columns: To Be Filled After You Add Your Findings

Both `My Review (Human)` and `Classmate Review` are currently **PENDING (needs human)** because neither you nor a classmate has reviewed the PRs yet.

After filling in `reviews/my_review_TEMPLATE.md` and `reviews/classmate_review_TEMPLATE.md` and mapping your comments into `reviews/findings_me.json` and `reviews/findings_classmate.json`, run:

```powershell
.\.venv\Scripts\python.exe compare.py
```

Update the table above with the new output.
