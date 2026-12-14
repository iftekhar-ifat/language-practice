from _load import load

m = load("ex04_sets")


def test_unique_in_order():
    assert m.unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert m.unique_in_order([]) == []


def test_common_to_all():
    assert m.common_to_all([1, 2, 3], [2, 3, 4], [3, 2]) == {2, 3}
    assert m.common_to_all([1, 2]) == {1, 2}
    assert m.common_to_all() == set()
    assert m.common_to_all([1], [2]) == set()


def test_in_exactly_one():
    assert m.in_exactly_one([1, 2, 3], [3, 4]) == [1, 2, 4]
    assert m.in_exactly_one([1, 1], [1]) == []


def test_has_duplicates():
    assert m.has_duplicates([1, 2, 1])
    assert not m.has_duplicates([1, 2, 3])
    assert not m.has_duplicates([])


def test_missing_numbers():
    assert m.missing_numbers([1, 4, 2, 4], 6) == [3, 5, 6]
    assert m.missing_numbers([1, 2, 3], 3) == []


def test_count_unique_pairs():
    assert m.count_unique_pairs([(1, 2), (2, 1), (3, 4), (1, 2)]) == 2
    assert m.count_unique_pairs([]) == 0


def test_is_pangram():
    assert m.is_pangram("The quick brown fox jumps over the lazy dog!")
    assert not m.is_pangram("Hello world")


def test_first_repeated():
    assert m.first_repeated(["a", "b", "c", "b", "a"]) == "b"
    assert m.first_repeated([1, 2, 3]) is None
    assert m.first_repeated([0, 0]) == 0


def test_safe_remove_all():
    s = {1, 2, 3}
    result = m.safe_remove_all(s, [2, 9])
    assert result is s
    assert s == {1, 3}
