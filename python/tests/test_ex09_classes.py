import dataclasses

import pytest

from _load import load

m = load("ex09_classes")


def test_vector_basics():
    v = m.Vector(3, 4)
    assert repr(v) == "Vector(3, 4)"
    assert v == m.Vector(3, 4)
    assert v != m.Vector(4, 3)
    assert v != (3, 4)


def test_vector_operators():
    v = m.Vector(3, 4)
    assert v + m.Vector(1, 1) == m.Vector(4, 5)
    assert v - m.Vector(1, 1) == m.Vector(2, 3)
    assert v * 2 == m.Vector(6, 8)
    assert 2 * v == m.Vector(6, 8)
    assert abs(v) == 5.0


def test_vector_unpacking():
    x, y = m.Vector(7, 8)
    assert (x, y) == (7, 8)


def test_temperature():
    t = m.Temperature(25)
    assert t.celsius == 25
    assert t.fahrenheit == 77.0
    t.fahrenheit = 212
    assert t.celsius == pytest.approx(100.0)
    t.celsius = 0
    assert t.fahrenheit == 32.0


def test_temperature_validation():
    t = m.Temperature(0)
    with pytest.raises(ValueError):
        t.celsius = -300
    assert t.celsius == 0
    with pytest.raises(ValueError):
        m.Temperature(-300)


def test_playlist_container():
    p = m.Playlist(["a", "b"])
    p.add("c")
    assert len(p) == 3
    assert list(p) == ["a", "b", "c"]
    assert "b" in p and "z" not in p
    assert p[0] == "a" and p[-1] == "c"
    assert p[0:2] == ["a", "b"]
    assert len(m.Playlist()) == 0


def test_playlists_do_not_share_songs():
    songs = ["x"]
    p = m.Playlist(songs)
    p.add("y")
    assert songs == ["x"], "copy the list you are given"


def test_playlist_from_text():
    p = m.Playlist.from_text("x, y ,z")
    assert isinstance(p, m.Playlist)
    assert list(p) == ["x", "y", "z"]


def test_version_is_a_dataclass():
    assert dataclasses.is_dataclass(m.Version)
    v = m.Version(1, 2, 3)
    assert repr(v) == "Version(major=1, minor=2, patch=3)"
    assert v == m.Version(1, 2, 3)
    assert str(v) == "1.2.3"


def test_version_ordering_and_parse():
    assert m.Version(1, 2, 3) < m.Version(1, 10, 0)
    versions = [m.Version.parse(s) for s in ["1.10.0", "1.2.3", "0.9.9"]]
    assert [str(v) for v in sorted(versions)] == ["0.9.9", "1.2.3", "1.10.0"]
    assert max(versions) == m.Version(1, 10, 0)


def test_version_is_frozen_and_hashable():
    v = m.Version(1, 0, 0)
    with pytest.raises(dataclasses.FrozenInstanceError):
        v.major = 5
    assert len({m.Version(1, 0, 0), m.Version(1, 0, 0)}) == 1


def test_shopping_cart():
    assert dataclasses.is_dataclass(m.ShoppingCart)
    cart = m.ShoppingCart("ada")
    cart.add("tea", 3.5)
    cart.add("cake", 2.0)
    assert cart.total == 5.5
    assert m.ShoppingCart("bo").items == [], "each cart needs its own list"


def test_shapes():
    sq = m.Square(2)
    assert isinstance(sq, m.Rectangle)
    assert sq.width == sq.height == 2
    assert sq.area() == 4
    assert sq.describe() == "Square with area 4.00"
    assert m.Rectangle(2, 3.5).describe() == "Rectangle with area 7.00"
