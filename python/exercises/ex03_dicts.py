"""
03 - Dictionaries

Things to know
--------------
- d[k] raises KeyError if k is missing. d.get(k) returns None, d.get(k, default)
  returns the default.
- d.setdefault(k, default) returns d[k], inserting the default first if k is
  missing. Handy for "dict of lists": d.setdefault(key, []).append(x).
- d.pop(k) removes and returns (KeyError if missing); d.pop(k, default) does not raise.
  d.popitem() removes the LAST inserted pair.
- d.keys(), d.values(), d.items() are live views. `k in d` checks KEYS, in O(1).
- Dicts keep insertion order (guaranteed since Python 3.7).
- Merging: d.update(other) changes d in place. `a | b` returns a new dict
  (right side wins); `a |= b` updates a. {**a, **b} also works.
- Comprehension: {k: v for k, v in pairs if v}.
- dict.fromkeys(keys, value) makes a dict with the same value for every key.
- Keys must be hashable: str, int, tuple, frozenset work. list and dict don't.
- You cannot add or delete keys while looping over the dict itself.
  Loop over list(d) instead.
- Sorting by value: sorted(d.items(), key=lambda kv: kv[1]).
"""


def word_count(text: str) -> dict[str, int]:
    """Count words (split on whitespace), lowercased. Use d.get(word, 0).

    >>> word_count("the cat The dog")
    {'the': 2, 'cat': 1, 'dog': 1}
    """
    raise NotImplementedError  # your code here


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """Map each first letter to the words that start with it, keeping input
    order. Use setdefault. Skip empty strings.

    >>> group_by_first_letter(["apple", "bee", "ant"])
    {'a': ['apple', 'ant'], 'b': ['bee']}
    """
    raise NotImplementedError  # your code here


def invert(d: dict) -> dict:
    """Swap keys and values. Several keys can share a value, so each new value
    is a list of the old keys (in insertion order).

    >>> invert({"a": 1, "b": 2, "c": 1})
    {1: ['a', 'c'], 2: ['b']}
    """
    raise NotImplementedError  # your code here


def merge_settings(defaults: dict, overrides: dict) -> dict:
    """Return a NEW dict with all defaults, replaced by overrides where both
    have a key. Do not change either input. Use the | operator.
    """
    raise NotImplementedError  # your code here


def top_n_by_value(d: dict[str, int], n: int) -> list[str]:
    """Return the n keys with the highest values, highest first. Break ties
    by key in alphabetical order.

    >>> top_n_by_value({"a": 1, "b": 3, "c": 3, "d": 2}, 3)
    ['b', 'c', 'd']
    """
    raise NotImplementedError  # your code here


def drop_falsy(d: dict) -> dict:
    """Return a new dict without the pairs whose value is falsy
    (0, "", None, [], {}, False). Use a dict comprehension.
    """
    raise NotImplementedError  # your code here


def nested_get(d: dict, path: list, default=None):
    """Follow `path` through nested dicts. Return `default` if any key is
    missing or a value on the way is not a dict.

    >>> nested_get({"a": {"b": {"c": 5}}}, ["a", "b", "c"])
    5
    >>> nested_get({"a": {"b": 1}}, ["a", "x"], "none")
    'none'
    """
    raise NotImplementedError  # your code here


def delete_keys_with_prefix(d: dict[str, object], prefix: str) -> None:
    """Delete, IN PLACE, every key that starts with `prefix`. Return None.
    Remember: you can't delete from a dict while looping over it directly.
    """
    raise NotImplementedError  # your code here


def index_by(records: list[dict], field: str) -> dict:
    """Build a lookup dict from a list of records, keyed by `field`.
    If two records share a key, the later one wins.

    >>> index_by([{"id": 1, "n": "a"}, {"id": 2, "n": "b"}], "id")
    {1: {'id': 1, 'n': 'a'}, 2: {'id': 2, 'n': 'b'}}
    """
    raise NotImplementedError  # your code here
