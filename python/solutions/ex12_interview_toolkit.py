"""
12 - Interview toolkit: the Python patterns NeetCode problems use

Things to know
--------------
- Hash map lookups: seen = {}; if target - x in seen: ...
- Stack: a list with append() and pop(); top is stack[-1]; empty check `if stack`.
- Queue for BFS: collections.deque with append() and popleft().
- Grid neighbors: for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)): ...
  and bounds check 0 <= r < rows and 0 <= c < cols.
- Visited set of (r, c) tuples.
- Heaps: heapq is a min-heap; push (-value, item) for max.
- Binary search on sorted data: bisect_left.
- Group by a computed key: defaultdict(list) with key tuple(sorted(word)).
- Memoized recursion (top-down DP): @functools.cache.
- Infinity for min/max tracking: float("inf"), float("-inf").
- Sort intervals by start: intervals.sort(key=lambda iv: iv[0]).
"""

import heapq
from bisect import bisect_left
from collections import defaultdict, deque
from functools import cache


def two_sum(nums: list[int], target: int) -> tuple[int, int]:
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target, in one
    pass with a dict of value -> index. Exactly one answer exists.
    """
    seen: dict[int, int] = {}
    for j, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], j
        seen[x] = j
    raise ValueError("no solution")


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams. Groups and words within a group keep
    first-seen order. Use defaultdict(list) keyed by a tuple.

    >>> group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    """
    groups: dict[tuple, list[str]] = defaultdict(list)
    for w in words:
        groups[tuple(sorted(w))].append(w)
    return list(groups.values())


def valid_brackets(s: str) -> bool:
    """True if every (, [, { is closed by the matching bracket in the right
    order. Use a list as a stack and a dict closing -> opening.
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


def shortest_path(grid: list[list[int]]) -> int:
    """Grid of 0 (open) and 1 (wall). Return the fewest steps from the
    top-left to the bottom-right moving up/down/left/right, or -1 if
    impossible (or if the start or end is a wall). BFS with a deque.
    """
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] or grid[rows - 1][cols - 1]:
        return -1
    queue = deque([(0, 0, 0)])
    visited = {(0, 0)}
    while queue:
        r, c, steps = queue.popleft()
        if (r, c) == (rows - 1, cols - 1):
            return steps
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not grid[nr][nc] and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append((nr, nc, steps + 1))
    return -1


def k_closest(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    """The k points closest to (0, 0), closest first. Use heapq.nsmallest
    with a key (squared distance is enough).
    """
    return heapq.nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2)


def top_k_largest(nums: list[int], k: int) -> list[int]:
    """The k largest numbers, largest first, using a MAX-heap made from
    negated values (heapify + heappop). No sorting, no nlargest.
    """
    heap = [-n for n in nums]
    heapq.heapify(heap)
    return [-heapq.heappop(heap) for _ in range(min(k, len(heap)))]


def search_insert(nums: list[int], target: int) -> int:
    """Index of target in the sorted list, or where it would be inserted.
    Use bisect.
    """
    return bisect_left(nums, target)


def climb_stairs(n: int) -> int:
    """Ways to climb n steps taking 1 or 2 at a time. Write a recursive inner
    function decorated with @cache. The test uses n = 80.
    """
    @cache
    def ways(i: int) -> int:
        if i <= 1:
            return 1
        return ways(i - 1) + ways(i - 2)

    return ways(n)


def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    """Merge overlapping [start, end] intervals (touching ones merge too).
    Sort by start with a key. Don't change the input.

    >>> merge_intervals([[8, 10], [1, 3], [2, 6]])
    [[1, 6], [8, 10]]
    """
    merged: list[list[int]] = []
    for start, end in sorted(intervals, key=lambda iv: iv[0]):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def max_profit(prices: list[int]) -> int:
    """Best profit from one buy then one later sell (0 if none). Track the
    lowest price so far, starting from float("inf").
    """
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best
