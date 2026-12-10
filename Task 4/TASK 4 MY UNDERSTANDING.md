# Task 4 – My Understanding of `sorts/bubble_sort.py`

> **Draft Notice:** This document is a **draft prepared for my personal review and editing**. I should read `sorts/bubble_sort.py`, confirm each step in my own words, and update any parts reflecting my own learning experience before final submission.

---

## Overall Purpose

The file `sorts/bubble_sort.py` from `TheAlgorithms/Python` shows two ways to sort a list of items from smallest to largest using the **bubble sort** algorithm:

1. An **iterative** version (`bubble_sort_iterative`) that uses nested `for` loops.
2. A **recursive** version (`bubble_sort_recursive`) that uses a single `for` loop and calls itself again until no more swaps happen.

Think of bubble sort like organizing numbered cards on a table from left to right: you compare two neighboring cards at a time, swap them if the right card is smaller than the left card, and repeat passes until an entire pass finishes with zero swaps. After each full pass, the largest remaining number "bubbles" up to its final position at the right end of the list.

---

## How Execution Begins

When someone runs `sorts/bubble_sort.py` directly, Python first reads the `Comparable` rule (which simply means "items that can be compared using `<`") and defines the two sorting functions without running them yet.

Execution starts inside `if __name__ == "__main__":` (line 150):
1. First, `doctest.testmod()` runs all the example test cases written inside the function docstrings.
2. Next, the script generates a random list of 100 unique numbers between `-50` and `49`.
3. It uses `timeit` to measure how long `bubble_sort_iterative` takes to sort a copy (`unsorted[:]`) 10,000 times, then prints the sorted numbers and total time.
4. Finally, it generates a fresh random list of 100 numbers and repeats the benchmark and print steps for `bubble_sort_recursive`.

---

## How Important Functions Work Together and How Data Moves

- **`Comparable` (lines 4–5):** Tells type checkers that any list passed into either function must contain elements that can be compared with `<` (like integers, floats, or strings—but not a mix of `int` and `str`, which throws a `TypeError`).
- **`bubble_sort_iterative(collection)` (lines 8–79):**
  - Measures `length = len(collection)`.
  - Uses an outer loop `i` counting down from `length - 1` to `0`, and an inner loop `j` from `0` to `i - 1`.
  - Compares `collection[j + 1] < collection[j]`, swaps them directly inside the same list (`collection`), and sets `swapped = True`.
  - If `swapped` stays `False` for an entire pass, `break` stops the function early and returns `collection`.
- **`bubble_sort_recursive(collection)` (lines 82–147):**
  - Also starts with `swapped = False` and loops `i` from `0` to `length - 2` (`range(length - 1)`).
  - Swaps any adjacent pair where `collection[i + 1] < collection[i]` and sets `swapped = True`.
  - At the end of the pass, if `swapped` is `False`, it stops and returns `collection`. Otherwise, it calls `bubble_sort_recursive(collection)` again on the updated list.

Because both functions modify `collection` **in place**, the data does not get copied into a brand-new list inside the sort functions. That is why the benchmark uses `unsorted[:]`—passing a slice copy ensures every `timeit` run starts with the original unsorted list instead of an already-sorted one.

---

## Iterative vs. Recursive Bubble Sort

| Aspect | Iterative (`bubble_sort_iterative`) | Recursive (`bubble_sort_recursive`) |
| :--- | :--- | :--- |
| **How passes repeat** | Uses an outer `for` loop (`reversed(range(length))`) | Calls itself again if `swapped` is `True` |
| **Comparison range per pass** | Shrinks each pass (`range(i)`), skipping sorted items at the end | Always checks `range(length - 1)` on every call |
| **Extra memory / stack** | `O(1)` extra space (no extra call stack) | Uses `O(n)` call-stack frames in the worst case |
| **Large list safety** | Works on large lists without recursion errors | Can hit Python's recursion limit on large unsorted lists |

---

## Step-by-Step Walkthrough with Input `[5, 3, 2]`

### Iterative Version (`bubble_sort_iterative([5, 3, 2])`)
Here `length = 3`, so `i` takes values `2`, `1`, and `0`.

- **Start:** `[5, 3, 2]`
- **Pass 1 (`i = 2`, `j` checks `0` and `1`, `swapped = False`):**
  - `j = 0`: Is `3 < 5`? Yes -> swap -> **`[3, 5, 2]`**, `swapped = True`
  - `j = 1`: Is `2 < 5`? Yes -> swap -> **`[3, 2, 5]`**, `swapped = True`
  - End of Pass 1: `swapped` is `True`, so continue. (`5` is now in its final spot at the end.)
- **Pass 2 (`i = 1`, `j` checks only `0`, `swapped = False`):**
  - `j = 0`: Is `2 < 3`? Yes -> swap -> **`[2, 3, 5]`**, `swapped = True`
  - End of Pass 2: `swapped` is `True`, so continue.
- **Pass 3 (`i = 0`, `range(0)` runs 0 times, `swapped = False`):**
  - `not swapped` is `True` -> `break`.
- **Result returned:** `[2, 3, 5]`

### Recursive Version (`bubble_sort_recursive([5, 3, 2])`)
Here `length = 3`, so every call loops `i` through `0` and `1` (`range(2)`).

- **Start:** `[5, 3, 2]`
- **Call 1 (`swapped = False`):**
  - `i = 0`: `3 < 5` -> swap -> **`[3, 5, 2]`**, `swapped = True`
  - `i = 1`: `2 < 5` -> swap -> **`[3, 2, 5]`**, `swapped = True`
  - `swapped` is `True` -> calls `bubble_sort_recursive([3, 2, 5])`.
- **Call 2 (`swapped = False`):**
  - `i = 0`: `2 < 3` -> swap -> **`[2, 3, 5]`**, `swapped = True`
  - `i = 1`: `5 < 3` -> No (no swap)
  - `swapped` is `True` -> calls `bubble_sort_recursive([2, 3, 5])`.
- **Call 3 (`swapped = False`):**
  - `i = 0`: `3 < 2` -> No
  - `i = 1`: `5 < 3` -> No
  - `swapped` is `False` -> base case reached!
- **Result returned:** `[2, 3, 5]`

---

## What Was Harder to Understand at First (Draft Points to Review)

- Why the function signature had `[T: Comparable]` and `Protocol` at the top—this is Python 3.12+ static type hinting to ensure list elements support `<`, rather than something that changes how sorting runs.
- Why `bubble_sort_iterative` used `reversed(range(length))` instead of `range(length)`—counting downward makes `i` smaller on each pass so the inner loop `range(i)` automatically skips elements already sorted at the end.
- Why `timeit` wrote `unsorted[:]` instead of `unsorted`—because the sort mutates the list in place, slicing creates a fresh copy for every timed run.

---

## What I Learned After Analysing the Code

- How the `swapped` boolean flag makes bubble sort stop early in `O(n)` time when a list is already sorted.
- How iterative and recursive versions of the same algorithm can return the same output while behaving differently under the hood (shrinking bounds vs. full passes + call stack usage).
- How real open-source repositories use docstrings, `doctest`, type hints, and `timeit` together to document, test, and benchmark code in a single file.
