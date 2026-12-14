# Task 5 – AI Test Review Notes

This document records the review of each AI-generated unit test for `calculate_average(marks)` in [`marks_calculator.py`](./marks_calculator.py), along with the additional edge cases added after manual inspection.

---

## Part 1: Review of AI-Generated Tests (`TestCalculateAverageAIGenerated`)

### Test suggestion: `test_normal_positive_marks`

**AI-generated test:** Calls `calculate_average([80, 90, 100])` and checks `assertEqual(..., 90.0)`.

**What it checks:** Verifies the basic arithmetic mean calculation on standard positive integer marks.

**My review:** Clear and accurate baseline test. Matches the expected `float` return value (`270.0 / 3 = 90.0`).

**Decision:** Accepted.

**Reason:** Confirms core happy-path behaviour and catches basic summation or divisor bugs.

---

### Test suggestion: `test_single_mark`

**AI-generated test:** Calls `calculate_average([75])` and checks `assertEqual(..., 75.0)`.

**What it checks:** Verifies that a list with one numeric mark returns that value as a float without division issues.

**My review:** Useful boundary test for the smallest valid non-empty list (`len(marks) == 1`).

**Decision:** Accepted.

**Reason:** Ensures off-by-one errors (such as `len(marks) - 1` causing division by zero) are caught immediately.

---

### Test suggestion: `test_decimal_values`

**AI-generated test:** Initially suggested checking decimal averages using exact `assertEqual` on repeating fractions like `[85.5, 90.25, 74.25]`.

**What it checks:** Verifies that floating-point marks are summed and divided accurately.

**My review:** Exact equality (`assertEqual`) on repeating decimals like `83.3333333...` is fragile due to binary floating-point rounding. Using `assertAlmostEqual(..., 83.3333333, places=6)` is safer.

**Decision:** Modified.

**Reason:** Switched the assertion to `assertAlmostEqual` with `places=6` so floating-point representation differences do not cause false failures while still catching calculation bugs.

---

### Test suggestion: `test_zero_values`

**AI-generated test:** Calls `calculate_average([0, 0, 0])` and checks `assertEqual(..., 0.0)`.

**What it checks:** Verifies that zero marks are treated as valid numbers (`0.0`) rather than falsy or empty values.

**My review:** Important check because buggy truthiness checks like `if not mark:` would wrongly reject `0`.

**Decision:** Accepted.

**Reason:** Confirms `0` is handled properly as a valid numeric mark.

---

### Test suggestion: `test_negative_numeric_values`

**AI-generated test:** Calls `calculate_average([-10, -20, 0])` and checks `assertEqual(..., -10.0)`.

**What it checks:** Verifies that negative numbers are accepted as numeric inputs by `calculate_average`.

**My review:** Valid against `marks_calculator.py`, because the function checks numeric type (`int` or `float`) and does not restrict marks to non-negative values.

**Decision:** Accepted.

**Reason:** Documents and verifies the actual implemented behaviour for negative numeric inputs.

---

### Test suggestion: `test_empty_list_raises_value_error`

**AI-generated test:** Calls `calculate_average([])` inside `with self.assertRaises(ValueError):`.

**What it checks:** Confirms that an empty list raises `ValueError` instead of `ZeroDivisionError`.

**My review:** Directly tests requirement 3 of `calculate_average`.

**Decision:** Accepted.

**Reason:** Protects against division by zero and guarantees the documented exception type.

---

### Test suggestion: `test_invalid_string_element_raises_type_error`

**AI-generated test:** Calls `calculate_average([80, "90"])` inside `with self.assertRaises(TypeError):`.

**What it checks:** Ensures string elements inside the list are rejected with `TypeError`.

**My review:** Necessary because strings cannot be summed with numbers and should fail with a clear `TypeError`.

**Decision:** Accepted.

**Reason:** Verifies element-level non-numeric validation.

---

### Test suggestion: `test_boolean_element_raises_type_error`

**AI-generated test:** Calls `calculate_average([True, 90])` inside `with self.assertRaises(TypeError):`.

**What it checks:** Ensures Boolean values are rejected even though `bool` inherits from `int` in Python (`isinstance(True, int)` is `True`).

**My review:** Essential test for requirement 5; however, it only tested `True` as the first item and did not test `False` in the middle of a list.

**Decision:** Accepted (and supplemented in Part 2).

**Reason:** Covers `True` properly, while an extra edge-case test covers `False` later in the list.

---

## Part 2: Additional Edge-Case Tests Added After Review (`TestCalculateAverageAddedEdgeCases`)

After inspecting the AI-generated tests against `marks_calculator.py`, I added six non-redundant edge-case tests:

1. **`test_decimal_floating_point_precision`:** Tests `[0.1, 0.2, 0.3]` with `assertAlmostEqual(..., 0.2, places=7)` to verify classic IEEE-754 floating-point addition behaviour (`0.1 + 0.2 + 0.3`).
2. **`test_false_boolean_mixed_in_list_raises_type_error`:** Tests `[85, False, 95]` so both `True` and `False` are verified at non-zero indices.
3. **`test_none_element_raises_type_error`:** Tests `[80, None, 90]` to ensure `None` inside the list raises `TypeError`.
4. **`test_non_list_inputs_raise_type_error`:** Uses `self.subTest` to test unexpected container/input types (`None`, `"90"`, `90`, `(80, 90)`, `{"mark": 80}`) passed as `marks` itself.
5. **`test_mixed_int_and_float_marks`:** Tests `[80, 85.5, 90]` to ensure mixing `int` and `float` marks works smoothly.
6. **`test_very_large_values`:** Tests `[10**12, 2 * 10**12, 3 * 10**12]` to confirm large integers calculate accurately without overflow issues.
