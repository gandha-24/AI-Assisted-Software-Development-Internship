"""Verified optimised implementations kept after correctness and benchmark review."""

from collections import Counter


def find_duplicates(items: list[int]) -> list[int]:
    """Return duplicate values in first-occurrence order using a dict of first indices."""
    first_index: dict[int, int] = {}
    dup_indices: dict[int, int] = {}
    for idx, val in enumerate(items):
        if val in first_index:
            if val not in dup_indices:
                dup_indices[val] = first_index[val]
        else:
            first_index[val] = idx
    return sorted(dup_indices, key=lambda val: dup_indices[val])


def word_frequency(text: str) -> str:
    """Return sorted 'word: count' lines using Counter and str.join."""
    words = [w.lower() for w in text.split() if w]
    if not words:
        return ""
    counts = Counter(words)
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return "\n".join(f"{word}: {count}" for word, count in sorted_items)
