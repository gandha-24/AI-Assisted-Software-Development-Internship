"""Student Task Tracker - A beginner-friendly CLI app to manage study tasks."""

import json
from pathlib import Path

# Always store tasks.json inside the Task 3 folder alongside this script.
TASKS_FILE = Path(__file__).resolve().parent / "tasks.json"


def load_tasks(file_path: Path = TASKS_FILE) -> list[dict]:
    """Load saved study tasks from a local JSON file."""
    if not file_path.exists():
        return []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Warning: Could not read saved tasks ({error}). Starting with an empty list.")
        return []

    if not isinstance(data, list):
        print("Warning: Saved task data was not a list. Starting with an empty list.")
        return []

    valid_tasks = []
    for item in data:
        if (
            isinstance(item, dict)
            and isinstance(item.get("title"), str)
            and isinstance(item.get("completed"), bool)
        ):
            valid_tasks.append({"title": item["title"], "completed": item["completed"]})
    return valid_tasks


def save_tasks(tasks: list[dict], file_path: Path = TASKS_FILE) -> bool:
    """Save the current list of study tasks to the JSON file."""
    try:
        with file_path.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2)
        return True
    except OSError as error:
        print(f"Error: Could not save tasks ({error}).")
        return False


def display_tasks(tasks: list[dict]) -> None:
    """Display all study tasks with their numbers and completion status."""
    if not tasks:
        print("\nNo study tasks yet. Choose option 1 to add your first task.")
        return

    print("\nYour Study Tasks:")
    print("-" * 40)
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{index}. [{status}] {task['title']}")
    print("-" * 40)


def get_valid_task_index(tasks: list[dict], prompt: str) -> int | None:
    """Prompt the user for a task number and validate it safely."""
    raw_input = input(prompt).strip()

    try:
        task_number = int(raw_input)
    except ValueError:
        print("Invalid input. Please enter a valid numeric task number.")
        return None

    if task_number < 1 or task_number > len(tasks):
        print(f"Task number out of range. Please choose a number between 1 and {len(tasks)}.")
        return None

    return task_number - 1


def add_task(tasks: list[dict]) -> None:
    """Prompt for a task title, validate it is not empty, and save it."""
    title = input("Enter study task name: ").strip()

    if not title:
        print("Task name cannot be empty. Please enter a study task.")
        return

    tasks.append({"title": title, "completed": False})
    if save_tasks(tasks):
        print(f"Added task: '{title}'")


def complete_task(tasks: list[dict]) -> None:
    """Mark a selected task as completed and save the updated list."""
    if not tasks:
        print("\nNo tasks available to mark as completed.")
        return

    display_tasks(tasks)
    index = get_valid_task_index(tasks, "Enter the task number to mark as completed: ")
    if index is None:
        return

    if tasks[index]["completed"]:
        print(f"Task '{tasks[index]['title']}' is already marked as completed.")
        return

    tasks[index]["completed"] = True
    if save_tasks(tasks):
        print(f"Marked as completed: '{tasks[index]['title']}'")


def delete_task(tasks: list[dict]) -> None:
    """Delete a selected task by number and save the updated list."""
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    display_tasks(tasks)
    index = get_valid_task_index(tasks, "Enter the task number to delete: ")
    if index is None:
        return

    removed_task = tasks.pop(index)
    if save_tasks(tasks):
        print(f"Deleted task: '{removed_task['title']}'")


def show_menu() -> None:
    """Print the main application menu."""
    print("\n=== Student Task Tracker ===")
    print("1. Add a new study task")
    print("2. Display all tasks")
    print("3. Mark a task as completed")
    print("4. Delete a task")
    print("5. Exit")


def main() -> None:
    """Run the interactive Student Task Tracker menu loop."""
    tasks = load_tasks()
    print("Welcome to Student Task Tracker!")
    if tasks:
        print(f"Loaded {len(tasks)} saved task(s) from {TASKS_FILE.name}.")
    else:
        print("No saved tasks found. Starting fresh.")

    while True:
        show_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Student Task Tracker. Goodbye!")
            break

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            display_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye! Your tasks are saved.")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
