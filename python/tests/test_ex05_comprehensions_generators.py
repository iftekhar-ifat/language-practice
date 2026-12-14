import types
from itertools import islice

from _load import load

m = load("ex05_comprehensions_generators")


def test_flatten():
    assert m.flatten([[1, 2], [3], []]) == [1, 2, 3]


def test_parity_labels():
    assert m.parity_labels([1, 2, 0, -3]) == ["odd", "even", "even", "odd"]


def test_sum_of_odd_squares():
    assert m.sum_of_odd_squares([1, 2, 3, 4]) == 10
    assert m.sum_of_odd_squares(x for x in range(6)) == 1 + 9 + 25


def test_any_row_has_zero():
    assert m.any_row_has_zero([[1, 2], [3, 0]])
    assert not m.any_row_has_zero([[1, 2], [3, 4]])
    assert not m.any_row_has_zero([])


def test_squares_dict():
    assert m.squares_dict(3) == {1: 1, 2: 4, 3: 9}
    assert m.squares_dict(0) == {}


def test_fibonacci_is_an_infinite_generator():
    gen = m.fibonacci()
    assert isinstance(gen, types.GeneratorType)
    assert list(islice(gen, 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_chunked_works_on_any_iterable():
    assert list(m.chunked(range(5), 2)) == [[0, 1], [2, 3], [4]]
    assert list(m.chunked((c for c in "abcdef"), 3)) == [["a", "b", "c"], ["d", "e", "f"]]
    assert list(m.chunked([], 3)) == []
    assert isinstance(m.chunked([1], 1), types.GeneratorType)


def test_deep_flatten():
    assert list(m.deep_flatten([1, [2, [3, [4]]], 5])) == [1, 2, 3, 4, 5]
    assert list(m.deep_flatten([[], [[]]])) == []
    assert isinstance(m.deep_flatten([]), types.GeneratorType)


def test_first_match():
    assert m.first_match([1, 3, 4, 6], lambda x: x % 2 == 0) == 4
    assert m.first_match([1, 3], lambda x: x % 2 == 0) is None
    assert m.first_match([1, 3], lambda x: x > 5, default=-1) == -1


def test_first_match_stops_early():
    def numbers():
        yield 1
        yield 2
        raise AssertionError("first_match read past the first match")

    assert m.first_match(numbers(), lambda x: x == 2) == 2


def test_parse_numbers():
    gen = m.parse_numbers(["1", "  ", "# note", " 42 ", "-7"])
    assert isinstance(gen, types.GeneratorType)
    assert list(gen) == [1, 42, -7]
