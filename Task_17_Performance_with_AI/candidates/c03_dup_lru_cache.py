"""Candidate 3: Wrapping nested-loop find_duplicates in @functools.lru_cache (unhelpful on fresh lists)."""

from functools import lru_cache


@lru_cache(maxsize=128)
def _cached_find(items_tuple: tuple[int, ...]) -> list[int]:
    duplicates: list[int] = []
    n = len(items_tuple)
    for i in range(n):
        for j in range(i + 1, n):
            if items_tuple[i] == items_tuple[j] and items_tuple[i] not in duplicates:
                duplicates.append(items_tuple[i])
                break
    return duplicates


def find_duplicates(items: list[int]) -> list[int]:
    return list(_cached_find(tuple(items)))
