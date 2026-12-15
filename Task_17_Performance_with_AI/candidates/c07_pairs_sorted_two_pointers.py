"""Candidate 7: top_k_pairs_sum using sorted array + two-pointer upper bound + k-window."""

from bisect import bisect_right


def top_k_pairs_sum(numbers: list[int], target: int, k: int = 5) -> list[tuple[int, int, int]]:
    if k <= 0 or len(numbers) < 2:
        return []
    nums = sorted(numbers)
    candidates: list[tuple[int, int, int]] = []
    # For each right element nums[r], valid partners nums[l] satisfy nums[l] <= target - nums[r].
    # Since nums is sorted ascending, the largest sums end at the rightmost valid l values.
    for r in range(1, len(nums)):
        limit = target - nums[r]
        idx = bisect_right(nums, limit, 0, r) - 1
        start = max(0, idx - k + 1)
        for l in range(idx, start - 1, -1):
            candidates.append((nums[l] + nums[r], nums[l], nums[r]))
    candidates.sort(key=lambda item: (-item[0], item[1], item[2]))
    return candidates[:k]
