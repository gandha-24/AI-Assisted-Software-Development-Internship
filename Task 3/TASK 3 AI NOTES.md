# Task 3 – AI Suggestion Review Notes

These notes document the AI-generated coding suggestions used to build **Student Task Tracker** (`task3_app.py`), how each suggestion works, why it was accepted, and how it was verified.

---

## Core Design Concepts Explained

- **Why a JSON file is useful for saving tasks:** Without file storage, tasks stored in a Python list disappear as soon as the program exits. Saving tasks in `tasks.json` using Python's built-in `json` module preserves task titles and completion statuses (`true`/`false`) in a lightweight, human-readable text format across restarts.
- **How functions organize the program:** Instead of writing all logic inside one long `while` loop, the program separates each responsibility into small functions (`load_tasks`, `save_tasks`, `display_tasks`, `get_valid_task_index`, `add_task`, `complete_task`, `delete_task`, `show_menu`, and `main`). This makes each feature easier to read, test, and fix independently.
- **How input validation prevents incorrect input:** Checking `choice` against `"1"`–`"5"`, calling `.strip()` to reject blank task names, and verifying `1 <= task_number <= len(tasks)` prevents invalid or empty entries from corrupting the task list.
- **How exception handling prevents crashes:** Using `try/except` blocks catches errors such as non-numeric input (`ValueError` in `int(raw_input)`), missing or damaged JSON (`json.JSONDecodeError`), and file read/write issues (`OSError`), displaying friendly warnings instead of crashing with a traceback.
- **How the program identifies completed tasks:** Each task is stored as a dictionary `{"title": str, "completed": bool}`. New tasks start with `"completed": False`. When a task is marked completed, `"completed"` changes to `True`, and `display_tasks` shows `[Done]` instead of `[Pending]`.
- **How task deletion works:** Because users see 1-based numbers (`1, 2, 3...`) while Python lists are 0-based (`0, 1, 2...`), `get_valid_task_index` subtracts `1` after validation. `delete_task` then calls `tasks.pop(index)` to remove that dictionary and immediately saves the updated list to `tasks.json`.

---

## Accepted AI Suggestions

### Suggestion 1 – JSON Persistence with Script-Relative Path (`TASKS_FILE`, `load_tasks`, `save_tasks`)

**AI suggestion:** Use `pathlib.Path(__file__).resolve().parent / "tasks.json"` together with `load_tasks()` and `save_tasks()` functions to read and write the task list in JSON format.

**What the code does:** `TASKS_FILE` calculates the exact folder where `task3_app.py` lives so `tasks.json` is always created inside `Task 3/` even if the script is run from the repository root. On startup, `load_tasks()` checks if `tasks.json` exists, loads the JSON array, validates each item has a string `title` and boolean `completed` flag, and returns a list of task dictionaries. `save_tasks()` writes the updated list back with `json.dump(tasks, file, indent=2)`.

**Why I accepted it:** Using a script-relative path prevents `tasks.json` from being accidentally created in the wrong working directory, and keeping JSON logic in two dedicated functions avoids repeating file-opening code in every feature.

**How I verified it:** Ran `task3_app.py` from the workspace, added tasks, exited, inspected `Task 3/tasks.json`, and restarted the application to confirm the saved tasks reloaded automatically.

---

### Suggestion 2 – Modular Menu Loop and Task Display (`show_menu`, `display_tasks`, `main`)

**AI suggestion:** Structure the CLI around a `while True` menu loop in `main()` that delegates displaying tasks to `display_tasks()` and rejects unknown menu choices in an `else` branch.

**What the code does:** `show_menu()` prints options `1` through `5`. `main()` reads the user's choice, trims whitespace with `.strip()`, and calls the matching function (`add_task`, `display_tasks`, `complete_task`, or `delete_task`), or exits on `"5"`. Any other entry prints `"Invalid menu choice. Please enter a number from 1 to 5."`. `display_tasks()` prints a numbered list with `[Pending]` or `[Done]`, or shows a friendly message when the list is empty.

