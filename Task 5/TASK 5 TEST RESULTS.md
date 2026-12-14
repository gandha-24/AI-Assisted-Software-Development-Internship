# Task 5 – Unit Test & Mutation Test Results

All tests below were executed on **Python 3.11.9** inside `Task 5/` using `python -m unittest -v`.

---

## 1. Original Test Run Results (Normal Execution)

**Command run:** `python -m unittest -v`
**Summary:** `Ran 14 tests in 0.001s` — **OK** (14 passed, 0 failed)

### AI-Generated Tests (`TestCalculateAverageAIGenerated`)

| Test Name | Input | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| `test_normal_positive_marks` | `[80, 90, 100]` | `90.0` | `90.0` (`ok`) | Pass |
| `test_single_mark` | `[75]` | `75.0` | `75.0` (`ok`) | Pass |
| `test_decimal_values` | `[85.5, 90.25, 74.25]` | `~83.3333333` (6 places) | `83.33333333333333` (`ok`) | Pass |
| `test_zero_values` | `[0, 0, 0]` | `0.0` | `0.0` (`ok`) | Pass |
| `test_negative_numeric_values` | `[-10, -20, 0]` | `-10.0` | `-10.0` (`ok`) | Pass |
| `test_empty_list_raises_value_error` | `[]` | Raises `ValueError` | Raised `ValueError` (`ok`) | Pass |
| `test_invalid_string_element_raises_type_error` | `[80, "90"]` | Raises `TypeError` | Raised `TypeError` (`ok`) | Pass |
| `test_boolean_element_raises_type_error` | `[True, 90]` | Raises `TypeError` | Raised `TypeError` (`ok`) | Pass |

### Additional Edge-Case Tests (`TestCalculateAverageAddedEdgeCases`)

| Test Name | Input | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| `test_decimal_floating_point_precision` | `[0.1, 0.2, 0.3]` | `~0.2` (7 places) | `0.20000000000000004` (`ok`) | Pass |
| `test_false_boolean_mixed_in_list_raises_type_error` | `[85, False, 95]` | Raises `TypeError` | Raised `TypeError` (`ok`) | Pass |
| `test_none_element_raises_type_error` | `[80, None, 90]` | Raises `TypeError` | Raised `TypeError` (`ok`) | Pass |
| `test_non_list_inputs_raise_type_error` | `None`, `"90"`, `90`, `(80, 90)`, `{"mark": 80}` | Raises `TypeError` for each | Raised `TypeError` for all 5 subtests (`ok`) | Pass |
| `test_mixed_int_and_float_marks` | `[80, 85.5, 90]` | `~85.1666667` (6 places) | `85.16666666666667` (`ok`) | Pass |
| `test_very_large_values` | `[10**12, 2*10**12, 3*10**12]` | `2000000000000.0` | `2000000000000.0` (`ok`) | Pass |

---

## 2. Mutation Test (Deliberate Bug Injection)

### Mutation Test Procedure
1. Kept a verified copy of the working `calculate_average()` implementation.
2. Deliberately changed line 32 in `marks_calculator.py` from:
   - `return total / len(marks)`
   to:
   - `return total / (len(marks) + 1)`
3. Ran `python -m unittest -v` to check whether the unit tests caught the wrong denominator.
4. Recorded the exact failure output below.
5. Restored `return total / len(marks)` in `marks_calculator.py` and re-ran `python -m unittest -v`.

### Mutation Test Failure Evidence

**Summary during mutation:** `Ran 14 tests in 0.003s` — **FAILED (failures=7)**

The 7 non-zero arithmetic tests all failed and immediately detected the bug:

1. **`test_decimal_values`**:
   `AssertionError: 62.5 != 83.3333333 within 6 places (20.833333300000007 difference)`
2. **`test_negative_numeric_values`**:
   `AssertionError: -7.5 != -10.0`
3. **`test_normal_positive_marks`**:
   `AssertionError: 67.5 != 90.0`
4. **`test_single_mark`**:
   `AssertionError: 37.5 != 75.0`
5. **`test_decimal_floating_point_precision`**:
   `AssertionError: 0.15000000000000002 != 0.2 within 7 places (0.04999999999999999 difference)`
6. **`test_mixed_int_and_float_marks`**:
   `AssertionError: 63.875 != 85.1666667 within 6 places (21.291666699999993 difference)`
7. **`test_very_large_values`**:
   `AssertionError: 1500000000000.0 != 2000000000000.0`

*(Note: The 6 exception-validation tests and `test_zero_values` — where `0.0 / 4` still equals `0.0` — continued to pass as expected because they do not divide a non-zero sum.)*

### Why This Proves the Tests Are Useful
A test suite that passes on broken code gives false confidence. When the divisor was deliberately corrupted (`len(marks) + 1`), 7 independent tests immediately failed with exact arithmetic mismatches, proving the test suite actively verifies the calculation logic rather than passing vacuously.

---

## 3. Restored Implementation Results

After restoring `return total / len(marks)` in `marks_calculator.py`, re-running `python -m unittest -v` produced:

```text
Ran 14 tests in 0.001s

OK
```

---

## 4. Final Test Summary

- **Total `unittest` methods executed:** 14 (8 AI-generated + 6 added edge-case tests, including 5 container type subtests)
- **Original run:** 14/14 Passed
- **Mutation run (`len(marks) + 1` bug):** 7/14 Failed (deliberate bug successfully detected)
- **Restored final run:** 14/14 Passed (`OK`)
