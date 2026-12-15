"""Deterministic seeded data generators for benchmarking and correctness tests."""

import random

SAMPLE_WORDS = [
    "python",
    "query",
    "index",
    "cache",
    "alpha",
    "beta",
    "gamma",
    "delta",
    "omega",
    "report",
    "branch",
    "commit",
    "stream",
    "buffer",
    "lambda",
    "tensor",
    "café",
    "naïve",
    "resumé",
    "robot🚀",
]


def generate_int_list(size: int, seed: int = 42) -> list[int]:
    """Generate a seeded list of integers with deliberate duplicates and negatives."""
    rng = random.Random(seed)
    spread = max(5, size // 2)
    return [rng.randint(-spread, spread) for _ in range(size)]


def generate_text(word_count: int, seed: int = 42) -> str:
    """Generate a seeded text block with repeated and high-cardinality words."""
    rng = random.Random(seed)
    vocab_size = max(len(SAMPLE_WORDS), word_count // 3)
    vocab = SAMPLE_WORDS + [f"term{i}" for i in range(vocab_size)]
    tokens = []
    for _ in range(word_count):
        word = rng.choice(vocab)
        if rng.random() < 0.25:
            word = word.capitalize()
        tokens.append(word)
    return " ".join(tokens)


def generate_pairs_input(size: int, seed: int = 42) -> tuple[list[int], int]:
    """Generate a seeded integer list and a target sum threshold."""
    rng = random.Random(seed)
    numbers = [rng.randint(-500, 500) for _ in range(size)]
    target = rng.randint(-100, 600)
    return numbers, target
