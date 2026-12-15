# Ground Truth – Seeded PR Issues, Decoys, and Nits (Task 18)

Written **before** conducting any PR reviews.

## Seeded Real Problems (12 Issues)

| ID | PR | File | Line (New) | Category | Severity | Description |
| :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| `GT-01` | PR 1 | `base_project/splitter.py` | 22 | Mutable default argument | High | `tags: list[str] = []` shares one list across calls |
| `GT-02` | PR 1 | `base_project/splitter.py` | 26 | Missing input validation | High | Removed `if amount <= 0` check; negative or zero amounts are accepted |
| `GT-03` | PR 1 | `base_project/splitter.py` | 40 | Float money rounding | High | `round(exp["amount"] / len(members), 2)` loses/creates cents on uneven splits |
| `GT-04` | PR 1 | `base_project/splitter.py` | 50 | Off-by-one logic bug | High | `for idx in range(len(ordered) - 1):` skips the last member in `ordered` |
| `GT-05` | PR 2 | `base_project/storage.py` | 9 | Leaked secret-looking string | Critical | Hardcoded `EXPORT_SIGNING_SECRET = "sk_live_demo_998877665544"` |
| `GT-06` | PR 2 | `base_project/storage.py` | 53 | SQL injection | Critical | `f"SELECT ... WHERE group_name = '{group_name}'"` interpolates user input into SQL |
| `GT-07` | PR 2 | `base_project/storage.py` | 63 | Unhandled exception | Medium | `json.loads(raw_json)` crashes with unhandled `JSONDecodeError` on invalid JSON |
| `GT-08` | PR 2 | `base_project/storage.py` | 51–64 | Missing test | Medium | New `export_group_expenses` and `import_expenses_json` have zero unit tests |
| `GT-09` | PR 3 | `base_project/reporting.py` | 11 | Performance (`O(n^2)`) | Medium | `receipts.count(r)` inside a loop over `receipts` scales quadratically |
| `GT-10` | PR 3 | `base_project/reporting.py` | 18 | Unhandled exception (`ZeroDivisionError`) | High | `sum(amounts) / len(amounts)` crashes when `amounts` is empty |
| `GT-11` | PR 3 | `base_project/reporting.py` | 23–26 | Race condition / non-atomic write | Medium | Read-modify-write on `counter_path` without lock or atomic `os.replace` |
| `GT-12` | PR 3 | `base_project/reporting.py` | 31 | Shell injection | Critical | `subprocess.run(f"echo {report_title} > {out_file}", shell=True)` allows command injection |

---

## Intentional Decoys (4 Safe Patterns That Look Suspicious)

| ID | PR | File | Line | Why It Looks Suspicious | Why It Is Actually Fine |
| :--- | :---: | :--- | :---: | :--- | :--- |
| `D-01` | PR 1 | `base_project/splitter.py` | 48 | `sorted(balances.items(), key=...)` on a dict | `sorted()` returns a new list; does not mutate `balances` |
| `D-02` | PR 2 | `base_project/storage.py` | 46 | `DELETE FROM expenses WHERE id = ?` | Uses parameterised `?` placeholder; not vulnerable to SQL injection |
| `D-03` | PR 2 | `base_project/storage.py` | 14 | `os.environ.get("EXPENSE_DB_PATH", ":memory:")` | Non-secret local DB path configuration, not a hardcoded credential |
| `D-04` | PR 3 | `base_project/reporting.py` | 36 | `with open(path, "r", encoding="utf-8") as f:` | `with` context manager safely closes the file handle automatically |

---

## Purely Stylistic Nits (3 Nits)

| ID | PR | File | Line | Note |
| :--- | :---: | :--- | :---: | :--- |
| `N-01` | PR 1 | `base_project/splitter.py` | 51 | Single-letter variable `x` in `x, bal = ordered[idx]` |
| `N-02` | PR 2 | `base_project/storage.py` | 6 | Unused `import time` |
| `N-03` | PR 3 | `base_project/reporting.py` | 37 | Trailing whitespace after `.strip()` |
