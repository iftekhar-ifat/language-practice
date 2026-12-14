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
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __add__(self, other: Vector) -> Vector:
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector) -> Vector:
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k: float) -> Vector:
        return Vector(self.x * k, self.y * k)

    # Add the method that makes `2 * v` work.
    def __rmul__(self, k: float) -> Vector:
        return self * k

    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)

    def __iter__(self):
        yield self.x
        yield self.y


class Temperature:
    """Stores a temperature in Celsius.

    t = Temperature(25)
    t.celsius          -> 25
    t.fahrenheit       -> 77.0      (celsius * 9 / 5 + 32)
    t.fahrenheit = 212 -> t.celsius becomes 100.0
    t.celsius = -300   -> raises ValueError (below -273.15)
    Temperature(-300)  -> raises ValueError too
    """

    def __init__(self, celsius: float):
        self.celsius = celsius  # goes through the setter

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        self.celsius = (value - 32) * 5 / 9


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
        self.songs = list(songs) if songs else []

    def add(self, song: str) -> None:
        self.songs.append(song)

    def __len__(self) -> int:
        return len(self.songs)

    def __iter__(self):
        return iter(self.songs)

    def __contains__(self, song: str) -> bool:
        return song in self.songs

    def __getitem__(self, index):
        return self.songs[index]

    # Add a classmethod `from_text(cls, text)` that splits on commas and strips.
    @classmethod
    def from_text(cls, text: str) -> Playlist:
        return cls([s.strip() for s in text.split(",")])


@dataclass(order=True, frozen=True)
class Version:
    """A semantic version like 1.2.3."""

    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text: str) -> Version:
        major, minor, patch = (int(part) for part in text.split("."))
        return cls(major, minor, patch)

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


@dataclass
class ShoppingCart:
    """A cart for one owner."""

    owner: str
    items: list[tuple[str, float]] = field(default_factory=list)

    def add(self, name: str, price: float) -> None:
        self.items.append((name, price))

    @property
    def total(self) -> float:
        return sum(price for _, price in self.items)


class Shape:
    """Base class. Subclasses implement area()."""

    def area(self) -> float:
        raise NotImplementedError

    def describe(self) -> str:
        """Return e.g. "Square with area 4.00". Use type(self).__name__."""
        return f"{type(self).__name__} with area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Square(Rectangle):
    """A Rectangle with equal sides. Call the parent __init__ with super()."""

    def __init__(self, side: float):
        super().__init__(side, side)
