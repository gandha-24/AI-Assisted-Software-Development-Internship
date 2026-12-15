Done means three deliberately slow Python functions are profiled, 9 AI-suggested optimisations are tested and benchmarked, only correct and meaningfully faster (>10%) improvements are kept in `optimised/optimised_functions.py`, and all 600+ correctness checks and benchmarks pass on a fresh clone.

## What this does

`slow/slow_functions.py` provides three `O(n^2)` baseline functions (`find_duplicates`, `word_frequency`, `top_k_pairs_sum`). Nine candidate optimisations in `candidates/` were evaluated in [`docs/CANDIDATES.md`](./docs/CANDIDATES.md), and the 3 winning implementations were promoted one per commit into `optimised/optimised_functions.py`.

## How to run it

From the repository root in Windows PowerShell (after cloning):

```powershell
cd Task_17_Performance_with_AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
python benchmark.py
```

## Headline Results

| Function (Largest Size) | Slow Median (s) | Optimised Median (s) | Speedup | Peak Memory Change |
| :--- | :---: | :---: | :---: | :--- |
| `find_duplicates` (`n=2000`) | 0.058783 | 0.000304 | **193.3x** | 4.9 KB -> 94.3 KB |
| `word_frequency` (`n=5000`) | 0.151718 | 0.002098 | **72.3x** | 633.0 KB -> 633.0 KB |
| `top_k_pairs_sum` (`n=1200`) | 0.777028 | 0.003164 | **245.6x** | 101322.1 KB -> 1103.5 KB |

Full per-size timings are in [`docs/benchmark.md`](./docs/benchmark.md), profiles in [`docs/profile_before.txt`](./docs/profile_before.txt) and [`docs/profile_after.txt`](./docs/profile_after.txt), and final test/benchmark output in [`docs/output.txt`](./docs/output.txt).

## Output evidence

![Before vs After Speedup Chart](./docs/benchmark_chart.png)

## Rejected Optimisations (6 of 9 Rejected)

- **`c02_dup_set_wrong_order` (REJECT – Wrong):** Returned `[1, 2]` instead of `[2, 1]` on `[2, 1, 1, 2]` because second-occurrence `set` tracking loses first-occurrence order.
- **`c03_dup_lru_cache` (REJECT – Not faster):** Initial benchmark hit the warm `@lru_cache` (`4190x`), but clearing cache between runs showed `1.00x` (`0.0560s` vs `0.0562s`) plus `tuple(items)` memory overhead.
- **`c05_freq_dict_plus_equals` (REJECT – Superseded):** Fast on 5,000 words, but kept `+=` string concatenation; `c04` (`Counter` + `str.join`) is cleaner and scales better.
- **`c06_freq_multiprocess` (REJECT – Slower):** `multiprocessing.Pool` took `0.3605s` vs `0.1452s` (`0.40x`) due to Windows process-spawn and IPC overhead.
- **`c08_pairs_list_comp_tweak` (REJECT – Slower):** List comprehension micro-tweak ran at `0.7615s` vs `0.7034s` (`0.92x`) and still allocated ~101 MB (`O(n^2)`).
- **`c09_pairs_set_wrong_duplicates` (REJECT – Wrong):** `set(numbers)` dropped valid duplicate pairs, failing on `([5, 5, 5, 5], 10, 5)`.

## Big-O Reasoning vs. Measured Results

Big-O analysis tells us how runtime grows asymptotically (`O(n^2)` vs `O(n log n)` or `O(n)`), which correctly predicted huge wins for `c01`, `c04`, and `c07` as `n` scaled up. However, Big-O alone cannot predict constant factors, Python interpreter overhead, or Windows process-spawn costs: `c06` (`multiprocessing`) and `c03` (`@lru_cache`) sounded clever on paper, yet real `time.perf_counter` measurements proved `c06` was **2.5x slower** and `c03` gave **zero speedup** on cold inputs.

## How I used AI

- The AI agent in **Antigravity** drafted `slow/slow_functions.py`, `data_gen.py`, `benchmark.py`, 9 candidates in `candidates/`, and `tests/test_correctness.py`.
- I caught two real issues during evaluation: (1) `c03_dup_lru_cache` initially faked a `4190x` speedup by hitting the same cached list 7 times in `benchmark.py`, so I fixed `evaluate_candidates.py` to clear the cache per repetition; and (2) `c09` triggered an empty `AssertionError` until I added explicit failing-input messages in `tests/test_correctness.py`.

## Key decisions

- Used 7 repetitions with `statistics.median` instead of single-run timings or means to reduce OS scheduling noise.
- Enforced 200+ seeded random tests + edge cases before benchmarking speed so fast-but-wrong candidates (`c02`, `c09`) were rejected automatically.
- Chose `bisect_right` + `k`-window in `c07` to cut `top_k_pairs_sum` peak memory from ~101 MB to ~1.1 MB.

## What I learned

<!-- Edit in your own words before submitting -->

- Profiling with `cProfile` and `tracemalloc` before optimising immediately points to the real bottleneck (~101 MB pair list in `top_k_pairs_sum`).
- Fast-but-wrong AI suggestions (`set()` losing order or dropping duplicates) look convincing until tested against 200+ random and edge cases.
- `@lru_cache` can mislead benchmarks if the benchmark calls the function with identical arguments in a loop without clearing the cache.
- Adding `multiprocessing` to small/medium Python workloads on Windows makes code significantly slower because of process creation overhead.
- Algorithmic improvements (`O(n^2)` -> `O(n log n)`) beat syntax micro-tweaks (`c08` list comprehension) by orders of magnitude.

## One thing I would do differently next time

Use a generator of distinct seeded inputs inside `benchmark.py` by default so memoization decorators like `@lru_cache` can never skew multi-repetition timings.

## Done Checklist

- [x] [`slow/slow_functions.py`](./slow/slow_functions.py) implements 3 deliberately slow baseline functions + [`data_gen.py`](./data_gen.py)
- [x] [`tests/test_correctness.py`](./tests/test_correctness.py) tests 200+ seeded random inputs per function + edge cases
- [x] [`docs/baseline.md`](./docs/baseline.md) and [`docs/profile_before.txt`](./docs/profile_before.txt) record baseline timings, memory, and `cProfile`
- [x] 9 candidates in `candidates/` evaluated in [`docs/CANDIDATES.md`](./docs/CANDIDATES.md)
- [x] Only the 3 verified winners promoted one per commit into [`optimised/optimised_functions.py`](./optimised/optimised_functions.py)
- [x] [`docs/benchmark.md`](./docs/benchmark.md), [`docs/benchmark_chart.png`](./docs/benchmark_chart.png), [`docs/profile_after.txt`](./docs/profile_after.txt), and [`docs/output.txt`](./docs/output.txt) saved; fresh-clone check passes
