from _load import load

m = load("ex03_dicts")


def test_word_count():
    assert m.word_count("the cat The dog") == {"the": 2, "cat": 1, "dog": 1}
    assert m.word_count("") == {}


def test_word_count_keeps_first_seen_order():
    assert list(m.word_count("b a b c")) == ["b", "a", "c"]


def test_group_by_first_letter():
    assert m.group_by_first_letter(["apple", "bee", "ant", ""]) == {"a": ["apple", "ant"], "b": ["bee"]}


def test_invert():
    assert m.invert({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}


def test_merge_settings():
    defaults = {"theme": "light", "size": 12}
    overrides = {"size": 14, "font": "mono"}
    merged = m.merge_settings(defaults, overrides)
    assert merged == {"theme": "light", "size": 14, "font": "mono"}
    assert defaults == {"theme": "light", "size": 12}
    assert overrides == {"size": 14, "font": "mono"}


def test_top_n_by_value():
    assert m.top_n_by_value({"a": 1, "b": 3, "c": 3, "d": 2}, 3) == ["b", "c", "d"]
    assert m.top_n_by_value({"a": 1}, 5) == ["a"]


def test_drop_falsy():
    d = {"a": 0, "b": "", "c": None, "d": [], "e": "x", "f": 1, "g": False}
    assert m.drop_falsy(d) == {"e": "x", "f": 1}


def test_nested_get():
    data = {"a": {"b": {"c": 5}}, "x": 1}
    assert m.nested_get(data, ["a", "b", "c"]) == 5
    assert m.nested_get(data, ["a", "b"]) == {"c": 5}
    assert m.nested_get(data, ["a", "zz"], "none") == "none"
    assert m.nested_get(data, ["x", "y"]) is None
    assert m.nested_get(data, []) == data


def test_delete_keys_with_prefix():
    d = {"tmp_a": 1, "keep": 2, "tmp_b": 3}
    assert m.delete_keys_with_prefix(d, "tmp_") is None
    assert d == {"keep": 2}


def test_index_by():
    records = [{"id": 1, "n": "a"}, {"id": 2, "n": "b"}, {"id": 1, "n": "c"}]
    assert m.index_by(records, "id") == {1: {"id": 1, "n": "c"}, 2: {"id": 2, "n": "b"}}
