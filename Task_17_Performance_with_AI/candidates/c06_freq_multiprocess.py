"""Candidate 6: word_frequency using multiprocessing.Pool (IPC/spawn overhead makes it slower)."""

from collections import Counter
from multiprocessing import Pool


def _count_chunk(chunk: list[str]) -> Counter:
    return Counter(w.lower() for w in chunk if w)


def word_frequency(text: str) -> str:
    words = text.split()
    if not words:
        return ""
    mid = max(1, len(words) // 2)
    chunks = [words[:mid], words[mid:]] if len(words) > 1 else [words]
    with Pool(processes=2) as pool:
        partials = pool.map(_count_chunk, chunks)
    total = Counter()
    for part in partials:
        total.update(part)
    sorted_items = sorted(total.items(), key=lambda item: (-item[1], item[0]))
    return "\n".join(f"{word}: {count}" for word, count in sorted_items)
