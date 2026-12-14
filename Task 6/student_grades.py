"""Student Grade Management Program (Final Verified Version)."""

import math


def get_student_name() -> str:
    """Prompt for a non-empty student name."""
    while True:
        name = input("Enter student name: ").strip()
        if name:
            return name
        print("Student name cannot be empty. Please enter a valid name.")


def get_subject_marks(subjects: list[str]) -> list[float]:
    """Collect validated numeric marks (0 to 100) for each subject."""
    marks: list[float] = []
    for subject in subjects:
        while True:
            raw_value = input(f"Enter mark for {subject} (0-100): ").strip()
            if not raw_value:
                print("Input cannot be empty. Please enter a numeric mark between 0 and 100.")
                continue
            try:
                mark = float(raw_value)
            except ValueError:
                print("Invalid input. Please enter a numeric mark between 0 and 100.")
                continue

            if math.isnan(mark) or math.isinf(mark) or mark < 0 or mark > 100:
                print("Mark out of range. Please enter a value between 0 and 100.")
                continue

            marks.append(mark)
            break
    return marks


def calculate_average(marks: list[float]) -> float:
    """Calculate the arithmetic average of the student's marks."""
    if not marks:
        raise ValueError("Cannot calculate average of an empty marks list.")
    return sum(marks) / len(marks)


def assign_grade(average: float) -> str:
    """Assign a letter grade based on inclusive boundary thresholds."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def display_result(
    student_name: str, subjects: list[str], marks: list[float], average: float, grade: str
) -> None:
    """Display the student's marks, average, and final grade."""
    print("\n=== Student Grade Report ===")
    print(f"Student Name: {student_name}")
    for subject, mark in zip(subjects, marks):
        print(f"  {subject}: {mark:.2f}")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")


def main() -> None:
    """Run the Student Grade Management Program."""
    subjects = ["Math", "Science", "English"]
    print("=== Student Grade Management Program ===")
    try:
        student_name = get_student_name()
        marks = get_subject_marks(subjects)
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled or incomplete. Exiting program.")
        return

    average = calculate_average(marks)
    grade = assign_grade(average)
    display_result(student_name, subjects, marks, average, grade)


if __name__ == "__main__":
    main()
