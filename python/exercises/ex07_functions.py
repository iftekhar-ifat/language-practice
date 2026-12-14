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
    raise NotImplementedError  # your code here


def total():
    """Change the signature so it accepts ANY number of positional numbers
    plus an optional keyword argument `start` (default 0).
    Return start + the sum of the numbers.

    >>> total(1, 2, 3, start=10)
    16
    """
    raise NotImplementedError  # your code here


def describe(name: str) -> str:
    """Change the signature so it also accepts any keyword arguments.
    Return "name: key1=value1, key2=value2" with keys in alphabetical
    order, or just "name" when there are no keyword arguments.

    >>> describe("ada", lang="python", age=36)
    'ada: age=36, lang=python'
    """
    raise NotImplementedError  # your code here


def connect(host: str, port: int = 5432, timeout: int = 10) -> str:
    """Return "host:port (timeout=Ns)", e.g. "db:5432 (timeout=10s)".
    Change the signature so `timeout` is keyword-only:
    connect("db", 1, 2) must raise TypeError, connect("db", timeout=2) works.
    """
    raise NotImplementedError  # your code here


def call_with(func: Callable, args: list, kwargs: dict):
    """Call func with the positional args from the list and the keyword args
    from the dict, and return the result. Use * and ** unpacking.
    """
    raise NotImplementedError  # your code here


def make_counter() -> Callable[[], int]:
    """Return a function that returns 1, then 2, then 3, ... on each call.
    Each counter made by make_counter() is independent. Use a closure and
    `nonlocal`.
    """
    raise NotImplementedError  # your code here


def compose(*funcs: Callable) -> Callable:
    """Return a function that applies funcs from RIGHT to LEFT:
    compose(f, g, h)(x) == f(g(h(x))). compose() returns the identity.
    Try functools.reduce.
    """
    raise NotImplementedError  # your code here


def make_power(exp: int) -> Callable[[int], int]:
    """Return a function base -> base ** exp, built with functools.partial
    on the built-in pow (pow accepts exp= as a keyword).
    """
    raise NotImplementedError  # your code here


def grid_paths(rows: int, cols: int) -> int:
    """Number of paths from the top-left to the bottom-right cell of a
    rows x cols grid, moving only right or down.
    Write it recursively: paths(r, c) = paths(r-1, c) + paths(r, c-1),
    and 1 when r == 1 or c == 1.
    The test uses an 18 x 18 grid, so add memoization with a decorator
    from functools (one line).
    """
    raise NotImplementedError  # your code here


def count_calls(func: Callable) -> Callable:
    """Decorator. The returned wrapper calls func, passes all arguments
    through, and counts calls in an attribute `wrapper.calls` (starts at 0).
    Keep the original __name__ and __doc__ with functools.wraps.
    """
    raise NotImplementedError  # your code here
