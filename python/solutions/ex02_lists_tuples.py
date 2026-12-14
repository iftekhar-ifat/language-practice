"""
02 - Lists and tuples

Things to know
--------------
- List methods: append(x), extend(iterable), insert(i, x), pop() / pop(i),
  remove(value) (first match, ValueError if missing), index(value), count(value),
  reverse(), sort(key=..., reverse=...), clear(), copy().
- `lst.sort()` sorts in place and returns None. `sorted(lst)` returns a new list.
  Same for `lst.reverse()` vs `reversed(lst)` (an iterator) vs `lst[::-1]` (a copy).
- Sort keys: sorted(people, key=lambda p: (-p.age, p.name)) sorts by age
  descending, then name ascending. Python's sort is stable.
- Slicing makes a copy: lst[:] , lst[1:], lst[::2]. Slice assignment replaces
  in place: lst[:] = new_items, lst[1:3] = [].
- Negative indices count from the end: lst[-1] is the last item.
- Unpacking: a, b = b, a (swap); first, *rest = lst; first, *mid, last = lst.
- enumerate(lst) gives (index, item). zip(a, b) pairs items and stops at the
  shortest. zip(*matrix) transposes.
- min/max accept key= and default=: max(words, key=len, default="").
- Tuples are immutable and hashable, so they can be dict keys and set items.
  A one-item tuple needs a comma: (1,).
- `x in lst` is a linear scan (O(n)).
"""


def rotate_right(nums: list[int], k: int) -> list[int]:
    """Return a NEW list rotated right by k steps. k may be larger than the
    length. Use slicing. Do not change `nums`.

    >>> rotate_right([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    """
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]


def chunk(items: list, size: int) -> list[list]:
    """Split a list into chunks of `size`. The last chunk may be shorter.
    Hint: range(start, stop, step) and slicing.

    >>> chunk([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    """
    return [items[i : i + size] for i in range(0, len(items), size)]


def head_middle_tail(seq: list) -> tuple:
    """Return (first, middle, last) where middle is a list of everything in
    between. Use star unpacking in ONE assignment. Assume len(seq) >= 2.

    >>> head_middle_tail([1, 2, 3, 4])
    (1, [2, 3], 4)
    """
    first, *middle, last = seq
    return first, middle, last


def sort_people(people: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """People are (name, age). Return them sorted by age (oldest first),
    then by name (A to Z) for equal ages. Use sorted() with a key.

    >>> sort_people([("bo", 30), ("al", 25), ("cy", 30)])
    [('bo', 30), ('cy', 30), ('al', 25)]
    """
    return sorted(people, key=lambda p: (-p[1], p[0]))


def remove_all(items: list, value) -> None:
    """Remove every occurrence of `value` from `items` IN PLACE (the caller's
    list object must change). Return None.
    Hint: slice assignment `items[:] = ...`.
    """
    items[:] = [x for x in items if x != value]


def longest_word(words: list[str]) -> str:
    """Return the longest word. On a tie return the first one. Return ""
    for an empty list. Use max() with key= and default=.
    """
    return max(words, key=len, default="")


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Return the transpose of a rectangular matrix as a list of lists.
    Hint: zip(*matrix).

    >>> transpose([[1, 2, 3], [4, 5, 6]])
    [[1, 4], [2, 5], [3, 6]]
    """
    return [list(col) for col in zip(*matrix)]


def differences(nums: list[int]) -> list[int]:
    """Return the difference between each item and the one before it.
    Hint: zip(nums, nums[1:]).

    >>> differences([1, 4, 9, 16])
    [3, 5, 7]
    """
    return [b - a for a, b in zip(nums, nums[1:])]


def find_all_indices(items: list, value) -> list[int]:
    """Return every index where `value` appears. Use enumerate.

    >>> find_all_indices(["a", "b", "a"], "a")
    [0, 2]
    """
    return [i for i, x in enumerate(items) if x == value]
