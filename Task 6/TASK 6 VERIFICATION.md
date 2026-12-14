# Task 6 – Verification Results

Every scenario below was actually executed against `Task 6/student_grades.py` using Python 3.11.9.

---

## Before-Fix Baseline (Buggy Version)

| Scenario | Input | Actual Output (Before Fix) | Result |
| :--- | :--- | :--- | :--- |
| Normal valid marks | `Aarav`, `80`, `90`, `70` | `Average: 120.00`, `Grade: A` | Failed (Bug 1) |
| Exact grade boundaries | `assign_grade` with `90.0`, `80.0`, `70.0`, `60.0` | `90.0 -> B`, `80.0 -> C`, `70.0 -> D`, `60.0 -> F` | Failed (Bug 2) |
| Non-numeric input | `Aarav`, `abc` | Crashed (`exit=1`): `ValueError: could not convert string to float: 'abc'` | Failed (Bug 3) |
| Out-of-range marks & blank name | `"   "`, `-5`, `120`, `80` | Accepted blank name and marks `-5.0`, `120.0`; printed `Average: 97.50` | Failed (Bug 3) |

---

## After-Fix Verification (Final `student_grades.py`)

| # | Scenario | Input | Expected Result | Actual Observed Output | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Normal valid student marks | `Aarav`, `80`, `90`, `70` | `Average: 80.00`, `Grade: B` | `Average: 80.00`, `Grade: B` (`exit=0`) | Pass |
| 2a | Boundary: exact 90 | `Student90`, `90`, `90`, `90` | `Average: 90.00`, `Grade: A` | `Average: 90.00`, `Grade: A` (`exit=0`) | Pass |
| 2b | Boundary: exact 80 | `Student80`, `80`, `80`, `80` | `Average: 80.00`, `Grade: B` | `Average: 80.00`, `Grade: B` (`exit=0`) | Pass |
| 2c | Boundary: exact 70 | `Student70`, `70`, `70`, `70` | `Average: 70.00`, `Grade: C` | `Average: 70.00`, `Grade: C` (`exit=0`) | Pass |
| 2d | Boundary: exact 60 | `Student60`, `60`, `60`, `60` | `Average: 60.00`, `Grade: D` | `Average: 60.00`, `Grade: D` (`exit=0`) | Pass |
| 2e | Below D boundary (59) | `Student59`, `59`, `59`, `59` | `Average: 59.00`, `Grade: F` | `Average: 59.00`, `Grade: F` (`exit=0`) | Pass |
| 3 | Decimal marks | `Meera`, `89.5`, `90.5`, `90.0` | `Average: 90.00`, `Grade: A` | `Average: 90.00`, `Grade: A` (`exit=0`) | Pass |
| 4 | Non-numeric input | `Kiran`, `abc`, then `85`, `90`, `95` | Friendly error on `abc`, recovers and prints `90.00`, `A` | Printed `Invalid input. Please enter a numeric mark between 0 and 100.`, recovered to `Average: 90.00`, `Grade: A` (`exit=0`) | Pass |
| 5 | Out-of-range marks | `Dev`, `-5`, `105`, `nan`, then `80`, `85`, `90` | Rejects `-5`, `105`, `nan`, recovers and prints `85.00`, `B` | Printed `Mark out of range. Please enter a value between 0 and 100.` three times, recovered to `Average: 85.00`, `Grade: B` (`exit=0`) | Pass |
| 6a | Empty name & empty mark | `"   "`, then `Riya`, `""`, then `88`, `92`, `90` | Rejects blank name and blank mark, recovers cleanly | Printed `Student name cannot be empty...` and `Input cannot be empty...`, recovered to `Average: 90.00`, `Grade: A` (`exit=0`) | Pass |
| 6b | Incomplete input (EOF) | `Aarav`, `80`, then EOF | Exits cleanly without `EOFError` traceback | Printed `Input cancelled or incomplete. Exiting program.` (`exit=0`) | Pass |
