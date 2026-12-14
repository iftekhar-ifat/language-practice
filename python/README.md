# Python warm-up

These exercises are for someone who already knows how to program and wants to
get back into writing Python. They cover Python's own syntax, the methods on
built-in types, the standard library, and the places where Python behaves
differently from other languages.

Each file in `exercises/` starts with a short "Things to know" section. After
that come functions with a description and a `raise NotImplementedError` line.
Replace that line with your code, then run the tests.

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs pytest on the first run.

```bash
cd python
uv run pytest tests/test_ex01_strings.py
```

## How to work

1. Read the "Things to know" section at the top of the exercise file.
2. Write one function.
3. Run only that function's test:

```bash
uv run pytest tests/test_ex01_strings.py -k caesar
```

4. When the whole file passes, go to the next one.

Run everything with `uv run pytest`. Add `-x` to stop at the first failure.

## Exercises

| #   | File                                | What you practise                                                                                                           |
| --- | ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| 01  | `ex01_strings.py`                   | split/join/partition, slicing, ord/chr, f-string format specs                                                               |
| 02  | `ex02_lists_tuples.py`              | list methods, sort vs sorted, sort keys, slice assignment, star unpacking, zip, enumerate                                   |
| 03  | `ex03_dicts.py`                     | get, setdefault, pop, the `\|` merge, comprehensions, sorting by value, deleting while looping                              |
| 04  | `ex04_sets.py`                      | set operators, subset checks, discard vs remove, frozenset, ordered dedupe                                                  |
| 05  | `ex05_comprehensions_generators.py` | nested comprehensions, generator expressions, any/all, yield, yield from, next()                                            |
| 06  | `ex06_collections.py`               | Counter, defaultdict, deque, namedtuple, OrderedDict, heapq, bisect                                                         |
| 07  | `ex07_functions.py`                 | \*args/\*\*kwargs, keyword-only arguments, the mutable default trap, closures, nonlocal, decorators, partial, reduce, cache |
| 08  | `ex08_itertools.py`                 | zip_longest, groupby, accumulate, combinations, permutations, product, pairwise, cycle, islice                              |
| 09  | `ex09_classes.py`                   | dunder methods, @property, @classmethod, dataclasses (order, frozen, default_factory), super()                              |
| 10  | `ex10_errors_context.py`            | try/except/else/finally, custom exceptions, `raise ... from`, context managers                                              |
| 11  | `ex11_gotchas.py`                   | floor division with negatives, banker's rounding, aliasing, deepcopy, `or` defaults, walrus, match                          |
| 12  | `ex12_interview_toolkit.py`         | the patterns NeetCode solutions use: hash maps, stacks, BFS with deque, heaps, bisect, @cache                               |

The order is a suggestion. Files 01 to 04 are the basics, and 12 is the
bridge to NeetCode.

## Solutions

`solutions/` has a reference answer for every exercise. Open a file only after
your own version passes, and compare the two. Often the reference uses a
shorter built-in you didn't know about.

To check that the tests pass against the solutions:

```bash
SOLUTIONS=1 uv run pytest
```

## Starting over

To reset an exercise file, check it out from git again:

```bash
git checkout -- exercises/ex01_strings.py
```