**Why I accepted it:** Keeping the menu loop separate from task operations makes the flow easy for a beginner to follow and ensures invalid menu choices never break the loop.

**How I verified it:** Tested option `2` on an empty list, tested an invalid choice (`9`), and verified valid options `1`–`5` in interactive test runs.

---

### Suggestion 3 – Empty Task Name Validation (`add_task`)

**AI suggestion:** Strip whitespace from the user's input using `input(...).strip()` and return early if `not title`.

**What the code does:** `add_task()` removes leading and trailing spaces from the entered string. If the user presses Enter or enters only spaces, `if not title:` triggers a friendly message (`"Task name cannot be empty. Please enter a study task."`) without adding anything to `tasks` or `tasks.json`.

**Why I accepted it:** Simple `if title == ""` checks allow space-only tasks like `"   "`. Using `.strip()` handles both blank lines and whitespace-only input cleanly.

**How I verified it:** Selected option `1` and entered spaces (`"   "`); confirmed the warning message appeared and no blank task was saved to `tasks.json`.

---

### Suggestion 4 – Shared Numeric Index Validation (`get_valid_task_index`)

**AI suggestion:** Create one reusable helper function `get_valid_task_index(tasks, prompt)` for both `complete_task()` and `delete_task()` using `try/except ValueError` and range checking.

**What the code does:** The helper prompts for a task number, attempts `int(raw_input)`, and catches `ValueError` if the user types letters or symbols. It then checks `task_number < 1 or task_number > len(tasks)`. Only valid numbers return `task_number - 1` (the 0-based list index); invalid inputs print an explanation and return `None`.

**Why I accepted it:** Both marking a task complete and deleting a task need the exact same validation. Sharing one helper avoids duplicate code and protects the app from `ValueError` and `IndexError` crashes.

**How I verified it:** Entered `"abc"` (non-numeric) and `"99"` (out of range) when prompted for a task number, and confirmed the app displayed clear error messages and stayed running.

---

### Suggestion 5 – Completion Status Toggle and Safe Deletion (`complete_task`, `delete_task`)

**AI suggestion:** Store `"completed"` as a boolean inside each task dictionary for `complete_task()`, and remove deleted items with `tasks.pop(index)` in `delete_task()`, saving after each change.

**What the code does:** Both functions first check `if not tasks:` to display a friendly message if there are no tasks. Otherwise, `complete_task()` checks if the chosen task is already done; if not, it sets `tasks[index]["completed"] = True` and saves. `delete_task()` removes the task at `index` using `tasks.pop(index)`, saves the updated list, and prints the deleted task's title.

**Why I accepted it:** Checking for an empty list before prompting prevents unnecessary input steps, and saving immediately after every modification ensures data is never lost if the program closes unexpectedly.

**How I verified it:** Added two tasks, marked task `1` as completed (`[Pending]` changed to `[Done]`), deleted task `2`, and verified `tasks.json` matched the remaining task.

---

### Suggestion 6 – Graceful File and Input Exception Handling (`load_tasks`, `save_tasks`, `main`)

**AI suggestion:** Wrap JSON file reading/writing in `try/except (json.JSONDecodeError, OSError)` and wrap `input()` in `main()` with `try/except (EOFError, KeyboardInterrupt)`.

**What the code does:** If `tasks.json` is unreadable or contains corrupted JSON, `load_tasks()` prints a warning and starts with `[]` instead of crashing. If `Ctrl+C` or `EOF` occurs at the menu prompt, `main()` prints a clean exit message and breaks out of the loop.

**Why I accepted it:** Beginner CLI tools often crash when files are edited manually or when `Ctrl+C` is pressed. Handling these exceptions keeps the user experience predictable and safe.

**How I verified it:** Tested corrupted JSON handling and clean exit behavior across test runs without unhandled exceptions.
