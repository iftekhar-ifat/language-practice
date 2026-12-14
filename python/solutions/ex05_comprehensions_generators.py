"""
05 - Comprehensions, generators and iterators

Things to know
--------------
- List / set / dict comprehensions: [f(x) for x in xs if cond(x)].
- Nested loops read left to right like normal for-loops:
  [x for row in matrix for x in row].
- Two different "ifs":
  filter:      [x for x in xs if x > 0]            (drops items)
  conditional: [x if x > 0 else 0 for x in xs]     (keeps every item)
- A generator expression uses ( ) and is lazy: sum(x * x for x in xs).
  When it's the only argument, you can drop the extra parentheses.
- any() and all() stop early. all([]) is True, any([]) is False.
- A function with `yield` is a generator function. Calling it returns a
  generator; the body runs only as you iterate. `yield from it` yields every
  item of another iterable.
- A generator (or any iterator) can be consumed ONCE. After that it is empty.
- iter(x) gets an iterator, next(it) gets the next item and raises
  StopIteration at the end. next(it, default) returns default instead.
- itertools.islice(it, n) takes the first n items of any iterator, even an
  infinite one.
- range() is lazy too, and supports `in`, len() and slicing.
"""

from itertools import islice
from typing import Callable, Iterable, Iterator


def flatten(matrix: list[list]) -> list:
    """Flatten one level with a single comprehension.

    >>> flatten([[1, 2], [3], []])
    [1, 2, 3]
    """
    return [x for row in matrix for x in row]


def parity_labels(nums: list[int]) -> list[str]:
    """Return "even" or "odd" for every number. Use a conditional expression
    inside a comprehension.
    """
    return ["even" if n % 2 == 0 else "odd" for n in nums]


def sum_of_odd_squares(nums: Iterable[int]) -> int:
    """Sum of the squares of the odd numbers. Use a generator expression
    (no list).
    """
    return sum(n * n for n in nums if n % 2)


def any_row_has_zero(matrix: list[list[int]]) -> bool:
    """True if any row contains a 0. Use any() with a generator expression."""
    return any(0 in row for row in matrix)


def squares_dict(n: int) -> dict[int, int]:
    """Return {1: 1, 2: 4, ..., n: n*n} with a dict comprehension."""
    return {i: i * i for i in range(1, n + 1)}


def fibonacci() -> Iterator[int]:
    """Infinite generator: 0, 1, 1, 2, 3, 5, ...
    Use `yield` in a `while True` loop.
    """
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def chunked(iterable: Iterable, size: int) -> Iterator[list]:
    """Generator that yields lists of `size` items from ANY iterable (it may
    be a generator, so you can't slice or use len). The last list may be
    shorter. Hint: it = iter(iterable); then islice(it, size) in a loop.

    >>> list(chunked(range(5), 2))
    [[0, 1], [2, 3], [4]]
    """
    it = iter(iterable)
    while batch := list(islice(it, size)):
        yield batch


def deep_flatten(nested: list) -> Iterator:
    """Generator that yields every non-list value from arbitrarily nested
    lists. Use recursion with `yield from`.

    >>> list(deep_flatten([1, [2, [3, [4]]], 5]))
    [1, 2, 3, 4, 5]
    """
    for item in nested:
        if isinstance(item, list):
            yield from deep_flatten(item)
        else:
            yield item


def first_match(items: Iterable, pred: Callable, default=None):
    """Return the first item where pred(item) is true, else `default`.
    One line: next() with a generator expression and a default.
    """
    return next((x for x in items if pred(x)), default)


def parse_numbers(lines: Iterable[str]) -> Iterator[int]:
    """Generator: strip each line, skip blank lines and lines starting with
    "#", and yield the rest as ints.

    >>> list(parse_numbers(["1", "  ", "# note", " 42 "]))
    [1, 42]
    """
    for line in lines:
        line = line.strip()
        if line and not line.startswith("#"):
            yield int(line)
