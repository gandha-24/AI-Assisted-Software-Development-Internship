# Refactor Log — Task 24

| Step | Commit | What Changed | Tests Result |
| :--- | :--- | :--- | :--- |
| Baseline | `abfb4e8` | Locked legacy behaviour with 12 golden-master tests | `12 passed` |
| Step 1 | `477175f` | Replaced `os.path`, `open/close`, `split(",")`, `sys.argv` loop with `pathlib`, `with`, `csv.reader`, `argparse` | `15 passed` |
| Step 2 | `537f0f0` | Added `InventoryItem` & `CategorySummary` dataclasses, type hints (`9/9`), f-strings, `logging`, specific exceptions, removed global `LAST_STATS` | `15 passed` |
| Step 3 | `0fe2c6d` | Switched money math to `Decimal` + `ROUND_HALF_UP` | `15 passed` |
