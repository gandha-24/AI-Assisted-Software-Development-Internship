# Task 6 – AI Debugging Notes

This document records the debugging prompts, AI suggestions, critical evaluations, final fixes, and verification results for the three bugs in `student_grades.py`.

---

### Bug 1 – Incorrect Average Calculation

**Error:** Inputting marks `80`, `90`, `70` produced `Average: 120.00` (and `Grade: A`) instead of `80.00`.

**Relevant code:**
```python
def calculate_average(marks: list[float]) -> float:
    return sum(marks) / (len(marks) - 1)
```

**Expected behaviour:** The average of `[80.0, 90.0, 70.0]` should be `240.0 / 3 = 80.00`.

**AI prompt:** `"The average calculation is producing an incorrect result. Here is the code, the input, and the expected result. Identify the root cause and suggest the smallest safe fix. Explain why the fix works."`

**AI suggestion:** Replace `sum(marks) / (len(marks) - 1)` with an empty-list guard `if not marks: raise ValueError(...)` and `return sum(marks) / len(marks)`. The AI explained that subtracting `1` from `len(marks)` undercounts the number of subjects by 1 (and causes `ZeroDivisionError` when there is only 1 mark).

**My evaluation:** **Correct and complete.** Changing the divisor to `len(marks)` fixes the arithmetic mean, and guarding `if not marks:` protects against division by zero if an empty list is passed.

**Final fix:** Updated `calculate_average` in [`student_grades.py`](./student_grades.py) (lines 39–43) to validate `if not marks:` and return `sum(marks) / len(marks)`.

**Verification:** Re-ran `python student_grades.py` with `Aarav` and marks `80`, `90`, `70` -> output showed `Average: 80.00` and `Grade: B`.

---

### Bug 2 – Grade Classification Boundary Off-by-One

**Error:** Testing `assign_grade` at exact boundary scores produced:
- `assign_grade(90.0) -> B`
- `assign_grade(80.0) -> C`
- `assign_grade(70.0) -> D`
- `assign_grade(60.0) -> F`

**Relevant code:**
```python
def assign_grade(average: float) -> str:
    if average > 90:
        return "A"
    elif average > 80:
        return "B"
    elif average > 70:
        return "C"
    elif average > 60:
        return "D"
    else:
        return "F"
```

**Expected behaviour:** Boundary scores should receive inclusive grades: `90.0 -> A`, `80.0 -> B`, `70.0 -> C`, and `60.0 -> D` (with `< 60` receiving `F`).

**AI prompt:** `"Look at assign_grade(average). When a student scores exactly 90, 80, 70, or 60, the program returns one grade lower than expected. Identify the bug and suggest the fix."`

**AI suggestion:** Change every strict `>` comparison to `>=` (`average >= 90`, `average >= 80`, `average >= 70`, `average >= 60`).

**My evaluation:** **Correct** for standard boundary thresholds (`90`, `80`, `70`, `60`). (Note: I also checked decimal marks like `89.5`, `90.5`, `90.0` whose exact mean is `90.0` to confirm `>=` evaluates cleanly.)

**Final fix:** Updated `assign_grade` in [`student_grades.py`](./student_grades.py) (lines 46–57) to use `>=` on all four thresholds.

**Verification:** Ran `student_grades.py` for exact boundaries (`90, 90, 90` -> `A`; `80, 80, 80` -> `B`; `70, 70, 70` -> `C`; `60, 60, 60` -> `D`; `59, 59, 59` -> `F`). All five returned the expected grade.

---

### Bug 3 – Missing Input Validation Crash

**Error:** Entering `abc` for a mark crashed with exit code `1`:
```text
ValueError: could not convert string to float: 'abc'
```
Additionally, entering `"   "` for the student name or `-5` and `120` for marks was accepted without error.

**Relevant code:**
```python
def get_student_name() -> str:
    return input("Enter student name: ")

def get_subject_marks(subjects: list[str]) -> list[float]:
    marks = []
    for subject in subjects:
        mark = float(input(f"Enter mark for {subject} (0-100): "))
        marks.append(mark)
    return marks
```

**Expected behaviour:** Non-numeric text, empty strings, `nan`/`inf`, out-of-range marks (`< 0` or `> 100`), and blank student names should display clear error messages and re-prompt instead of crashing or producing invalid reports. Incomplete/EOF input should exit cleanly.

**AI prompt:** `"Entering 'abc' as a mark crashes get_subject_marks() with ValueError. Suggest how to handle invalid user input safely without crashing."`

**AI suggestion:** Wrap `float(input(...))` inside a `while True` loop with `try/except ValueError` so non-numeric text prints a message and asks again.

**My evaluation:** **Incomplete on its own.** While `try/except ValueError` prevents the crash on `"abc"`, it still allows out-of-range marks (`-5`, `120`), Python special float strings (`"nan"`, `"inf"`), empty student names (`"   "`), and unhandled `EOFError` on truncated input.

**Final fix:** Updated [`student_grades.py`](./student_grades.py):
- `get_student_name` (lines 6–12): strips whitespace and re-prompts if empty.
- `get_subject_marks` (lines 15–36): checks empty input, catches `ValueError`, rejects `math.isnan(mark)`, `math.isinf(mark)`, `< 0`, or `> 100`, and re-prompts cleanly.
- `main` (lines 76–81): catches `(EOFError, KeyboardInterrupt)` and exits cleanly.

**Verification:** Tested non-numeric (`abc`), out-of-range (`-5`, `105`, `nan`), blank name (`"   "`), empty mark (`""`), and truncated EOF input. All exited cleanly (`exit=0`) with appropriate messages.
