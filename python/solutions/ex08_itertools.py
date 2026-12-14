"""
08 - Iteration tools (built-ins and itertools)

Things to know
--------------
Built-ins
- enumerate(items, start=1) numbers from 1.
- zip(a, b) stops at the shortest; zip(a, b, strict=True) raises if lengths differ.
- reversed(seq), sorted(it), map(f, it), filter(pred, it). map and filter
  return lazy iterators; wrap them in list() to see the values.
- sum() of booleans counts the True values: sum(x > 0 for x in nums).

itertools
- chain(a, b, c) joins iterables; chain.from_iterable(list_of_lists).
- zip_longest(a, b, fillvalue=x) pads the shorter one.
- groupby(items, key=f) groups CONSECUTIVE equal keys, so sort first when
  you want one group per key. Each group is an iterator: use it right away.
- accumulate(nums) gives running totals; accumulate(nums, max) running max;
  accumulate(nums, initial=0) starts with 0.
- product(a, b) is a nested loop; product(range(2), repeat=3) all 3-bit tuples.
- permutations(items, r), combinations(items, r),
  combinations_with_replacement(items, r).
- pairwise(items) gives (a, b), (b, c), ... (Python 3.10+).
- count(start, step), cycle(items), repeat(x, n), islice(it, n),
  takewhile(pred, it), dropwhile(pred, it).
"""

from itertools import (
    accumulate,
    chain,
    combinations,
    cycle,
    groupby,
    islice,
    pairwise,
    permutations,
    product,
    takewhile,
    zip_longest,
)


def numbered(lines: list[str]) -> list[str]:
    """["a", "b"] -> ["1. a", "2. b"]. Use enumerate with start."""
    return [f"{i}. {line}" for i, line in enumerate(lines, start=1)]


def interleave(a: list, b: list) -> list:
    """Alternate items from a and b; when one runs out, continue with the
    rest of the other. Items are never None.

    >>> interleave([1, 2, 3], ["x"])
    [1, 'x', 2, 3]
    """
    return [x for pair in zip_longest(a, b) for x in pair if x is not None]


def run_lengths(s: str) -> list[tuple[str, int]]:
    """"aaabcc" -> [("a", 3), ("b", 1), ("c", 2)]. Use groupby."""
    return [(ch, len(list(group))) for ch, group in groupby(s)]


def prefix_sums(nums: list[int]) -> list[int]:
    """Running totals starting with 0: [1, 2, 3] -> [0, 1, 3, 6].
    Use accumulate with initial=.
    """
    return list(accumulate(nums, initial=0))


def running_max(nums: list[int]) -> list[int]:
    """[3, 1, 4, 1, 5] -> [3, 3, 4, 4, 5]. Use accumulate with max."""
    return list(accumulate(nums, max))


def all_subsets(items: list) -> list[tuple]:
    """Every subset as a tuple, from size 0 up to len(items). Within a size,
    in the order combinations() gives them.

    >>> all_subsets([1, 2])
    [(), (1,), (2,), (1, 2)]
    """
    return list(chain.from_iterable(combinations(items, r) for r in range(len(items) + 1)))


def all_orderings(s: str) -> list[str]:
    """Every ordering of the characters of s, as strings, in the order
    permutations() gives them. "ab" -> ["ab", "ba"].
    """
    return ["".join(p) for p in permutations(s)]


def grid_cells(rows: int, cols: int) -> list[tuple[int, int]]:
    """All (r, c) pairs, row by row. Use product instead of a nested loop."""
    return list(product(range(rows), range(cols)))


def count_increases(nums: list[int]) -> int:
    """How many times a number is bigger than the one before it.
    Use pairwise and sum() over booleans.
    """
    return sum(b > a for a, b in pairwise(nums))


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """Map word length -> words of that length (in input order), with the
    dict keys in ascending length. Use sorted() (stable) and groupby.

    >>> group_by_length(["bb", "a", "cc", "d"])
    {1: ['a', 'd'], 2: ['bb', 'cc']}
    """
    return {n: list(g) for n, g in groupby(sorted(words, key=len), key=len)}


def round_robin(names: list[str], n: int) -> list[str]:
    """First n items when cycling through names forever. Use cycle + islice."""
    return list(islice(cycle(names), n))


def leading_positives(nums: list[int]) -> list[int]:
    """Items from the start while they are > 0. Use takewhile.
    [3, 1, -2, 5] -> [3, 1].
    """
    return list(takewhile(lambda x: x > 0, nums))
