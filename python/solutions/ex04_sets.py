"""
04 - Sets

Things to know
--------------
- `{}` is an empty DICT. An empty set is `set()`.
- Add/remove: s.add(x), s.update(iterable), s.remove(x) (KeyError if missing),
  s.discard(x) (no error), s.pop() (removes an arbitrary item), s.clear().
- Operators need sets on both sides: a | b (union), a & b (intersection),
  a - b (difference), a ^ b (in exactly one). The method forms accept any
  iterable: a.union([1, 2]), a.intersection(x, y, z).
- Comparisons: a <= b (subset), a < b (proper subset), a >= b, a.isdisjoint(b).
- `x in s` is O(1) on average. Prefer a set over a list for membership checks.
- Items must be hashable. A set of sets is not allowed; use frozenset (an
  immutable set) for the inner ones. frozenset can also be a dict key.
- Sets have no order. Don't rely on iteration order; sort when you need order.
- Set comprehension: {x % 3 for x in nums}.
- Dedupe while keeping order: list(dict.fromkeys(items)).
- The `string` module has ready-made sets of characters: string.ascii_lowercase.
"""

import string


def unique_in_order(items: list) -> list:
    """Remove duplicates and keep first-seen order.

    >>> unique_in_order([3, 1, 3, 2, 1])
    [3, 1, 2]
    """
    return list(dict.fromkeys(items))


def common_to_all(*lists: list) -> set:
    """Return the set of values present in EVERY given list. With no lists,
    return an empty set. Hint: set.intersection(*...) or reduce.

    >>> common_to_all([1, 2, 3], [2, 3, 4], [3, 2])
    {2, 3}
    """
    if not lists:
        return set()
    return set.intersection(*(set(lst) for lst in lists))


def in_exactly_one(a: list, b: list) -> list:
    """Return the values that are in exactly one of the two lists, sorted.

    >>> in_exactly_one([1, 2, 3], [3, 4])
    [1, 2, 4]
    """
    return sorted(set(a) ^ set(b))


def has_duplicates(items: list) -> bool:
    """True if any value appears more than once. One line."""
    return len(set(items)) != len(items)


def missing_numbers(nums: list[int], n: int) -> list[int]:
    """Return, sorted, the numbers from 1 to n (inclusive) that are not in nums.

    >>> missing_numbers([1, 4, 2, 4], 6)
    [3, 5, 6]
    """
    return sorted(set(range(1, n + 1)) - set(nums))


def count_unique_pairs(pairs: list[tuple]) -> int:
    """Count pairs ignoring direction: (1, 2) and (2, 1) are the same pair.
    Hint: a set of frozensets.

    >>> count_unique_pairs([(1, 2), (2, 1), (3, 4), (1, 2)])
    2
    """
    return len({frozenset(p) for p in pairs})


def is_pangram(sentence: str) -> bool:
    """True if the sentence uses every letter a-z at least once (any case).
    Use a subset check.
    """
    return set(string.ascii_lowercase) <= set(sentence.lower())


def first_repeated(items: list):
    """Return the first value that appears a second time while scanning left
    to right, or None if no value repeats. Use a `seen` set.

    >>> first_repeated(["a", "b", "c", "b", "a"])
    'b'
    """
    seen = set()
    for x in items:
        if x in seen:
            return x
        seen.add(x)
    return None


def safe_remove_all(s: set, values: list) -> set:
    """Remove each value in `values` from `s` IN PLACE, ignoring values that
    are not there, and return `s`. (Which method doesn't raise?)
    """
    for v in values:
        s.discard(v)
    return s
