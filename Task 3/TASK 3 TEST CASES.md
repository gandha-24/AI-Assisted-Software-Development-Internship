# Task 3 – Test Cases

All test cases below were executed against `Task 3/task3_app.py` using Python 3.11.9.

| Test ID | Test Case | Input / Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Add a valid task | Choose `1`, enter `Revise Python` | Task is added as `[Pending]` and saved to `tasks.json` | Printed `Added task: 'Revise Python'` and saved to `tasks.json` | Passed |
| TC-02 | Display the task | Choose `2` after adding tasks | Displays numbered task list with status `[Pending]` or `[Done]` | Printed numbered list showing `1. [Pending] Revise Python` | Passed |
| TC-03 | Mark a task completed | Choose `3`, enter `1` | Task status updates to `[Done]` and is saved to `tasks.json` | Printed `Marked as completed: 'Revise Python'`; status changed to `[Done]` | Passed |
| TC-04 | Delete a task | Choose `4`, enter `2` (for `Practice Git`) | Task is removed from the list and `tasks.json` is updated | Printed `Deleted task: 'Practice Git'` and removed it from `tasks.json` | Passed |
| TC-05 | Enter an invalid menu choice | Choose `9` at the main menu | Friendly error message shown; menu repeats without crashing | Printed `Invalid menu choice. Please enter a number from 1 to 5.` | Passed |
| TC-06 | Enter an empty task name | Choose `1`, enter spaces (`"   "`) | Empty/whitespace task is rejected and not saved | Printed `Task name cannot be empty. Please enter a study task.` | Passed |
| TC-07 | Enter an invalid task number | Choose `3`, enter `abc`; then choose `3`, enter `99` | Rejects non-numeric and out-of-range numbers without crashing | Printed `Invalid input. Please enter a valid numeric task number.` and `Task number out of range. Please choose a number between 1 and 2.` | Passed |
| TC-08 | Restart program and load saved tasks | Exit with `5`, restart `task3_app.py`, choose `2` | Previously saved tasks load automatically from `tasks.json` | Printed `Loaded 1 saved task(s) from tasks.json.` and displayed `1. [Done] Revise Python` | Passed |
| TC-09 | Friendly message when no tasks exist | Choose `2` when `tasks.json` is empty or absent | Displays friendly empty-state message | Printed `No study tasks yet. Choose option 1 to add your first task.` | Passed |
| TC-10 | Corrupted JSON file handling | Write invalid JSON to `tasks.json` and start `task3_app.py` | Displays warning and starts with empty list instead of crashing | Printed `Warning: Could not read saved tasks (...)` and started cleanly | Passed |
