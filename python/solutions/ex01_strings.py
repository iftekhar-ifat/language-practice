"""
01 - Strings

Things to know
--------------
- Strings are immutable. `s[0] = "x"` is an error. You always build a new string.
- To build a string in a loop, collect pieces in a list, then `"".join(parts)`.
  Repeated `s += piece` works but is slow for long loops.
- `s.split()` with no argument splits on any run of whitespace and drops empty parts.
  `s.split(",")` keeps empty parts: "a,,b".split(",") == ["a", "", "b"].
- `s.partition("=")` returns (before, sep, after) and splits only at the first match.
  `s.rpartition(".")` does the same from the right.
- `strip()`, `lstrip()`, `rstrip()` remove whitespace, or the characters you pass.
- `find()` returns -1 when missing. `index()` raises ValueError.
- `startswith()` and `endswith()` accept a tuple: name.endswith((".jpg", ".png")).
- Checks: isdigit, isalpha, isalnum, isspace, isupper, islower.
- Slicing: s[start:stop:step]. s[::-1] is the reversed string. Slices never raise IndexError.
- `ord("a") == 97` and `chr(97) == "a"`.
- f-string formatting: f"{x:.2f}", f"{name:<10}", f"{n:>5}", f"{n:05d}", f"{n:,}", f"{x!r}".
- `"ell" in "hello"` checks for a substring.
- Strings compare by Unicode code point: "Z" < "a" is True.
"""


def normalize_whitespace(s: str) -> str:
    """Remove leading/trailing whitespace and collapse every run of whitespace
    (spaces, tabs, newlines) into a single space.

    >>> normalize_whitespace("  hello \\t  world \\n")
    'hello world'
    """
    return " ".join(s.split())


def is_palindrome(s: str) -> bool:
    """True if `s` reads the same backwards, ignoring case and any character
    that is not a letter or digit.

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    """
    cleaned = [c.lower() for c in s if c.isalnum()]
    return cleaned == cleaned[::-1]


def caesar_shift(s: str, k: int) -> str:
    """Shift every ASCII letter k places forward in the alphabet, wrapping
    around (z -> a). Keep the case. Leave other characters unchanged.
    k can be negative or larger than 26.
    Hint: ord(), chr(), and the % operator.

    >>> caesar_shift("Hello, World!", 3)
    'Khoor, Zruog!'
    """
    out = []
    for c in s:
        if "a" <= c <= "z":
            out.append(chr((ord(c) - ord("a") + k) % 26 + ord("a")))
        elif "A" <= c <= "Z":
            out.append(chr((ord(c) - ord("A") + k) % 26 + ord("A")))
        else:
            out.append(c)
    return "".join(out)


def split_key_value(line: str) -> tuple[str, str]:
    """Split "key = value" into (key, value), both stripped.
    Split only at the FIRST "=" (the value may contain "=").
    Raise ValueError if there is no "=".
    Hint: str.partition.

    >>> split_key_value("  url = https://x.com/?a=1 ")
    ('url', 'https://x.com/?a=1')
    """
    key, sep, value = line.partition("=")
    if not sep:
        raise ValueError(f"no '=' in {line!r}")
    return key.strip(), value.strip()


def file_extension(path: str) -> str:
    """Return the text after the last "." of the file name (lowercased),
    or "" if the file name has no ".". Only look at the part after the last "/".

    >>> file_extension("docs/v1.2/Report.PDF")
    'pdf'
    >>> file_extension("src.d/Makefile")
    ''
    """
    name = path.rpartition("/")[2]
    _, dot, ext = name.rpartition(".")
    return ext.lower() if dot else ""


def compress(s: str) -> str:
    """Run-length encode: "aaabccdddd" -> "a3b1c2d4". Empty string -> "".
    Build the result with a list and "".join.
    """
    if not s:
        return ""
    parts = []
    current, count = s[0], 0
    for c in s:
        if c == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current, count = c, 1
    parts.append(f"{current}{count}")
    return "".join(parts)


def price_table(items: list[tuple[str, float]]) -> str:
    """Return one line per item: the name left-aligned in 10 characters,
    then the price right-aligned in 8 characters with 2 decimals.
    Lines are joined with "\\n" (no trailing newline).
    Use an f-string format spec.

    >>> print(price_table([("tea", 3.5), ("cake", 12)]))
    tea           3.50
    cake         12.00
    """
    return "\n".join(f"{name:<10}{price:>8.2f}" for name, price in items)


def count_vowels(s: str) -> dict[str, int]:
    """Return how many times each vowel (a, e, i, o, u) appears in `s`,
    ignoring case. Every vowel is a key, even with count 0.
    Hint: str.count, or a dict comprehension.

    >>> count_vowels("Banana")
    {'a': 3, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    """
    low = s.lower()
    return {v: low.count(v) for v in "aeiou"}
