**Definition of Done:** Select a real open-source Python file (`sorts/bubble_sort.py`), analyze its logic line by line with AI assistance, write an independent beginner-friendly explanation and Mermaid flowcharts, verify where the AI explanation was wrong or vague, and document all findings clearly inside `Task 4/`.

# Task 4 – Explain Unfamiliar Code

## Task Overview

This assignment focuses on reading and understanding an unfamiliar open-source Python file instead of blindly trusting AI summaries. Using `sorts/bubble_sort.py` from `TheAlgorithms/Python`, I documented a section-by-section AI explanation, drafted an independent beginner-friendly walkthrough (including a step-by-step trace on `[5, 3, 2]`), created Mermaid execution flowcharts, and verified every AI claim against the actual source code.

---

## Selected GitHub Repository and Source File

| Field | Details |
| :--- | :--- |
| **Project Name** | TheAlgorithms/Python |
| **Repository URL** | [https://github.com/TheAlgorithms/Python](https://github.com/TheAlgorithms/Python) |
| **Source File Path** | `sorts/bubble_sort.py` |
| **Original Source File** | [bubble_sort.py on GitHub](https://github.com/TheAlgorithms/Python/blob/master/sorts/bubble_sort.py) |
| **Raw Source URL** | [raw.githubusercontent.com/.../sorts/bubble_sort.py](https://raw.githubusercontent.com/TheAlgorithms/Python/master/sorts/bubble_sort.py) |
| **License** | MIT License ([LICENSE.md](https://github.com/TheAlgorithms/Python/blob/master/LICENSE.md)) |
| **Total Lines** | 174 lines |

---

## Why This File Was Selected

`sorts/bubble_sort.py` is small enough (174 lines) to read completely in one sitting, while still containing real-world Python concepts that are valuable for a beginner to analyze:
- Static type protocols (`Comparable`) and Python 3.12+ generic syntax (`[T: Comparable]`).
- Both **iterative** (`bubble_sort_iterative`) and **recursive** (`bubble_sort_recursive`) implementations of the same algorithm.
- Conditionals, loops, in-place swapping, and an early-exit `swapped` flag.
- Automated `doctest` examples and `timeit` benchmarking inside `if __name__ == "__main__":`.

---

## Explanation of the Source Code

1. **`Comparable` Protocol (Lines 1–5):** Imports `Any` and `Protocol` from `typing` and defines a `Comparable` protocol requiring `__lt__` (`<`). Any list items that can be compared with `<` satisfy this constraint.
2. **`bubble_sort_iterative` (Lines 8–79):** Sorts a list in place in ascending order. Its outer loop counts down via `reversed(range(length))`, shrinking the inner loop bound `range(i)` after each pass as the largest elements settle at the end. It resets `swapped = False` each pass and breaks early if no swaps occur.
3. **`bubble_sort_recursive` (Lines 82–147):** Performs a single pass over `range(length - 1)`, swapping adjacent out-of-order pairs and setting `swapped = True`. If `swapped` is `False`, recursion stops and returns `collection`; otherwise it calls `bubble_sort_recursive(collection)` again.
4. **`if __name__ == "__main__"` Block (Lines 150–173):** Runs `doctest.testmod()` to verify all docstring examples, then benchmarks both functions over `10_000` runs on 100-element random lists using `timeit` and `unsorted[:]` slice copies.

---

## Iterative vs. Recursive Comparison

| Feature | `bubble_sort_iterative` (Lines 8–79) | `bubble_sort_recursive` (Lines 82–147) |
| :--- | :--- | :--- |
| **Control Flow** | Nested `for` loops (`reversed(range(length))` and `range(i)`) | Single `for` loop (`range(length - 1)`) + recursive self-call |
| **Pass Range Optimization** | Skips already-sorted tail elements on each pass | Re-checks all `length - 1` pairs on every recursive call |
| **Stopping Condition** | `if not swapped: break` | `return collection if not swapped else ...` |
| **Time Complexity** | `O(n)` best case; `O(n^2)` average/worst case | `O(n)` best case; `O(n^2)` average/worst case |
| **Space Complexity** | `O(1)` auxiliary (in-place) | `O(1)` auxiliary + `O(n)` worst-case recursion call stack |
| **Large Input Risk** | Safe from recursion limit | Can hit `RecursionError` on large unsorted lists (~1,000+ items) |

---

## Detailed Task Documents

- **AI Explanation Notes:** [TASK 4 AI EXPLANATION.md](./TASK%204%20AI%20EXPLANATION.md) — Line-by-line AI breakdown and verification checks.
- **My Understanding (Draft for Review):** [TASK 4 MY UNDERSTANDING.md](./TASK%204%20MY%20UNDERSTANDING.md) — Beginner-friendly explanation with a pass-by-pass trace on `[5, 3, 2]`.
- **Mermaid Diagrams:** [TASK 4 DIAGRAM.md](./TASK%204%20DIAGRAM.md) — Flowcharts for both `bubble_sort_iterative` and `bubble_sort_recursive`.

---

## AI Explanation Verification Summary

Checking the AI explanation against `sorts/bubble_sort.py` caught four vague or incomplete points (documented in full in [TASK 4 AI EXPLANATION.md](./TASK%204%20AI%20EXPLANATION.md#where-the-ai-explanation-was-wrong-or-vague)):

1. **Outer loop bounds (Lines 71–73):** Generic summaries miss why `reversed(range(length))` counts downward—so `i` shrinks the inner loop `range(i)` and skips already-sorted tail elements.
2. **Iterative vs. recursive work per pass (Line 73 vs. Line 142):** Even though both return the same sorted list, `bubble_sort_recursive` scans `range(length - 1)` on *every* recursive call instead of shrinking its upper bound.
3. **Why `unsorted[:]` is passed to `timeit` (Lines 161 & 169):** Because both functions sort **in place**, omitting `[:]` would sort `unsorted` on the first run and make the remaining 9,999 runs benchmark an already-sorted list.
4. **Python 3.12+ syntax and recursion limit (Lines 8, 82, 95):** `[T: Comparable]` requires Python 3.12+ (`SyntaxError` on Python 3.11 or earlier), and large unsorted lists can trigger `RecursionError` in `bubble_sort_recursive`.

---

## Screenshot

> **Manual Capture Required:** Open `TASK 4 DIAGRAM.md` (with Mermaid preview rendered) alongside `sorts/bubble_sort.py` or `TASK 4 AI EXPLANATION.md`, press **`Win + Shift + S`** (or use Windows Snipping Tool), and save the screenshot as `Task 4/assets/task4-code-analysis.png`.

![Task 4 Code Analysis](./assets/task4-code-analysis.png)

---

## What I Learned

- How to read an unfamiliar open-source Python file systematically from imports and type hints down to `if __name__ == "__main__":`.
- How the `swapped` flag enables early exit (`O(n)` best case) when a list is already sorted.
- Why subtle implementation details—like in-place mutation (`unsorted[:]`), loop bounds (`range(i)` vs. `range(length - 1)`), and Python 3.12 PEP 695 syntax—matter when verifying AI explanations.
- How Mermaid flowcharts make loop and recursion control flow easier to trace visually.

---

## AI Usage Disclosure

An AI assistant helped generate the initial section-by-section code explanation and draft documentation for `sorts/bubble_sort.py`. All explanations, line numbers, Mermaid diagrams, and edge-case notes were checked against the live raw source file from `TheAlgorithms/Python`. The personal understanding document ([TASK 4 MY UNDERSTANDING.md](./TASK%204%20MY%20UNDERSTANDING.md)) is marked as a draft for my final personal review before submission.

---

## References and License

- **Source File:** [TheAlgorithms/Python – `sorts/bubble_sort.py`](https://github.com/TheAlgorithms/Python/blob/master/sorts/bubble_sort.py)
- **Repository License:** [MIT License](https://github.com/TheAlgorithms/Python/blob/master/LICENSE.md)
- **Python Documentation:** [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol), [`doctest`](https://docs.python.org/3/library/doctest.html), [`timeit`](https://docs.python.org/3/library/timeit.html)
