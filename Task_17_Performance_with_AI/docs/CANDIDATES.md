# Optimisation Candidates Evaluation – Task 17

All 9 AI-suggested candidates in [`candidates/`](../candidates/) were tested against `slow/slow_functions.py` using [`evaluate_candidates.py`](../evaluate_candidates.py) (`time.perf_counter` 7-run median, `tracemalloc` peak memory, and 200+ random/edge correctness checks).

| Candidate | Target Function | Idea | Correctness | Base Time (s) | Candidate Time (s) | Speedup | Memory (Base -> Cand) | Decision | Reason |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `c01_dup_dict_first_index` | `find_duplicates` | Track first-seen index in `dict`, sort duplicate keys by first index | **PASS** | 0.056185 | 0.000280 | **200.37x** | 4.9 KB -> 94.3 KB | **KEEP** | Correct and >200x faster (`O(n log d)` vs `O(n^2)`) |
| `c02_dup_set_wrong_order` | `find_duplicates` | Append on second encounter using `seen` + `added` sets | **FAIL** (`[2, 1, 1, 2]`) | 0.056185 | 0.000152 | 370.37x | 4.9 KB -> 196.0 KB | **REJECT** | Wrong: returns `[1, 2]` instead of `[2, 1]` |
| `c03_dup_lru_cache` | `find_duplicates` | Wrap nested loop in `@lru_cache` with `tuple(items)` | **PASS** | 0.056185 | 0.056013 | 1.00x | 4.9 KB -> 24.6 KB | **REJECT** | Not faster on cold cache (`1.00x`) and adds tuple copy overhead |
| `c04_freq_counter_join` | `word_frequency` | Count with `collections.Counter` and build output with `"\n".join(...)` | **PASS** | 0.145227 | 0.003163 | **45.92x** | 633.0 KB -> 633.0 KB | **KEEP** | Correct, ~46x faster, and avoids quadratic `+=` string growth |
| `c05_freq_dict_plus_equals` | `word_frequency` | Manual `dict` counts + `+=` string concatenation | **PASS** | 0.145227 | 0.002728 | 53.24x | 633.0 KB -> 633.0 KB | **REJECT** | Slightly faster on 5k words, but keeps `+=` string concatenation anti-pattern; `c04` (`Counter` + `join`) is cleaner |
| `c06_freq_multiprocess` | `word_frequency` | Split words across 2 `multiprocessing.Pool` workers | **PASS** (sanity) | 0.145227 | 0.360527 | **0.40x** | 633.0 KB -> 873.7 KB | **REJECT** | Slower (~2.5x slower) due to Windows process-spawn and IPC overhead |
| `c07_pairs_sorted_two_pointers` | `top_k_pairs_sum` | Sort once and binary-search (`bisect_right`) top `k` partners per `r` | **PASS** | 0.703442 | 0.003110 | **226.22x** | 101322.1 KB -> 1103.5 KB | **KEEP** | Correct, >226x faster, and cuts peak memory by ~91x |
| `c08_pairs_list_comp_tweak` | `top_k_pairs_sum` | Rewrite brute-force loop as list comprehension | **PASS** | 0.703442 | 0.761463 | **0.92x** | 101322.1 KB -> 101322.2 KB | **REJECT** | Slower than baseline (`0.92x`) and still allocates ~101 MB (`O(n^2)`) |
| `c09_pairs_set_wrong_duplicates` | `top_k_pairs_sum` | Deduplicate `numbers` with `set()` before sorting/pairing | **FAIL** (`([5, 5, 5, 5], 10, 5)`) | 0.703442 | 0.002074 | 339.25x | 101322.1 KB -> 594.4 KB | **REJECT** | Wrong: drops valid pairs formed by duplicate numbers |
