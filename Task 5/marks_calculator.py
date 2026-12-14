"""Beginner-friendly module for calculating the arithmetic average of marks."""


def calculate_average(marks: list[int | float]) -> float:
    """Return the arithmetic average of a non-empty list of numeric marks.

    Args:
        marks: A list containing numeric values (int or float, excluding bool).

    Returns:
        The arithmetic mean of all marks as a float.

    Raises:
        TypeError: If marks is not a list, or if any item is a bool or non-numeric.
        ValueError: If the marks list is empty.
    """
    if not isinstance(marks, list):
        raise TypeError("marks must be a list of numbers.")

    if len(marks) == 0:
        raise ValueError("marks list cannot be empty.")

    total = 0.0
    for mark in marks:
        # Check bool explicitly because bool is a subclass of int in Python.
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise TypeError(
                f"Invalid mark {mark!r}: all marks must be int or float, not bool or non-numeric."
            )
        total += mark

    return total / len(marks)


if __name__ == "__main__":
    sample_marks = [85, 90, 78, 92]
    average = calculate_average(sample_marks)
    print(f"Marks: {sample_marks}")
    print(f"Average: {average:.2f}")
