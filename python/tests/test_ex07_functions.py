import pytest

from _load import load

m = load("ex07_functions")


def test_append_item_has_no_shared_default():
    assert m.append_item(1) == [1]
    assert m.append_item(2) == [2]
    existing = [0]
    assert m.append_item(1, existing) is existing
    assert existing == [0, 1]


def test_total():
    assert m.total() == 0
    assert m.total(1, 2, 3) == 6
    assert m.total(1, 2, 3, start=10) == 16


def test_describe():
    assert m.describe("ada", lang="python", age=36) == "ada: age=36, lang=python"
    assert m.describe("bo") == "bo"


def test_connect_timeout_is_keyword_only():
    assert m.connect("db") == "db:5432 (timeout=10s)"
    assert m.connect("db", 1, timeout=2) == "db:1 (timeout=2s)"
    with pytest.raises(TypeError):
        m.connect("db", 1, 2)


def test_call_with():
    assert m.call_with(pow, [2, 10], {}) == 1024
    assert m.call_with(sorted, [[3, 1, 2]], {"reverse": True}) == [3, 2, 1]


def test_make_counter():
    c1 = m.make_counter()
    c2 = m.make_counter()
    assert [c1(), c1(), c1()] == [1, 2, 3]
    assert c2() == 1


def test_compose():
    inc = lambda x: x + 1
    double = lambda x: x * 2
    assert m.compose(inc, double)(5) == 11  # inc(double(5))
    assert m.compose(double, inc)(5) == 12  # double(inc(5))
    assert m.compose()(7) == 7


def test_make_power():
    square = m.make_power(2)
    cube = m.make_power(3)
    assert square(9) == 81
    assert cube(2) == 8


def test_grid_paths_is_memoized():
    assert m.grid_paths(1, 5) == 1
    assert m.grid_paths(3, 3) == 6
    # Checked first so the test fails fast instead of running for hours.
    assert hasattr(m.grid_paths, "cache_info"), "decorate grid_paths with @cache or @lru_cache"
    assert m.grid_paths(18, 18) == 2333606220


def test_count_calls():
    @m.count_calls
    def add(a, b=0):
        """Add two numbers."""
        return a + b

    assert add.calls == 0
    assert add(1, b=2) == 3
    assert add(5) == 5
    assert add.calls == 2
    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."
