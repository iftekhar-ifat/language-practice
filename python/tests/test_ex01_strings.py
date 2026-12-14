from _load import load

m = load("ex01_strings")


def test_normalize_whitespace():
    assert m.normalize_whitespace("  hello \t  world \n") == "hello world"
    assert m.normalize_whitespace("one") == "one"
    assert m.normalize_whitespace("   ") == ""


def test_is_palindrome():
    assert m.is_palindrome("A man, a plan, a canal: Panama")
    assert m.is_palindrome("")
    assert m.is_palindrome("No 'x' in Nixon")
    assert not m.is_palindrome("race a car")


def test_caesar_shift():
    assert m.caesar_shift("Hello, World!", 3) == "Khoor, Zruog!"
    assert m.caesar_shift("xyz", 3) == "abc"
    assert m.caesar_shift("abc", -1) == "zab"
    assert m.caesar_shift("Abc", 29) == "Def"


def test_split_key_value():
    assert m.split_key_value("  url = https://x.com/?a=1 ") == ("url", "https://x.com/?a=1")
    assert m.split_key_value("a=") == ("a", "")


def test_split_key_value_without_equals_raises():
    import pytest

    with pytest.raises(ValueError):
        m.split_key_value("no equals here")


def test_file_extension():
    assert m.file_extension("docs/v1.2/Report.PDF") == "pdf"
    assert m.file_extension("archive.tar.gz") == "gz"
    assert m.file_extension("src.d/Makefile") == ""
    assert m.file_extension("Makefile") == ""


def test_compress():
    assert m.compress("aaabccdddd") == "a3b1c2d4"
    assert m.compress("a") == "a1"
    assert m.compress("") == ""
    assert m.compress("abab") == "a1b1a1b1"


def test_price_table():
    assert m.price_table([("tea", 3.5), ("cake", 12)]) == "tea           3.50\ncake         12.00"
    assert m.price_table([]) == ""


def test_count_vowels():
    assert m.count_vowels("Banana") == {"a": 3, "e": 0, "i": 0, "o": 0, "u": 0}
    assert m.count_vowels("EUOIA eu") == {"a": 1, "e": 2, "i": 1, "o": 1, "u": 2}
