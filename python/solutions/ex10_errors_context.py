"""
10 - Exceptions and context managers

Things to know
--------------
- try / except / else / finally:
  except runs on a matching error, else runs only if NO error happened,
  finally ALWAYS runs (even after return).
- Catch specific types: except (ValueError, TypeError) as e.
  A bare `except:` also catches KeyboardInterrupt; avoid it.
- `raise` alone inside except re-raises the current error.
- `raise NewError("msg") from err` chains errors; the original is kept in
  new_error.__cause__.
- Custom exceptions subclass Exception. They can carry extra attributes.
- Python style is EAFP ("easier to ask forgiveness than permission"): try the
  operation and catch the error, instead of checking everything first.
- `with` calls __enter__ at the start and __exit__(exc_type, exc, tb) at the
  end, even on error. If __exit__ returns True, the error is suppressed.
  The value returned by __enter__ is what `as` binds to.
- contextlib.contextmanager turns a generator into a context manager:
  code before `yield` is enter, code after is exit (put it in finally).
- contextlib.suppress(KeyError) ignores that error inside the block.
"""

from contextlib import contextmanager


def safe_int(value, default: int = 0) -> int:
    """int(value), or `default` if conversion raises ValueError or TypeError."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


class InsufficientFunds(Exception):
    """Raised when a withdrawal is bigger than the balance."""

    def __init__(self, balance: float, amount: float):
        super().__init__(f"cannot withdraw {amount} from {balance}")
        self.balance = balance
        self.amount = amount


def withdraw(balance: float, amount: float) -> float:
    """Return the new balance. Raise ValueError if amount <= 0 and
    InsufficientFunds if amount > balance.
    """
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount


class ConfigError(Exception):
    pass


def parse_port(line: str) -> int:
    """Parse "port=8080" and return 8080.
    If the number part is not an int, raise ConfigError chained FROM the
    original ValueError (so err.__cause__ is the ValueError).
    If there's no "=", raise ConfigError too.
    """
    key, sep, value = line.partition("=")
    if not sep:
        raise ConfigError(f"missing '=' in {line!r}")
    try:
        return int(value)
    except ValueError as err:
        raise ConfigError(f"bad port {value!r}") from err


def divide_with_log(a: float, b: float, log: list[str]) -> float | None:
    """Divide a by b and append to `log` which blocks ran:
    - success:          ["try", "else", "finally"], returns a / b
    - ZeroDivisionError: ["try", "except", "finally"], returns None
    Use try / except / else / finally.
    """
    try:
        log.append("try")
        result = a / b
    except ZeroDivisionError:
        log.append("except")
        return None
    else:
        log.append("else")
        return result
    finally:
        log.append("finally")


class Recorder:
    """A context manager (class-based).

    events = []
    with Recorder(events) as r:   # appends "enter"; `r` is the Recorder itself
        ...
    # appends "exit" when the block ends.

    If the block raises, also append the exception class name (e.g.
    "ValueError") BEFORE "exit". Suppress ValueError only; let any other
    error propagate.
    """

    def __init__(self, events: list[str]):
        self.events = events

    def __enter__(self):
        self.events.append("enter")
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        if exc_type is not None:
            self.events.append(exc_type.__name__)
        self.events.append("exit")
        return exc_type is not None and issubclass(exc_type, ValueError)


@contextmanager
def temporary_attr(obj, name: str, value):
    """Inside the with-block obj.<name> is `value`; afterwards the old value
    is restored, even if the block raised.
    """
    old = getattr(obj, name)
    setattr(obj, name, value)
    try:
        yield obj
    finally:
        setattr(obj, name, old)
