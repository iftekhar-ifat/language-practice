"""
07 - Functions, closures and decorators

Things to know
--------------
- Default values are evaluated ONCE, when the function is defined. A mutable
  default (def f(x=[])) is shared between calls. Use None and create inside.
- *args collects extra positional arguments into a tuple; **kwargs collects
  extra keyword arguments into a dict.
- Arguments after a bare `*` are keyword-only: def f(a, *, flag=False).
  Arguments before `/` are positional-only: def f(a, b, /).
- Unpack when calling: f(*my_list, **my_dict).
- lambda x: x * 2 is a one-expression function, mostly used for key=.
- Functions are objects: pass them around, store them, return them.
- A closure is an inner function that remembers variables of the outer one.
  To ASSIGN to such a variable inside the inner function, declare `nonlocal`.
- A decorator is a function that takes a function and returns a new one.
  @deco above def f is the same as f = deco(f). Use @functools.wraps(func)
  on the wrapper to keep the original name and docstring.
- functools: partial(f, x=1) pre-fills arguments; reduce(f, items, start)
  folds a list; @cache / @lru_cache(maxsize=None) memoize a function.
- Type hints are not checked at runtime.
"""

import functools
from functools import cache, partial, reduce
from typing import Callable


def append_item(item, items: list | None = None) -> list:
    """Append item to `items` and return it. If `items` is not given, start a
    NEW empty list on every call (avoid the mutable default trap).
    """
    if items is None:
        items = []
    items.append(item)
    return items


def total(*nums: float, start: float = 0) -> float:
    """Return start + the sum of any number of positional arguments.

    >>> total(1, 2, 3, start=10)
    16
    """
    return start + sum(nums)


def describe(name: str, **info) -> str:
    """Return "name: key1=value1, key2=value2" with keys in alphabetical
    order, or just "name" when there is no extra info.

    >>> describe("ada", lang="python", age=36)
    'ada: age=36, lang=python'
    """
    if not info:
        return name
    details = ", ".join(f"{k}={v}" for k, v in sorted(info.items()))
    return f"{name}: {details}"


def connect(host: str, port: int = 5432, *, timeout: int = 10) -> str:
    """Return "host:port (timeout=Ns)". `timeout` must be keyword-only, so
    connect("db", 1, 2) raises TypeError.
    """
    return f"{host}:{port} (timeout={timeout}s)"


def call_with(func: Callable, args: list, kwargs: dict):
    """Call func with the positional args from the list and the keyword args
    from the dict, and return the result. Use * and ** unpacking.
    """
    return func(*args, **kwargs)


def make_counter() -> Callable[[], int]:
    """Return a function that returns 1, then 2, then 3, ... on each call.
    Each counter made by make_counter() is independent. Use a closure and
    `nonlocal`.
    """
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


def compose(*funcs: Callable) -> Callable:
    """Return a function that applies funcs from RIGHT to LEFT:
    compose(f, g, h)(x) == f(g(h(x))). compose() returns the identity.
    Try functools.reduce.
    """
    return reduce(lambda f, g: lambda x: f(g(x)), funcs, lambda x: x)


def make_power(exp: int) -> Callable[[int], int]:
    """Return a function base -> base ** exp, built with functools.partial
    on the built-in pow (pow accepts exp= as a keyword).
    """
    return partial(pow, exp=exp)


@cache
def grid_paths(rows: int, cols: int) -> int:
    """Number of paths from the top-left to the bottom-right cell of a
    rows x cols grid, moving only right or down. Recursive.
    """
    if rows == 1 or cols == 1:
        return 1
    return grid_paths(rows - 1, cols) + grid_paths(rows, cols - 1)


def count_calls(func: Callable) -> Callable:
    """Decorator. The returned wrapper calls func, passes all arguments
    through, and counts calls in an attribute `wrapper.calls` (starts at 0).
    Keep the original __name__ and __doc__ with functools.wraps.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper
