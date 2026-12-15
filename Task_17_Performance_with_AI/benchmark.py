"""Benchmarking, cProfile, and tracemalloc runner for Task 17."""

import cProfile
import io
from pathlib import Path
import pstats
import statistics
import time
import tracemalloc
from typing import Any, Callable

from data_gen import generate_int_list, generate_pairs_input, generate_text
from slow import slow_functions

try:
    from optimised import optimised_functions
except ImportError:
    optimised_functions = None

SIZES_LIST = [200, 800, 2000]
SIZES_TEXT = [500, 2000, 5000]
REPS = 7


def measure_median_and_memory(fn: Callable[..., Any], *args: Any, reps: int = REPS) -> tuple[float, float]:
    """Measure median execution time (seconds) across reps and peak memory (KB)."""
    timings: list[float] = []
    for _ in range(reps):
        t0 = time.perf_counter()
        fn(*args)
        t1 = time.perf_counter()
        timings.append(t1 - t0)

    tracemalloc.start()
    fn(*args)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return statistics.median(timings), peak_bytes / 1024.0


def profile_suite(module: Any) -> str:
    """Profile one run on largest sizes using cProfile."""
    nums = generate_int_list(2000, seed=42)
    text = generate_text(5000, seed=42)
    p_nums, target = generate_pairs_input(1200, seed=42)

    profiler = cProfile.Profile()
    profiler.enable()
    module.find_duplicates(nums)
    module.word_frequency(text)
    module.top_k_pairs_sum(p_nums, target, 5)
    profiler.disable()

    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumtime")
    stats.print_stats(20)
    return stream.getvalue()


def run_baseline() -> list[dict[str, Any]]:
    """Run baseline timings across 3 sizes for each slow function."""
    rows: list[dict[str, Any]] = []
    for size in SIZES_LIST:
        data = generate_int_list(size, seed=42)
        med, peak_kb = measure_median_and_memory(slow_functions.find_duplicates, data)
        rows.append({"function": "find_duplicates", "size": size, "median_s": med, "peak_kb": peak_kb})

    for size in SIZES_TEXT:
        text = generate_text(size, seed=42)
        med, peak_kb = measure_median_and_memory(slow_functions.word_frequency, text)
        rows.append({"function": "word_frequency", "size": size, "median_s": med, "peak_kb": peak_kb})

    for size in [200, 600, 1200]:
        nums, target = generate_pairs_input(size, seed=42)
        med, peak_kb = measure_median_and_memory(slow_functions.top_k_pairs_sum, nums, target, 5)
        rows.append({"function": "top_k_pairs_sum", "size": size, "median_s": med, "peak_kb": peak_kb})

    return rows


def run_comparison() -> list[dict[str, Any]]:
    """Compare slow_functions against optimised_functions where available."""
    rows: list[dict[str, Any]] = []
    if optimised_functions is None:
        return rows

    configs = [
        ("find_duplicates", SIZES_LIST, lambda n: (generate_int_list(n, seed=42),)),
        ("word_frequency", SIZES_TEXT, lambda n: (generate_text(n, seed=42),)),
        ("top_k_pairs_sum", [200, 600, 1200], lambda n: (*generate_pairs_input(n, seed=42), 5)),
    ]
    for fn_name, sizes, arg_fn in configs:
        slow_fn = getattr(slow_functions, fn_name)
        opt_fn = getattr(optimised_functions, fn_name, None)
        if opt_fn is None:
            continue
        for size in sizes:
            args = arg_fn(size)
            slow_med, slow_kb = measure_median_and_memory(slow_fn, *args)
            opt_med, opt_kb = measure_median_and_memory(opt_fn, *args)
            speedup = slow_med / opt_med if opt_med > 0 else float("inf")
            rows.append(
                {
                    "function": fn_name,
                    "size": size,
                    "slow_s": slow_med,
                    "opt_s": opt_med,
                    "speedup": speedup,
                    "slow_kb": slow_kb,
                    "opt_kb": opt_kb,
                }
            )
    return rows


if __name__ == "__main__":
    docs_dir = Path(__file__).resolve().parent / "docs"
    docs_dir.mkdir(exist_ok=True)
    if optimised_functions is None or not any(
        hasattr(optimised_functions, name)
        for name in ("find_duplicates", "word_frequency", "top_k_pairs_sum")
    ):
        baseline_rows = run_baseline()
        print("=== BASELINE BENCHMARK (7-run median) ===")
        for r in baseline_rows:
            print(f"{r['function']:18s} | size={r['size']:5d} | median={r['median_s']:.6f}s | peak={r['peak_kb']:.1f} KB")
    else:
        comp_rows = run_comparison()
        print("=== BEFORE vs AFTER BENCHMARK (7-run median) ===")
        for r in comp_rows:
            print(
                f"{r['function']:18s} | size={r['size']:5d} | slow={r['slow_s']:.6f}s | opt={r['opt_s']:.6f}s | speedup={r['speedup']:.1f}x"
            )
