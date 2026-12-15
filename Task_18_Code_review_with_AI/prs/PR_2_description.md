# PR 2 – Add SQLite Group Export and JSON Import

## Summary
- Added `export_group_expenses(conn, group_name)` to fetch all expenses for a group.
- Added `import_expenses_json(raw_json)` to parse exported JSON payloads.
- Added an export signing constant for future signed exports.

## Files Changed
- `base_project/storage.py`
