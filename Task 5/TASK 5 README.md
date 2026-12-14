**Definition of Done:** Implement `calculate_average(marks)` in Python, generate and critically review unit tests with `unittest`, add missing edge cases, verify test effectiveness through mutation testing, and restore and re-verify the passing test suite inside `Task 5/`.

# Task 5 – Tests First with AI

## Project Overview

This assignment demonstrates how to write a clean Python function first, use an AI assistant to generate initial `unittest` unit tests, review and improve those tests with missing edge cases, and prove the test suite actually catches bugs using mutation testing.

---

## Features

- Computes the arithmetic mean of a list of numeric marks (`int` or `float`).
- Validates that `marks` is a `list` and raises `TypeError` for non-list inputs.
- Raises `ValueError` when the `marks` list is empty.
- Explicitly rejects `bool` values (`True` / `False`) and non-numeric items (`str`, `None`) with `TypeError`.
- Includes 14 `unittest` test methods (8 AI-generated + 6 edge cases added after review).

---

## Folder Structure

```text
Task 5/
├── marks_calculator.py
├── test_marks_calculator.py
├── TASK 5 README.md
├── TASK 5 AI TEST NOTES.md
├── TASK 5 TEST RESULTS.md
└── assets/
    └── task5-test-results.png   # Add your captured terminal screenshot here
```

---

## Python Requirements

- **Python 3.10+** (tested on **Python 3.11.9**)
- Uses only Python's standard library (`unittest`) — no external packages required.

---

## How to Run the Program

From inside the `Task 5` folder:

```powershell
python marks_calculator.py
```

---

## How to Run Unit Tests

From inside the `Task 5` folder:

```powershell
python -m unittest -v
```

*(If `python` is not mapped on your system, run `py -m unittest -v`.)*

---

## Function Explanation (`calculate_average`)

`calculate_average(marks)` in [`marks_calculator.py`](./marks_calculator.py):
1. Verifies `isinstance(marks, list)` and raises `TypeError` otherwise.
2. Checks `len(marks) == 0` and raises `ValueError` so empty lists never cause a `ZeroDivisionError`.
3. Loops through each mark and rejects `bool` (`isinstance(mark, bool)`) and any non-`int`/`float` value with `TypeError`. (Checking `bool` explicitly is important because in Python `bool` is a subclass of `int`.)
4. Sums the valid marks and returns `total / len(marks)`.

---

## AI-Generated Tests & Review Summary

The initial 8 tests in `TestCalculateAverageAIGenerated` inside [`test_marks_calculator.py`](./test_marks_calculator.py) cover positive marks, a single mark, decimal values, zeros, negative numbers, an empty list, a string element, and a `True` boolean element.

During manual review (documented in [`TASK 5 AI TEST NOTES.md`](./TASK%205%20AI%20TEST%20NOTES.md)), I noted that exact equality (`assertEqual`) is fragile for repeating decimals and updated `test_decimal_values` to use `assertAlmostEqual`.

---

## Additional Edge Cases Added

After reviewing the AI-generated tests, I added 6 edge-case tests in `TestCalculateAverageAddedEdgeCases`:
- Floating-point precision (`[0.1, 0.2, 0.3]`)
- `False` boolean mixed into the middle of a list (`[85, False, 95]`)
- `None` element inside the list (`[80, None, 90]`)
- Unexpected non-list input types (`None`, `"90"`, `90`, `(80, 90)`, `{"mark": 80}`)
- Mixed `int` and `float` marks (`[80, 85.5, 90]`)
- Very large numeric values (`[10**12, 2*10**12, 3*10**12]`)

---

## Mutation Testing Summary

To verify that the test suite actually catches bugs, I temporarily mutated `return total / len(marks)` to `return total / (len(marks) + 1)` and ran `python -m unittest -v`:
- **7 out of 14 tests failed** immediately with `AssertionError` mismatches on the computed averages.
- After restoring `return total / len(marks)`, all **14 tests passed** (`OK`).

Full failure logs and test tables are recorded in [`TASK 5 TEST RESULTS.md`](./TASK%205%20TEST%20RESULTS.md).

---

## Screenshot

> **Manual Capture Required:** Run `python -m unittest -v` in your terminal inside `Task 5`, press **`Win + Shift + S`** (or use Windows Snipping Tool) to capture the real terminal test output (and optionally the mutation test run), and save it as `Task 5/assets/task5-test-results.png`.

![Task 5 Unit Test Results](./assets/task5-test-results.png)

---

## What I Learned

- Why writing the function and understanding its rules first makes reviewing AI-generated tests much easier.
- Why Python requires an explicit `isinstance(mark, bool)` check when validating numbers (`bool` inherits from `int`).
- Why `assertAlmostEqual` should be used instead of `assertEqual` for decimal/floating-point averages.
- How mutation testing proves whether unit tests truly validate calculation logic rather than passing by accident.

---

## AI Usage Disclosure

An AI assistant helped generate the initial `unittest` test cases and documentation drafts for `Task 5`. I reviewed every test case in [`TASK 5 AI TEST NOTES.md`](./TASK%205%20AI%20TEST%20NOTES.md), added 6 missing edge-case tests, executed the full suite before, during, and after mutation testing, and recorded the observed results in [`TASK 5 TEST RESULTS.md`](./TASK%205%20TEST%20RESULTS.md).
