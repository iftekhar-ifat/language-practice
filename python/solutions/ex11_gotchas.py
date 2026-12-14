"""
11 - Things Python does differently (gotchas)

Things to know
--------------
Numbers
- / always gives a float: 7 / 2 == 3.5. // is FLOOR division, rounding
  toward minus infinity: -7 // 2 == -4 (C/Java/JS truncation would give -3).
- % takes the sign of the divisor: -7 % 2 == 1. divmod(a, b) == (a // b, a % b).
- int(-3.7) truncates to -3. math.floor(-3.7) is -4.
- round() uses "banker's rounding": round(2.5) == 2, round(3.5) == 4.
- ints never overflow: 2 ** 200 is exact. float("inf") is bigger than any number.
- ** is power; ^ is bitwise XOR, not power.

Values and names
- `a = b` makes both names point to the SAME object. Nothing is copied.
- copy.copy(x) is shallow (inner lists are shared); copy.deepcopy(x) copies all.
- [[0] * 3] * 3 repeats the SAME inner list 3 times.
- `is` checks identity, == checks equality. Use `is` only for None
  (x is None), True/False singletons and sentinels.
- `lst += [1]` mutates the list in place; `lst = lst + [1]` makes a new one.

Truthiness and operators
- Falsy: None, False, 0, 0.0, "", [], {}, set(), range(0). Everything else is truthy.
- `a or b` returns a if a is truthy, else b (not a bool!). `a and b` returns
  a if a is falsy, else b.
- Comparisons chain: 0 <= x < 10 means 0 <= x and x < 10.
- The walrus := assigns inside an expression: while (line := f.readline()):
- There's no ++ / --, no switch (there is `match` since 3.10), and no
  ternary `?:` (use `a if cond else b`).
"""

import copy
from decimal import ROUND_HALF_UP, Decimal
from typing import Iterable


def make_grid(rows: int, cols: int, fill=0) -> list[list]:
    """Return a rows x cols grid where every row is a separate list
    (changing one cell must not change other rows).
    """
    return [[fill] * cols for _ in range(rows)]


def trunc_div(a: int, b: int) -> int:
    """Integer division that rounds toward ZERO, like C, Java or JavaScript:
    trunc_div(-7, 2) == -3 (but -7 // 2 == -4). Work with ints only
    (no float division), so it also works for huge numbers.
    """
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def digit_sum(n: int) -> int:
    """Sum of the decimal digits of a non-negative int (may be huge, like
    2 ** 1000). Use a loop with divmod, not str().
    """
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total


def display_name(user: dict) -> str:
    """Return the user's "nickname" if it is set and non-empty, else their
    "name" if non-empty, else "anonymous". One line with `or`.
    """
    return user.get("nickname") or user.get("name") or "anonymous"


def safe_copy(config: dict) -> dict:
    """Return a copy of a nested config so that changing the copy, at any
    depth, never changes the original.
    """
    return copy.deepcopy(config)


def is_valid_percent(x: float) -> bool:
    """True if 0 <= x <= 100. Use one chained comparison."""
    return 0 <= x <= 100


def lines_until_blank(lines: Iterable[str]) -> list[str]:
    """Return the lines before the first blank (whitespace-only) line, or all
    lines if there is none. Use the walrus operator with next(it, "") in a
    while loop.
    """
    it = iter(lines)
    out = []
    while (line := next(it, "")).strip():
        out.append(line)
    return out


def round_half_up(x: float, ndigits: int = 0) -> float:
    """Round like in school (halves away from zero), not banker's rounding:
    round_half_up(2.5) == 3.0, round_half_up(0.125, 2) == 0.13,
    round_half_up(-2.5) == -3.0. Return a float.
    Hint: Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP).
    """
    step = Decimal(1).scaleb(-ndigits)
    return float(Decimal(str(x)).quantize(step, rounding=ROUND_HALF_UP))


def find_max_or_none(nums: list[int]):
    """Return the largest number, or None for an empty list.
    Careful: nums may contain 0 or negatives, so don't write `if not result`.
    Use `is None` where you need a check.
    """
    best = None
    for n in nums:
        if best is None or n > best:
            best = n
    return best


def classify(value) -> str:
    """Use a `match` statement:
    - 0                    -> "zero"
    - any other int        -> "int"
    - a str                -> "str"
    - a 2-item list/tuple  -> "pair"
    - anything else        -> "other"
    Note: bool is a subclass of int; True should give "int" here.
    """
    match value:
        case 0:
            return "zero"
        case int():
            return "int"
        case str():
            return "str"
        case [_, _]:
            return "pair"
        case _:
            return "other"
