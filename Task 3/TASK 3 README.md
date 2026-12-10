# Task 3 – Student Task Tracker (Read Before You Accept)

This task delivers a Python command-line Student Task Tracker built with reviewed AI suggestions, complete with explanation notes, verified test cases, and local JSON persistence.

---

## Project Overview

**Student Task Tracker** is a beginner-friendly Python CLI application that helps students add, view, complete, and delete daily study tasks while saving them automatically in a local JSON file (`tasks.json`).

For this assignment, every meaningful AI-generated code suggestion was reviewed, explained in plain English in [`TASK 3 AI NOTES.md`](./TASK%203%20AI%20NOTES.md), and tested before final acceptance.

---

## Features

- Add a new study task (prevents empty or whitespace-only names)
- Display all study tasks with `[Pending]` / `[Done]` status labels
- Mark a task as completed
- Delete a task by number
- Automatically save tasks to `Task 3/tasks.json`
- Automatically load saved tasks when the program starts
- Friendly handling of invalid menu choices, non-numeric or out-of-range task numbers, empty task lists, and unreadable JSON files

---

## Folder Structure

```text
Task 3/
├── task3_app.py
├── tasks.json              # Created automatically when tasks are saved
├── TASK 3 README.md
├── TASK 3 AI NOTES.md
├── TASK 3 TEST CASES.md
└── assets/
    └── task3-app-screenshot.png  # Add your captured terminal screenshot here
```

---

## Python Requirements

- **Python 3.10+** (tested on **Python 3.11.9**)
- Uses only the Python standard library (`json`, `pathlib`) — no external packages required.

---

## How to Run

From the repository root folder (`AI Assisted S. Dev`):

```powershell
python "Task 3/task3_app.py"
```

Or from inside the `Task 3` folder:

```powershell
cd "Task 3"
python task3_app.py
```

---

## Example Usage

```text
Welcome to Student Task Tracker!
No saved tasks found. Starting fresh.

=== Student Task Tracker ===
1. Add a new study task
2. Display all tasks
3. Mark a task as completed
4. Delete a task
5. Exit
Choose an option (1-5): 1
Enter study task name: Revise Python
Added task: 'Revise Python'

=== Student Task Tracker ===
1. Add a new study task
2. Display all tasks
3. Mark a task as completed
4. Delete a task
5. Exit
Choose an option (1-5): 2

Your Study Tasks:
----------------------------------------
1. [Pending] Revise Python
----------------------------------------
```

---

## Screenshot

> **Manual Capture Required:** Capture a real screenshot of `task3_app.py` running in your terminal (for example using `Win + Shift + S` or Windows Snipping Tool) and save it as `Task 3/assets/task3-app-screenshot.png` so the image below renders on GitHub.

![Student Task Tracker Screenshot](./assets/task3-app-screenshot.png)

---

## AI Suggestion Review & Testing

- **AI Suggestion Explanations:** Every accepted AI suggestion—including JSON storage, function organization, input validation, exception handling, completion tracking, and task deletion—is documented in [`TASK 3 AI NOTES.md`](./TASK%203%20AI%20NOTES.md).
- **Verified Test Results:** All test scenarios (valid task flows, invalid inputs, empty lists, corrupted JSON recovery, and restart persistence) are recorded in [`TASK 3 TEST CASES.md`](./TASK%203%20TEST%20CASES.md).

---

## What I Learned

- How to persist CLI application data across restarts using Python's `json` and `pathlib` modules.
- How splitting a program into small, single-purpose functions makes it easier to read and debug.
- Why validating inputs (empty strings, non-numeric values, and out-of-range indices) prevents common runtime crashes.
- Why developers must read, understand, and actually test every AI-generated suggestion instead of blindly accepting code.

---

## AI Usage Disclosure

An AI coding assistant helped generate the initial structure and suggestions for `task3_app.py` and the documentation drafts. I reviewed each code block, documented how it works in [`TASK 3 AI NOTES.md`](./TASK%203%20AI%20NOTES.md), and ran the application across all test cases in [`TASK 3 TEST CASES.md`](./TASK%203%20TEST%20CASES.md) before accepting the final code.
