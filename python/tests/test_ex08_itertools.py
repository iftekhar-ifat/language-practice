from _load import load

m = load("ex08_itertools")


def test_numbered():
    assert m.numbered(["a", "b"]) == ["1. a", "2. b"]
    assert m.numbered([]) == []


def test_interleave():
    assert m.interleave([1, 2, 3], ["x"]) == [1, "x", 2, 3]
    assert m.interleave([], [1, 2]) == [1, 2]
    assert m.interleave([1, 2], ["a", "b"]) == [1, "a", 2, "b"]


def test_run_lengths():
    assert m.run_lengths("aaabcc") == [("a", 3), ("b", 1), ("c", 2)]
    assert m.run_lengths("") == []


def test_prefix_sums():
    assert m.prefix_sums([1, 2, 3]) == [0, 1, 3, 6]
    assert m.prefix_sums([]) == [0]


def test_running_max():
    assert m.running_max([3, 1, 4, 1, 5]) == [3, 3, 4, 4, 5]


def test_all_subsets():
    assert m.all_subsets([1, 2]) == [(), (1,), (2,), (1, 2)]
    assert len(m.all_subsets([1, 2, 3, 4])) == 16


def test_all_orderings():
    assert m.all_orderings("ab") == ["ab", "ba"]
    assert m.all_orderings("abc") == ["abc", "acb", "bac", "bca", "cab", "cba"]


def test_grid_cells():
    assert m.grid_cells(2, 3) == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]


def test_count_increases():
    assert m.count_increases([199, 200, 208, 210, 200, 207]) == 4
    assert m.count_increases([1]) == 0


def test_group_by_length():
    assert m.group_by_length(["bb", "a", "cc", "d"]) == {1: ["a", "d"], 2: ["bb", "cc"]}
    assert list(m.group_by_length(["ccc", "a", "bb"])) == [1, 2, 3]


def test_round_robin():
    assert m.round_robin(["a", "b", "c"], 7) == ["a", "b", "c", "a", "b", "c", "a"]


def test_leading_positives():
    assert m.leading_positives([3, 1, -2, 5]) == [3, 1]
    assert m.leading_positives([-1, 2]) == []
