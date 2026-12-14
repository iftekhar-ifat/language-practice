from _load import load

m = load("ex11_gotchas")


def test_make_grid_rows_are_independent():
    grid = m.make_grid(3, 2)
    assert grid == [[0, 0], [0, 0], [0, 0]]
    grid[0][0] = 9
    assert grid == [[9, 0], [0, 0], [0, 0]]
    assert m.make_grid(1, 2, ".") == [[".", "."]]


def test_trunc_div():
    assert m.trunc_div(7, 2) == 3
    assert m.trunc_div(-7, 2) == -3
    assert m.trunc_div(7, -2) == -3
    assert m.trunc_div(-7, -2) == 3
    big = 10**30 + 1
    assert m.trunc_div(-big, 1) == -big


def test_digit_sum():
    assert m.digit_sum(0) == 0
    assert m.digit_sum(1234) == 10
    assert m.digit_sum(2**1000) == 1366


def test_display_name():
    assert m.display_name({"nickname": "ace", "name": "Ada"}) == "ace"
    assert m.display_name({"nickname": "", "name": "Ada"}) == "Ada"
    assert m.display_name({"name": ""}) == "anonymous"
    assert m.display_name({}) == "anonymous"


def test_safe_copy():
    original = {"db": {"hosts": ["a", "b"]}, "debug": False}
    c = m.safe_copy(original)
    c["db"]["hosts"].append("c")
    c["debug"] = True
    assert original == {"db": {"hosts": ["a", "b"]}, "debug": False}


def test_is_valid_percent():
    assert m.is_valid_percent(0)
    assert m.is_valid_percent(100)
    assert not m.is_valid_percent(-0.1)
    assert not m.is_valid_percent(100.5)


def test_lines_until_blank():
    assert m.lines_until_blank(["a", "b", "  ", "c"]) == ["a", "b"]
    assert m.lines_until_blank(["a", "b"]) == ["a", "b"]
    assert m.lines_until_blank([]) == []


def test_round_half_up():
    assert round(2.5) == 2  # banker's rounding, for comparison
    assert m.round_half_up(2.5) == 3.0
    assert m.round_half_up(3.5) == 4.0
    assert m.round_half_up(-2.5) == -3.0
    assert m.round_half_up(0.125, 2) == 0.13
    assert m.round_half_up(1.234, 1) == 1.2


def test_find_max_or_none():
    assert m.find_max_or_none([]) is None
    assert m.find_max_or_none([0, -5]) == 0
    assert m.find_max_or_none([-3, -1, -2]) == -1


def test_classify():
    assert m.classify(0) == "zero"
    assert m.classify(7) == "int"
    assert m.classify(True) == "int"
    assert m.classify("hi") == "str"
    assert m.classify([1, 2]) == "pair"
    assert m.classify((1, 2)) == "pair"
    assert m.classify([1, 2, 3]) == "other"
    assert m.classify(1.5) == "other"
