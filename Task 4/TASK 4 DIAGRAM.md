# Task 4 – Execution Flow Diagrams (`sorts/bubble_sort.py`)

This document contains two Mermaid flowcharts illustrating the exact execution flow of `bubble_sort_iterative` (lines 8–79) and `bubble_sort_recursive` (lines 82–147) in [`sorts/bubble_sort.py`](https://github.com/TheAlgorithms/Python/blob/master/sorts/bubble_sort.py).

---

## 1. Iterative Bubble Sort (`bubble_sort_iterative`)

```mermaid
flowchart TD
    A["Start: bubble_sort_iterative(collection)"] --> B["length = len(collection)"]
    B --> C["Outer loop: next i in reversed(range(length))"]
    C --> D{"More values of i?"}
    D -- "No (empty list)" --> Z["Return collection"]
    D -- "Yes" --> E["Set swapped = False"]
    E --> F["Inner loop: next j in range(i)"]
    F --> G{"More values of j?"}
    G -- "Yes" --> H{"Is collection[j + 1] < collection[j]?"}
    H -- "Yes" --> I["Set swapped = True and swap collection[j], collection[j + 1]"]
    I --> F
    H -- "No" --> F
    G -- "No (pass finished)" --> J{"Is swapped False?"}
    J -- "Yes (already sorted)" --> K["break out of outer loop"]
    K --> Z
    J -- "No (at least one swap)" --> C
```

---

## 2. Recursive Bubble Sort (`bubble_sort_recursive`)

```mermaid
flowchart TD
    A["Start: bubble_sort_recursive(collection)"] --> B["length = len(collection)"]
    B --> C["Set swapped = False"]
    C --> D["Loop: next i in range(length - 1)"]
    D --> E{"More values of i? (False if length <= 1)"}
    E -- "Yes" --> F{"Is collection[i + 1] < collection[i]?"}
    F -- "Yes" --> G["Swap collection[i], collection[i + 1] and set swapped = True"]
    G --> D
    F -- "No" --> D
    E -- "No (pass finished)" --> H{"Is swapped False?"}
    H -- "Yes (base case: sorted)" --> I["Return collection"]
    H -- "No (at least one swap)" --> J["Recursive call: bubble_sort_recursive(collection)"]
    J --> I
```
