"""Load the module under test.

By default the tests run against exercises/. Set SOLUTIONS=1 to run them
against solutions/ instead:  SOLUTIONS=1 uv run pytest
"""
import importlib
import os

PACKAGE = "solutions" if os.environ.get("SOLUTIONS") else "exercises"


def load(name: str):
    return importlib.import_module(f"{PACKAGE}.{name}")
