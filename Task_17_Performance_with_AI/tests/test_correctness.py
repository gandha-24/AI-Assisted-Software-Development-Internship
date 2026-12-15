"""Correctness test harness comparing implementations against slow_functions."""

from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from data_gen import SAMPLE_WORDS
from slow import slow_functions

try:
    from optimised import optimised_functions
except ImportError:
    optimised_functions = None


def check_find_duplicates_impl(fn) -> None:
    edge_cases = [
        [],
        [42],
        [5, 5, 5, 5],
        [2, 1, 1, 2],
        [-3, -1, -3, 0, -1, 2],
        list(range(20)),
    ]
    for case in edge_cases:
        assert fn(list(case)) == slow_functions.find_duplicates(list(case)), f"Failed on edge {case}"

    rng = random.Random(101)
    for _ in range(200):
        size = rng.randint(0, 40)
        data = [rng.randint(-15, 15) for _ in range(size)]
        assert fn(list(data)) == slow_functions.find_duplicates(list(data)), f"Failed on {data}"


def check_word_frequency_impl(fn) -> None:
    edge_cases = [
        "",
        "   ",
        "single",
        "Echo echo ECHO",
        "café naïve café robot🚀 robot🚀",
        "a b a c b a",
    ]
    for text in edge_cases:
        assert fn(text) == slow_functions.word_frequency(text), f"Failed on {text!r}"

    rng = random.Random(202)
    for _ in range(200):
        count = rng.randint(0, 50)
        tokens = [
            rng.choice(SAMPLE_WORDS).capitalize() if rng.random() < 0.3 else rng.choice(SAMPLE_WORDS)
            for _ in range(count)
        ]
        text = " ".join(tokens)
        assert fn(text) == slow_functions.word_frequency(text), f"Failed on {text!r}"


def check_top_k_pairs_impl(fn) -> None:
    edge_cases = [
        ([], 10, 5),
        ([7], 20, 5),
        ([5, 5, 5, 5], 10, 5),
        ([-10, -5, -1, 0, 3], -2, 5),
        ([1, 2, 3], 0, 5),
    ]
    for nums, target, k in edge_cases:
        assert fn(list(nums), target, k) == slow_functions.top_k_pairs_sum(
            list(nums), target, k
        ), f"Failed on edge ({nums}, {target}, {k})"

    rng = random.Random(303)
    for _ in range(200):
        size = rng.randint(0, 35)
        nums = [rng.randint(-50, 50) for _ in range(size)]
        target = rng.randint(-60, 60)
        k = rng.randint(1, 7)
        assert fn(list(nums), target, k) == slow_functions.top_k_pairs_sum(
            list(nums), target, k
        ), f"Failed on ({nums}, {target}, {k})"


def test_slow_baseline_edge_cases_sanity() -> None:
    assert slow_functions.find_duplicates([2, 1, 1, 2]) == [2, 1]
    assert slow_functions.find_duplicates([]) == []
    assert slow_functions.word_frequency("Café café") == "café: 2"
    assert slow_functions.top_k_pairs_sum([5, 5, 2], 10, k=2) == [(10, 5, 5), (7, 2, 5)]


def test_optimised_find_duplicates_if_present() -> None:
    if optimised_functions is None or not hasattr(optimised_functions, "find_duplicates"):
        pytest.skip("optimised.find_duplicates not yet added")
    check_find_duplicates_impl(optimised_functions.find_duplicates)


def test_optimised_word_frequency_if_present() -> None:
    if optimised_functions is None or not hasattr(optimised_functions, "word_frequency"):
        pytest.skip("optimised.word_frequency not yet added")
    check_word_frequency_impl(optimised_functions.word_frequency)


def test_optimised_top_k_pairs_sum_if_present() -> None:
    if optimised_functions is None or not hasattr(optimised_functions, "top_k_pairs_sum"):
        pytest.skip("optimised.top_k_pairs_sum not yet added")
    check_top_k_pairs_impl(optimised_functions.top_k_pairs_sum)
