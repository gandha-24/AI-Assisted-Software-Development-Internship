# Legacy Code Analysis — `legacy/inventory_report.py`

## Old Idioms & Anti-Patterns Found
1. **Manual file handling without `with`:** `open(filepath, "r")` + `f.close()` leaks file descriptors on read error.
2. **`os.path.exists()` instead of `pathlib.Path`:** Legacy string path checks.
3. **Manual CSV splitting (`raw.split(",")`):** Breaks on quoted fields containing commas.
4. **Bare `except:`:** Swallows all exceptions silently (`KeyboardInterrupt`, `ValueError`, etc.) and increments `skipped`.
5. **Global mutable state (`LAST_STATS`):** `parse_and_build` mutates a module-level dict.
6. **Binary `float` money arithmetic (`qty * price * ...`):** Subject to IEEE-754 representation drift (`0.335 * 3`).
7. **`%`-string formatting & manual `sys.argv` `while` loop:** Fragile CLI parsing and old formatting.
8. **No type hints, no dataclasses, no `logging`.**

## Known Quirks Locked In by Golden Master Tests
- Blank SKU (`""`) is rewritten to `"UNKNOWN"` instead of rejected (`# KNOWN QUIRK`).
- Negative quantity (`-2`) is clamped to `0` (`# KNOWN QUIRK`).
- Duplicate SKUs overwrite the earlier row in-place (`# KNOWN QUIRK`).
- Missing file returns `"NO DATA FOUND: <path>"` with exit code `0` (`# KNOWN QUIRK`).
