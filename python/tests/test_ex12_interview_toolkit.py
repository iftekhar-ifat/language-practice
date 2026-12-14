import signal

import pytest

from _load import load

m = load("ex12_interview_toolkit")


def test_two_sum():
    assert m.two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert m.two_sum([3, 2, 4], 6) == (1, 2)
    assert m.two_sum([3, 3], 6) == (0, 1)


def test_group_anagrams():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    assert m.group_anagrams(words) == [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert m.group_anagrams([]) == []


def test_valid_brackets():
    assert m.valid_brackets("()[]{}")
    assert m.valid_brackets("{[()]}")
    assert m.valid_brackets("")
    assert not m.valid_brackets("(]")
    assert not m.valid_brackets("([)]")
    assert not m.valid_brackets("((")
    assert not m.valid_brackets("))")


def test_shortest_path():
    grid = [
        [0, 0, 0],
        [1, 1, 0],
        [0, 0, 0],
    ]
    assert m.shortest_path(grid) == 4
    assert m.shortest_path([[0]]) == 0
    assert m.shortest_path([[0, 1], [1, 0]]) == -1
    assert m.shortest_path([[1, 0], [0, 0]]) == -1


def test_k_closest():
    assert m.k_closest([(1, 3), (-2, 2), (5, 8), (0, 1)], 2) == [(0, 1), (-2, 2)]


def test_top_k_largest():
    assert m.top_k_largest([3, 1, 5, 12, 2, 11], 3) == [12, 11, 5]
    assert m.top_k_largest([1], 3) == [1]


def test_search_insert():
    nums = [1, 3, 5, 6]
    assert m.search_insert(nums, 5) == 2
    assert m.search_insert(nums, 2) == 1
    assert m.search_insert(nums, 7) == 4
    assert m.search_insert(nums, 0) == 0


def _fail_after(seconds):
    def handler(signum, frame):
        raise TimeoutError("too slow: did you memoize with @cache?")

    signal.signal(signal.SIGALRM, handler)
    signal.alarm(seconds)


def test_climb_stairs():
    assert m.climb_stairs(1) == 1
    assert m.climb_stairs(2) == 2
    assert m.climb_stairs(5) == 8
    _fail_after(3)
    try:
        assert m.climb_stairs(80) == 37889062373143906
    finally:
        signal.alarm(0)


def test_merge_intervals():
    intervals = [[8, 10], [1, 3], [2, 6], [15, 18]]
    assert m.merge_intervals(intervals) == [[1, 6], [8, 10], [15, 18]]
    assert intervals == [[8, 10], [1, 3], [2, 6], [15, 18]], "don't change the input"
    assert m.merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    assert m.merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
    assert m.merge_intervals([]) == []


def test_max_profit():
    assert m.max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert m.max_profit([7, 6, 4, 3, 1]) == 0
    assert m.max_profit([]) == 0
