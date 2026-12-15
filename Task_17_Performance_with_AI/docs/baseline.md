# Baseline Performance Report – Task 17

Measured with `benchmark.py` (`time.perf_counter`, 7-run median) and `tracemalloc` on seeded inputs (`seed=42`). Full `cProfile` output is in [`docs/profile_before.txt`](./profile_before.txt).

## Baseline Measurements

| Function | Input Size | 7-Run Median Time (s) | Peak Traced Memory (KB) |
| :--- | :---: | :---: | :---: |
| `find_duplicates` | 200 | 0.000471 | 0.5 |
| `find_duplicates` | 800 | 0.009710 | 2.0 |
| `find_duplicates` | 2000 | 0.060017 | 4.9 |
| `word_frequency` | 500 words | 0.001577 | 63.1 |
| `word_frequency` | 2000 words | 0.026073 | 250.3 |
| `word_frequency` | 5000 words | 0.159667 | 633.0 |
| `top_k_pairs_sum` | 200 | 0.016668 | 3271.9 |
| `top_k_pairs_sum` | 600 | 0.122292 | 16895.1 |
| `top_k_pairs_sum` | 1200 | 0.771785 | 101322.1 |

## Key Bottlenecks Identified via `cProfile`

1. **`top_k_pairs_sum` (`1.279s` cumulative):** Appends `527,795` valid pairs into a giant list (~101 MB peak memory) and runs `list.sort()` with a Python lambda key (`0.151s` in `<lambda>` alone).
2. **`word_frequency` (`0.175s` cumulative):** Calls `list.count()` `1,612` times over a `5,000`-word list (`0.123s`) and rebuilds the string via repeated `+=` concatenation.
3. **`find_duplicates` (`0.148s` cumulative):** Nested `O(n^2)` loop plus `items[i] not in duplicates` linear scan.
