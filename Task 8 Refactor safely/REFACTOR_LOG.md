# Refactor Log – Task 8

| Commit Message | What Changed | Tests Result | AI-Style Risk Checked |
| :--- | :--- | :--- | :--- |
| `Add messy order processing script` | Created initial 150-line monolithic `process(data)` in `messy_orders.py` | Manual run passed (`3` valid orders, `1` skipped) | Baseline script created before tests |
| `Add characterization tests for existing behaviour` | Added 12 pytest tests in `tests/test_characterization.py` | 12/12 passed | Locked down stdout `print` messages, error strings, discounts, and tax |
| `Replace magic numbers with named constants` | Extracted `EXPECTED_FIELD_COUNT`, `GOLD_DISCOUNT_RATE`, `SILVER_DISCOUNT_RATE`, `BULK_DISCOUNT_THRESHOLD`, `BULK_DISCOUNT_RATE`, `TAX_RATE` | 12/12 passed | Checked floating-point constants matched original literals (`0.15`, `0.10`, `100.0`, `0.05`, `0.08`) |
| `Extract parse_line helper function` | Moved CSV splitting and field trimming into `parse_line(line, line_number)` | 12/12 passed | Checked off-by-one line numbering on blank lines and malformed rows |
| `Extract validate_order helper function` | Moved empty-field, integer quantity, and float price checks into `validate_order` | 12/12 passed | Checked validation error order (customer/product before quantity before price) stayed identical |
| `Extract calculate_discount and calculate_tax functions` | Extracted pure `calculate_discount` and `calculate_tax` helpers | 12/12 passed | Checked `GOLD`/`SILVER` priority over bulk threshold `>= 100.0` |
| `Extract format_report and remove duplicated error logging` | Extracted `format_order_line` and `format_report`; unified repeated `SKIP:` + `errors.append(...)` branch | 12/12 passed | Checked exact report formatting, `$` decimals, and stdout ordering |
| `Rename variables and add type hints and docstrings` | Replaced single-letter variables (`ls`, `r`, `p`, `q`, `u`, `s`, `d`, `t`, `f`) with clear names and added Python type hints + docstrings | 12/12 passed | Checked no signature change to `process(data)` and `None`/empty input edge cases preserved |
