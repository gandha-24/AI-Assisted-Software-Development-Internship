# AI Code Review – PR 3 (`pr3_reporting_cli.patch`)

Reviewed `prs/pr3_reporting_cli.patch` and `prs/PR_3_description.md`.

1. **File:** `base_project/reporting.py` | **Line:** 11 | **Severity:** Medium
   - **Comment:** `receipts.count(r)` inside a `for` loop creates `O(n^2)` time complexity on large receipt lists.
   - **Suggestion:** Use `collections.Counter` or a `set` tracking first-seen duplicates in `O(n)`.

2. **File:** `base_project/reporting.py` | **Line:** 18 | **Severity:** High
   - **Comment:** `sum(amounts) / len(amounts)` raises `ZeroDivisionError` when `amounts` is empty.
   - **Suggestion:** Guard `if not amounts: raise ValueError(...)` or return `0.0`.

3. **File:** `base_project/reporting.py` | **Line:** 31 | **Severity:** Critical
   - **Comment:** `subprocess.run(f"echo {report_title} > {out_file}", shell=True)` allows OS command injection if `report_title` or `out_file` contains shell metacharacters.
   - **Suggestion:** Write directly with `Path(out_file).write_text(report_title, encoding="utf-8")` instead of invoking a shell.

4. **File:** `base_project/reporting.py` | **Line:** 37 | **Severity:** Nit
   - **Comment:** Trailing whitespace at the end of `return f.read().strip()`.
   - **Suggestion:** Strip trailing spaces on line 37.
