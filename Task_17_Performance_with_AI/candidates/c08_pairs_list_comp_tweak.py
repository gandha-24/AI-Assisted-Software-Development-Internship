"""Candidate 8: top_k_pairs_sum micro-tweak using list comprehension (still O(n^2))."""


def top_k_pairs_sum(numbers: list[int], target: int, k: int = 5) -> list[tuple[int, int, int]]:
    if k <= 0 or len(numbers) < 2:
        return []
    n = len(numbers)
    matches = [
        (
            numbers[i] + numbers[j],
            numbers[i] if numbers[i] <= numbers[j] else numbers[j],
            numbers[j] if numbers[i] <= numbers[j] else numbers[i],
        )
        for i in range(n)
        for j in range(i + 1, n)
        if numbers[i] + numbers[j] <= target
    ]
    matches.sort(key=lambda item: (-item[0], item[1], item[2]))
    return matches[:k]
