"""Evaluate all 9 candidate optimisations for correctness, speed, and peak memory."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from benchmark import measure_median_and_memory
from candidates import (
    c01_dup_dict_first_index,
    c02_dup_set_wrong_order,
    c03_dup_lru_cache,
    c04_freq_counter_join,
    c05_freq_dict_plus_equals,
    c06_freq_multiprocess,
    c07_pairs_sorted_two_pointers,
    c08_pairs_list_comp_tweak,
    c09_pairs_set_wrong_duplicates,
)
from data_gen import generate_int_list, generate_pairs_input, generate_text
from slow import slow_functions
from tests.test_correctness import (
    check_find_duplicates_impl,
    check_top_k_pairs_impl,
    check_word_frequency_impl,
)


def main() -> None:
    dup_input = generate_int_list(2000, seed=42)
    text_input = generate_text(5000, seed=42)
    pairs_nums, pairs_target = generate_pairs_input(1200, seed=42)

    baselines = {
        "find_duplicates": measure_median_and_memory(slow_functions.find_duplicates, dup_input),
        "word_frequency": measure_median_and_memory(slow_functions.word_frequency, text_input),
        "top_k_pairs_sum": measure_median_and_memory(
            slow_functions.top_k_pairs_sum, pairs_nums, pairs_target, 5
        ),
    }

    candidates = [
        ("c01_dup_dict_first_index", "find_duplicates", c01_dup_dict_first_index.find_duplicates, check_find_duplicates_impl, (dup_input,), 7),
        ("c02_dup_set_wrong_order", "find_duplicates", c02_dup_set_wrong_order.find_duplicates, check_find_duplicates_impl, (dup_input,), 7),
        ("c03_dup_lru_cache", "find_duplicates", c03_dup_lru_cache.find_duplicates, check_find_duplicates_impl, (dup_input,), 7),
        ("c04_freq_counter_join", "word_frequency", c04_freq_counter_join.word_frequency, check_word_frequency_impl, (text_input,), 7),
        ("c05_freq_dict_plus_equals", "word_frequency", c05_freq_dict_plus_equals.word_frequency, check_word_frequency_impl, (text_input,), 7),
        ("c06_freq_multiprocess", "word_frequency", c06_freq_multiprocess.word_frequency, check_word_frequency_impl, (text_input,), 3),
        ("c07_pairs_sorted_two_pointers", "top_k_pairs_sum", c07_pairs_sorted_two_pointers.top_k_pairs_sum, check_top_k_pairs_impl, (pairs_nums, pairs_target, 5), 7),
        ("c08_pairs_list_comp_tweak", "top_k_pairs_sum", c08_pairs_list_comp_tweak.top_k_pairs_sum, check_top_k_pairs_impl, (pairs_nums, pairs_target, 5), 7),
        ("c09_pairs_set_wrong_duplicates", "top_k_pairs_sum", c09_pairs_set_wrong_duplicates.top_k_pairs_sum, check_top_k_pairs_impl, (pairs_nums, pairs_target, 5), 7),
    ]

    for cname, target_fn, fn, checker, args, reps in candidates:
        base_s, base_kb = baselines[target_fn]
        if cname == "c06_freq_multiprocess":
            # Quick sanity correctness check without spawning 205 pools; benchmark uses 3 reps.
            try:
                assert fn("Echo echo ECHO") == slow_functions.word_frequency("Echo echo ECHO")
                assert fn("café naïve café robot🚀 robot🚀") == slow_functions.word_frequency("café naïve café robot🚀 robot🚀")
                corr = "PASS (sanity)"
            except Exception as exc:
                corr = f"FAIL: {exc}"
        else:
            try:
                checker(fn)
                corr = "PASS"
            except AssertionError as exc:
                corr = f"FAIL: {str(exc).splitlines()[0]}"

        med_s, peak_kb = measure_median_and_memory(fn, *args, reps=reps)
        speedup = base_s / med_s if med_s > 0 else float("inf")
        print(
            f"{cname:30s} | {corr:38s} | base={base_s:.6f}s ({base_kb:.1f}KB) | cand={med_s:.6f}s ({peak_kb:.1f}KB) | speedup={speedup:.2f}x"
        )


if __name__ == "__main__":
    main()
