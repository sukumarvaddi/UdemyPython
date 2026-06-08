import importlib

_mod = importlib.import_module("1_functions")
multiply = _mod.multiply


def test_multiply():
    assert(multiply() == 42.0)