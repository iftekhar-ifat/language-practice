"""
09 - Classes, dunder methods and dataclasses

Things to know
--------------
- `self` is explicit: every method takes it as the first parameter.
- Attributes set in __init__ belong to the instance. Attributes in the class
  body belong to the class and are shared.
- "Dunder" (double underscore) methods hook into syntax:
  __repr__ (repr() and the REPL), __str__ (str(), print), __eq__ (==),
  __lt__ (<, used by sorted), __hash__ (sets and dict keys), __len__ (len),
  __iter__ (for loops, unpacking), __contains__ (in), __getitem__ (obj[i]),
  __add__ (+), __mul__ (*), __rmul__ (3 * obj), __abs__ (abs()), __bool__.
- If you define __eq__ without __hash__, instances become unhashable.
- Return NotImplemented (not raise) from an operator when the other type is
  not supported.
- @property makes a method read like an attribute. Add a setter with
  @name.setter to validate assignments.
- @classmethod gets the class as `cls`; used for alternative constructors
  like Version.parse("1.2.3"). @staticmethod gets neither self nor cls.
- @dataclass writes __init__, __repr__ and __eq__ for you from annotated
  fields. order=True adds <, <=, >, >=. frozen=True makes it immutable (and
  hashable). Mutable defaults need field(default_factory=list).
- super().__init__(...) calls the parent's method.
- type(self).__name__ is the class name of the actual object.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field


class Vector:
    """A 2D vector.

    v = Vector(3, 4)
    repr(v)            -> "Vector(3, 4)"
    v + Vector(1, 1)   -> Vector(4, 5)
    v - Vector(1, 1)   -> Vector(2, 3)
    v * 2 and 2 * v    -> Vector(6, 8)
    abs(v)             -> 5.0
    v == Vector(3, 4)  -> True
    x, y = v           (needs __iter__)
    """

    def __init__(self, x: float, y: float):
        raise NotImplementedError  # your code here

    def __repr__(self) -> str:
        raise NotImplementedError  # your code here

    def __eq__(self, other) -> bool:
        raise NotImplementedError  # your code here

    def __add__(self, other: Vector) -> Vector:
        raise NotImplementedError  # your code here

    def __sub__(self, other: Vector) -> Vector:
        raise NotImplementedError  # your code here

    def __mul__(self, k: float) -> Vector:
        raise NotImplementedError  # your code here

    # Add the method that makes `2 * v` work.
    pass  # your code here

    def __abs__(self) -> float:
        raise NotImplementedError  # your code here

    def __iter__(self):
        raise NotImplementedError  # your code here


class Temperature:
    """Stores a temperature in Celsius. Use @property and setters.

    t = Temperature(25)
    t.celsius          -> 25
    t.fahrenheit       -> 77.0      (celsius * 9 / 5 + 32)
    t.fahrenheit = 212 -> t.celsius becomes 100.0
    t.celsius = -300   -> raises ValueError (below -273.15)
    Temperature(-300)  -> raises ValueError too
    """

    def __init__(self, celsius: float):
        raise NotImplementedError  # your code here


class Playlist:
    """A container of song titles.

    p = Playlist(["a", "b"])
    p.add("c")
    len(p)          -> 3
    list(p)         -> ["a", "b", "c"]
    "b" in p        -> True
    p[0], p[-1]     -> "a", "c"
    p[0:2]          -> ["a", "b"]   (slicing works if you pass the index on)
    Playlist.from_text("x, y ,z") -> Playlist with ["x", "y", "z"]
    """

    def __init__(self, songs: list[str] | None = None):
        raise NotImplementedError  # your code here

    def add(self, song: str) -> None:
        raise NotImplementedError  # your code here

    def __len__(self) -> int:
        raise NotImplementedError  # your code here

    def __iter__(self):
        raise NotImplementedError  # your code here

    def __contains__(self, song: str) -> bool:
        raise NotImplementedError  # your code here

    def __getitem__(self, index):
        raise NotImplementedError  # your code here

    # Add a classmethod `from_text(cls, text)` that splits on commas and strips.
    pass  # your code here


class Version:
    """A semantic version like 1.2.3. Make it a dataclass with fields
    major, minor, patch (ints), so that:

    Version(1, 2, 3)                      -> repr "Version(major=1, minor=2, patch=3)"
    Version(1, 2, 3) == Version(1, 2, 3)  -> True
    Version(1, 2, 3) < Version(1, 10, 0)  -> True   (order=True)
    v.major = 5                           -> raises (frozen=True)
    {Version(1, 0, 0)}                    -> works (frozen makes it hashable)
    Version.parse("1.2.3")                -> Version(1, 2, 3)   (classmethod)
    str(Version(1, 2, 3))                 -> "1.2.3"
    """


class ShoppingCart:
    """Make this a dataclass with fields `owner: str` and
    `items: list[tuple[str, float]]` that defaults to a NEW empty list
    for every cart (field(default_factory=...)).

    cart = ShoppingCart("ada")
    cart.add("tea", 3.5)
    cart.total  -> 3.5   (a property)
    ShoppingCart("bo").items -> []   (not shared with ada's cart)
    """


class Shape:
    """Base class. Subclasses implement area()."""

    def area(self) -> float:
        raise NotImplementedError

    def describe(self) -> str:
        """Return e.g. "Square with area 4.00". Use type(self).__name__."""
        raise NotImplementedError  # your code here


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        raise NotImplementedError  # your code here

    def area(self) -> float:
        raise NotImplementedError  # your code here


class Square(Rectangle):
    """A Rectangle with equal sides. Call the parent __init__ with super()."""

    def __init__(self, side: float):
        raise NotImplementedError  # your code here
