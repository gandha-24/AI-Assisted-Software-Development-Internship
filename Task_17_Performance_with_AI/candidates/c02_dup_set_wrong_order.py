"""Candidate 2: Deliberately plausible-but-WRONG set-based duplicate finder (loses first-occurrence order)."""


def find_duplicates(items: list[int]) -> list[int]:
    seen: set[int] = set()
    added: set[int] = set()
    result: list[int] = []
    # Bug: appends in second-occurrence order, e.g. [2, 1, 1, 2] returns [1, 2] instead of [2, 1].
    for val in items:
        if val in seen:
            if val not in added:
                added.add(val)
                result.append(val)
        else:
            seen.add(val)
    return result
