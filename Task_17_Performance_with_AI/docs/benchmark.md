# Before vs. After Benchmark Report – Task 17

Measured with `time.perf_counter` (7-run median) and `tracemalloc` peak memory.

| Function | Input Size | Slow Median (s) | Optimised Median (s) | Speedup | Slow Peak (KB) | Optimised Peak (KB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `find_duplicates` | 200 | 0.000458 | 0.000035 | **12.9x** | 0.5 | 7.9 |
| `find_duplicates` | 800 | 0.008958 | 0.000099 | **90.4x** | 2.0 | 38.7 |
| `find_duplicates` | 2000 | 0.058783 | 0.000304 | **193.3x** | 4.9 | 94.3 |
| `word_frequency` | 500 | 0.001637 | 0.000186 | **8.8x** | 63.1 | 63.1 |
| `word_frequency` | 2000 | 0.026187 | 0.000734 | **35.7x** | 250.3 | 250.3 |
| `word_frequency` | 5000 | 0.151718 | 0.002098 | **72.3x** | 633.0 | 633.0 |
| `top_k_pairs_sum` | 200 | 0.013081 | 0.000382 | **34.3x** | 3271.9 | 79.6 |
| `top_k_pairs_sum` | 600 | 0.092946 | 0.001356 | **68.5x** | 16895.1 | 421.2 |
| `top_k_pairs_sum` | 1200 | 0.777028 | 0.003164 | **245.6x** | 101322.1 | 1103.5 |

![Before vs After Speedup Chart](./benchmark_chart.png)
