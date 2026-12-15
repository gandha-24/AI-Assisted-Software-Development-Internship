"""Candidate 9: Deliberately plausible-but-WRONG set deduplication before pairing (breaks duplicate pairs)."""

from bisect import bisect_right


def top_k_pairs_sum(numbers: list[int], target: int, k: int = 5) -> list[tuple[int, int, int]]:
    if k <= 0 or len(numbers) < 2:
        return []
    # Bug: set() drops duplicate values, so [5, 5] with target 10 returns [] instead of [(10, 5, 5)].
    nums = sorted(set(numbers))
    candidates: list[tuple[int, int, int]] = []
    for r in range(1, len(nums)):
        idx = bisect_right(nums, target - nums[r], 0, r) - 1
        start = max(0, idx - k + 1)
        for l in range(idx, start - 1, -1):
            candidates.append((nums[l] + nums[r], nums[l], nums[r]))
    candidates.sort(key=lambda item: (-item[0], item[1], item[2]))
    return candidates[:k]
