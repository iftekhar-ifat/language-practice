from _load import load

m = load("ex06_collections")


def test_point_is_a_namedtuple():
    p = m.Point(3, 4)
    assert p.x == 3 and p.y == 4
    assert p == (3, 4)
    assert p._replace(x=0) == m.Point(0, 4)


def test_distance():
    assert m.distance(m.Point(0, 0), m.Point(3, 4)) == 5.0


def test_is_anagram():
    assert m.is_anagram("listen", "silent")
    assert not m.is_anagram("aab", "abb")


def test_top_k_frequent():
    assert m.top_k_frequent([1, 1, 1, 2, 2, 3], 2) == [1, 2]
    assert m.top_k_frequent(["x"], 1) == ["x"]


def test_build_graph():
    g = m.build_graph([("a", "b"), ("a", "c"), ("c", "d")])
    assert g == {"a": ["b", "c"], "b": ["a"], "c": ["a", "d"], "d": ["c"]}
    assert g["unknown"] == [], "use defaultdict(list)"


def test_last_n():
    assert m.last_n([1, 2, 3, 4, 5], 2) == [4, 5]
    assert m.last_n(iter(range(100)), 3) == [97, 98, 99]
    assert m.last_n([1], 5) == [1]


def test_lru_cache():
    cache = m.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1  # "a" is now most recently used
    cache.put("c", 3)  # evicts "b"
    assert cache.get("b") == -1
    assert cache.get("a") == 1
    assert cache.get("c") == 3
    cache.put("a", 10)  # update, "c" becomes least recent
    cache.put("d", 4)  # evicts "c"
    assert cache.get("c") == -1
    assert cache.get("a") == 10


def test_kth_largest():
    assert m.kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert m.kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_process_tasks():
    tasks = [(2, "write"), (1, "plan"), (3, "ship"), (1, "coffee")]
    assert m.process_tasks(tasks) == ["coffee", "plan", "write", "ship"]


def test_count_in_range():
    nums = [1, 2, 2, 3, 5, 8, 8, 9]
    assert m.count_in_range(nums, 2, 8) == 6
    assert m.count_in_range(nums, 4, 4) == 0
    assert m.count_in_range([], 0, 10) == 0


def test_insert_sorted():
    nums = [1, 3, 5]
    assert m.insert_sorted(nums, 4) is None
    assert nums == [1, 3, 4, 5]
    m.insert_sorted(nums, 0)
    assert nums == [0, 1, 3, 4, 5]
