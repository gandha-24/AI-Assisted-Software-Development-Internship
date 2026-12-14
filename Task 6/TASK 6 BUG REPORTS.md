# Task 6 – Bug Reports

This document records the three reproducible bugs investigated in the initial practice version of `student_grades.py`, along with their root causes and corrected code references.

---

## Bug Report 1 – Incorrect Average Calculation

- **Bug Description:** `calculate_average()` computes an inflated average (exceeding 100 on normal marks) because it divides the sum of marks by `len(marks) - 1` instead of `len(marks)`.
- **Steps to Reproduce:**
  1. Run the initial buggy `student_grades.py`.
  2. Enter student name `Aarav`.
  3. Enter marks `80`, `90`, `70` for Math, Science, and English.
- **Input:**
  - Student name: `Aarav`
  - Marks: `[80.0, 90.0, 70.0]`
- **Actual Behaviour:** Program outputs `Average: 120.00` and `Grade: A`.
- **Expected Behaviour:** Program should output `Average: 80.00` and `Grade: B`.
- **Root Cause:** `return sum(marks) / (len(marks) - 1)` divided `240.0` by `2` instead of `3` (and would also raise `ZeroDivisionError` for a single-subject list).
- **Corrected Code Reference:** [`student_grades.py`](./student_grades.py) lines 39–43 (`calculate_average`), which checks `if not marks:` and returns `sum(marks) / len(marks)`.

---

## Bug Report 2 – Incorrect Grade Classification at Boundary Thresholds

- **Bug Description:** `assign_grade()` assigns one grade lower than expected whenever a student's average lands exactly on a grade threshold (`90`, `80`, `70`, or `60`).
- **Steps to Reproduce:**
  1. Evaluate `assign_grade(average)` in the initial buggy `student_grades.py` at exact boundary scores `90.0`, `80.0`, `70.0`, and `60.0`.
- **Input:**
  - `90.0`, `80.0`, `70.0`, `60.0`
- **Actual Behaviour:**
  - `assign_grade(90.0)` returned `B`
  - `assign_grade(80.0)` returned `C`
  - `assign_grade(70.0)` returned `D`
  - `assign_grade(60.0)` returned `F`
- **Expected Behaviour:**
  - `90.0` -> `A`
  - `80.0` -> `B`
  - `70.0` -> `C`
  - `60.0` -> `D`
- **Root Cause:** The conditional statements used strict `>` operators (`average > 90`, `average > 80`, `average > 70`, `average > 60`) instead of inclusive `>=` operators.
- **Corrected Code Reference:** [`student_grades.py`](./student_grades.py) lines 46–57 (`assign_grade`), using inclusive `>=` threshold checks.

---

## Bug Report 3 – Unhandled Crash and Missing Validation on User Input

- **Bug Description:** Entering a non-numeric mark causes an unhandled `ValueError` crash, and invalid out-of-range marks (such as `-5` or `120`) or blank student names (`"   "`) are accepted without warning.
- **Steps to Reproduce:**
  1. Run the initial buggy `student_grades.py`.
  2. Enter student name `Aarav`.
  3. Enter `abc` when prompted for the Math mark.
- **Input:**
  - Non-numeric test: `Aarav`, `abc`
  - Out-of-range & blank-name test: `"   "`, `-5`, `120`, `80`
- **Actual Behaviour:**
  - For `abc`: Program crashed with exit code `1` and traceback `ValueError: could not convert string to float: 'abc'`.
  - For `"   "`, `-5`, `120`, `80`: Program accepted the blank student name and out-of-range marks without error.
- **Expected Behaviour:** Program should catch non-numeric, empty, `nan`/`inf`, and out-of-range (`< 0` or `> 100`) marks with clear error messages and re-prompt until valid input is given (and handle interrupted/EOF input safely).
- **Root Cause:** `mark = float(input(...))` had no `try/except ValueError` block, no range validation (`0 <= mark <= 100`), and `get_student_name()` did not reject empty/whitespace-only input.
- **Corrected Code Reference:** [`student_grades.py`](./student_grades.py) lines 6–12 (`get_student_name`), lines 15–36 (`get_subject_marks`), and lines 76–81 (`EOFError`/`KeyboardInterrupt` handling in `main`).
