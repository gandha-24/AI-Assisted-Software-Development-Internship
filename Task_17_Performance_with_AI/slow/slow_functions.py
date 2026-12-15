"""Deliberately slow (but correct) baseline implementations for Task 17."""


def find_duplicates(items: list[int]) -> list[int]:
    """Return duplicate values in first-occurrence order using nested O(n^2) loops."""
    duplicates: list[int] = []
    n = len(items)
    for i in range(n):
        for j in range(i + 1, n):
            if items[i] == items[j] and items[i] not in duplicates:
                duplicates.append(items[i])
                break
    return duplicates


def word_frequency(text: str) -> str:
    """Return sorted 'word: count' lines using repeated list.count and += concatenation."""
    words = [w.lower() for w in text.split() if w.strip()]
    if not words:
        return ""
    seen: list[str] = []
    pairs: list[tuple[str, int]] = []
    for w in words:
        if w not in seen:
            seen.append(w)
            pairs.append((w, words.count(w)))
    pairs.sort(key=lambda item: (-item[1], item[0]))

    report = ""
    for word, count in pairs:
        if report:
            report += "\n"
        report += f"{word}: {count}"
    return report


def top_k_pairs_sum(numbers: list[int], target: int, k: int = 5) -> list[tuple[int, int, int]]:
    """Return up to k pairs (sum, low, high) with sum <= target via O(n^2) brute force."""
    if k <= 0 or len(numbers) < 2:
        return []
    matches: list[tuple[int, int, int]] = []
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            pair_sum = numbers[i] + numbers[j]
            if pair_sum <= target:
                low, high = (
                    (numbers[i], numbers[j])
                    if numbers[i] <= numbers[j]
                    else (numbers[j], numbers[i])
                )
                matches.append((pair_sum, low, high))
    matches.sort(key=lambda item: (-item[0], item[1], item[2]))
    return matches[:k]
