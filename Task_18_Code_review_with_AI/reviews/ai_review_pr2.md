# AI Code Review – PR 2 (`pr2_sqlite_export.patch`)

Reviewed `prs/pr2_sqlite_export.patch` and `prs/PR_2_description.md`.

1. **File:** `base_project/storage.py` | **Line:** 9 | **Severity:** Critical
   - **Comment:** Hardcoded secret-looking constant `EXPORT_SIGNING_SECRET = "sk_live_demo_998877665544"` committed directly in source code.
   - **Suggestion:** Remove the literal secret and load it from an environment variable when needed.

2. **File:** `base_project/storage.py` | **Line:** 53 | **Severity:** Critical
   - **Comment:** `export_group_expenses` builds SQL with an f-string (`WHERE group_name = '{group_name}'`), exposing a SQL injection vulnerability.
   - **Suggestion:** Use a parameterised query (`WHERE group_name = ?`, `(group_name,)`).

3. **File:** `base_project/storage.py` | **Line:** 63 | **Severity:** Medium
   - **Comment:** `json.loads(raw_json)` in `import_expenses_json` does not catch `json.JSONDecodeError`, so malformed input crashes the caller.
   - **Suggestion:** Catch `json.JSONDecodeError` and raise a clear `ValueError` or return an error.

4. **File:** `base_project/storage.py` | **Line:** 46 | **Severity:** Medium *(False Alarm on review)*
   - **Comment:** `delete_expense_row` runs `DELETE FROM expenses WHERE id = ?` without checking whether `expense_id` exists or belongs to an authorized user.
   - **Suggestion:** Consider returning affected rowcount or adding an ownership check.

5. **File:** `base_project/storage.py` | **Line:** 6 | **Severity:** Nit
   - **Comment:** `import time` is unused.
   - **Suggestion:** Remove the unused import.
