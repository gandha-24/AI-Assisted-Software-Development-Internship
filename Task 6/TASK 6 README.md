**Definition of Done:** Create a Python Student Grade Management Program with three deliberate bugs, reproduce each bug, investigate and evaluate AI debugging suggestions, apply verified fixes, and prove all six verification scenarios pass inside `Task 6/`.

# Task 6 – Debug with AI Properly

## Project Overview

This assignment demonstrates a structured debugging workflow using AI assistance: reproducing real bugs first, inspecting root causes, critically evaluating whether an AI fix covers edge cases, applying minimal safe fixes, and verifying the corrected program with real test runs.

---

## Features

- Prompts for a validated non-empty student name (`get_student_name`).
- Collects marks (`0` to `100`) across Math, Science, and English with type, empty, `nan`/`inf`, and range validation (`get_subject_marks`).
- Calculates the exact arithmetic average (`calculate_average`).
- Assigns letter grades (`A`, `B`, `C`, `D`, `F`) using inclusive boundaries (`assign_grade`).
- Displays a formatted student grade report (`display_result`) and handles interrupted input safely (`main`).

---

## Folder Structure

```text
Task 6/
├── student_grades.py
├── TASK 6 README.md
├── TASK 6 BUG REPORTS.md
├── TASK 6 AI DEBUGGING NOTES.md
├── TASK 6 VERIFICATION.md
└── assets/
    └── task6-debugging-results.png   # Add your captured terminal screenshot here
```

---

## Python Requirements

- **Python 3.10+** (tested on **Python 3.11.9**)
- Uses only Python's built-in standard library (`math`) — no external packages required.

---

## How to Run the Program

From inside the `Task 6` folder:

```powershell
python student_grades.py
```

---

## Three Bugs Investigated

1. **Bug 1 – Average Calculation (`calculate_average`):** Divided `sum(marks)` by `len(marks) - 1` instead of `len(marks)`, turning `[80, 90, 70]` into `120.00` instead of `80.00`.
2. **Bug 2 – Grade Classification (`assign_grade`):** Used strict `>` instead of `>=` on grade boundaries (`90`, `80`, `70`, `60`), causing `90.0` to get `B` and `60.0` to get `F`.
3. **Bug 3 – Input Validation (`get_subject_marks` & `get_student_name`):** Called `float(input(...))` without exception handling or bounds checking, crashing with `ValueError` on `"abc"` and accepting negative/out-of-range marks and blank student names.

---

## AI Debugging Process, Suggestions, and Evaluation

For each bug, I reproduced the failure first, passed the code and symptoms to AI, and evaluated the proposed fix before applying it (full records in [`TASK 6 AI DEBUGGING NOTES.md`](./TASK%206%20AI%20DEBUGGING%20NOTES.md) and [`TASK 6 BUG REPORTS.md`](./TASK%206%20BUG%20REPORTS.md)):

- **Bug 1 AI Suggestion:** Replace `len(marks) - 1` with `len(marks)` and add an empty-list `ValueError` guard. **Evaluation:** Correct and complete.
- **Bug 2 AI Suggestion:** Replace `>` with `>=` on all thresholds (`90`, `80`, `70`, `60`). **Evaluation:** Correct.
- **Bug 3 AI Suggestion:** Wrap `float(input(...))` in `try/except ValueError`. **Evaluation:** **Incomplete on its own**—it stopped the crash on `"abc"`, but still failed to block out-of-range marks (`-5`, `120`), `"nan"`/`"inf"`, blank student names, and truncated EOF input.

---

## Final Fixes Applied

All fixes are implemented in [`student_grades.py`](./student_grades.py):
- `calculate_average` (lines 39–43): Checks `if not marks:` and divides by `len(marks)`.
- `assign_grade` (lines 46–57): Uses inclusive `>=` comparisons at `90`, `80`, `70`, and `60`.
- `get_student_name` (lines 6–12) & `get_subject_marks` (lines 15–36): Loops until valid non-empty names and finite numeric marks (`0 <= mark <= 100`) are entered.
- `main` (lines 76–81): Catches `(EOFError, KeyboardInterrupt)` for clean exit on incomplete input.

---

## Verification Results

All 6 verification categories (11 executed test runs including exact boundaries `90/80/70/60/59`, decimal marks, `"abc"`, `-5`/`105`/`nan`, blank name/mark, and truncated EOF) passed with `exit=0` after applying the fixes. Full before-and-after outputs are recorded in [`TASK 6 VERIFICATION.md`](./TASK%206%20VERIFICATION.md).

---

## Screenshot

> **Manual Capture Required:** Run `python student_grades.py` in your VS Code terminal (showing both an invalid-input recovery and a successful grade report), press **`Win + Shift + S`** (or use Windows Snipping Tool), and save the screenshot as `Task 6/assets/task6-debugging-results.png`.

![Task 6 Debugging Results](./assets/task6-debugging-results.png)

---

## What I Learned

- Why reproducing a bug with exact inputs and outputs makes root-cause analysis straightforward.
- How off-by-one errors (`len(marks) - 1` and `>` vs `>=`) silently produce wrong results without crashing.
- Why AI debugging suggestions must be evaluated critically—catching `ValueError` alone was not enough for safe input validation without range checks, `nan`/`inf` checks, and blank-name checks.
- How verifying both before and after a fix proves the problem is actually solved.

---

## AI Usage Disclosure

An AI assistant helped analyze the three deliberate bugs and propose debugging fixes for `student_grades.py`. I evaluated each AI suggestion (identifying where Bug 3's initial suggestion was incomplete), updated the code with full validation, and ran every before-and-after verification scenario recorded in [`TASK 6 VERIFICATION.md`](./TASK%206%20VERIFICATION.md).
