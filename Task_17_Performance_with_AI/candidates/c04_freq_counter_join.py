"""Candidate 4: word_frequency using collections.Counter + str.join (O(n log k))."""

from collections import Counter


def word_frequency(text: str) -> str:
    words = [w.lower() for w in text.split() if w]
    if not words:
        return ""
    counts = Counter(words)
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return "\n".join(f"{word}: {count}" for word, count in sorted_items)
