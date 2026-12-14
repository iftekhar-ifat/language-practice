import types

import pytest

from _load import load

m = load("ex10_errors_context")


def test_safe_int():
    assert m.safe_int("42") == 42
    assert m.safe_int("4x") == 0
    assert m.safe_int(None, -1) == -1
    assert m.safe_int(3.9) == 3


def test_insufficient_funds_exception():
    err = m.InsufficientFunds(10, 25)
    assert isinstance(err, Exception)
    assert err.balance == 10 and err.amount == 25
    assert "10" in str(err) and "25" in str(err)


def test_withdraw():
    assert m.withdraw(100, 30) == 70
    with pytest.raises(m.InsufficientFunds) as info:
        m.withdraw(10, 25)
    assert info.value.amount == 25
    with pytest.raises(ValueError):
        m.withdraw(10, 0)


def test_parse_port():
    assert m.parse_port("port=8080") == 8080


def test_parse_port_chains_the_original_error():
    with pytest.raises(m.ConfigError) as info:
        m.parse_port("port=eighty")
    assert isinstance(info.value.__cause__, ValueError)
    with pytest.raises(m.ConfigError):
        m.parse_port("port 8080")


def test_divide_with_log():
    log = []
    assert m.divide_with_log(6, 3, log) == 2
    assert log == ["try", "else", "finally"]
    log = []
    assert m.divide_with_log(1, 0, log) is None
    assert log == ["try", "except", "finally"]


def test_recorder_normal_block():
    events = []
    with m.Recorder(events) as r:
        assert isinstance(r, m.Recorder)
        events.append("body")
    assert events == ["enter", "body", "exit"]


def test_recorder_suppresses_value_error_only():
    events = []
    with m.Recorder(events):
        raise ValueError("ignored")
    assert events == ["enter", "ValueError", "exit"]

    events = []
    with pytest.raises(KeyError):
        with m.Recorder(events):
            raise KeyError("boom")
    assert events == ["enter", "KeyError", "exit"]


def test_temporary_attr():
    obj = types.SimpleNamespace(debug=False)
    with m.temporary_attr(obj, "debug", True):
        assert obj.debug is True
    assert obj.debug is False


class _Boom(Exception):
    pass


def test_temporary_attr_restores_after_error():
    obj = types.SimpleNamespace(level=1)
    with pytest.raises(_Boom):
        with m.temporary_attr(obj, "level", 99):
            assert obj.level == 99
            raise _Boom
    assert obj.level == 1
