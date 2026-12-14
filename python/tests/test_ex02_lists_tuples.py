from _load import load

m = load("ex02_lists_tuples")


def test_rotate_right():
    nums = [1, 2, 3, 4, 5]
    assert m.rotate_right(nums, 2) == [4, 5, 1, 2, 3]
    assert m.rotate_right(nums, 7) == [4, 5, 1, 2, 3]
    assert m.rotate_right(nums, 0) == [1, 2, 3, 4, 5]
    assert m.rotate_right([], 3) == []
    assert nums == [1, 2, 3, 4, 5], "don't change the input"
    assert m.rotate_right(nums, 5) is not nums, "return a new list"


def test_chunk():
    assert m.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert m.chunk([1, 2, 3], 3) == [[1, 2, 3]]
    assert m.chunk([], 2) == []


def test_head_middle_tail():
    assert m.head_middle_tail([1, 2, 3, 4]) == (1, [2, 3], 4)
    assert m.head_middle_tail(["a", "b"]) == ("a", [], "b")


def test_sort_people():
    people = [("bo", 30), ("al", 25), ("cy", 30), ("ab", 30)]
    assert m.sort_people(people) == [("ab", 30), ("bo", 30), ("cy", 30), ("al", 25)]
    assert people[0] == ("bo", 30), "don't sort the input in place"


def test_remove_all_mutates_in_place():
    items = [1, 2, 1, 3, 1]
    alias = items
    result = m.remove_all(items, 1)
    assert result is None
    assert alias == [2, 3]


def test_longest_word():
    assert m.longest_word(["hi", "hello", "world"]) == "hello"
    assert m.longest_word([]) == ""


def test_transpose():
    assert m.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert m.transpose([[1]]) == [[1]]


def test_differences():
    assert m.differences([1, 4, 9, 16]) == [3, 5, 7]
    assert m.differences([5]) == []


def test_find_all_indices():
    assert m.find_all_indices(["a", "b", "a"], "a") == [0, 2]
    assert m.find_all_indices([1, 2], 3) == []
