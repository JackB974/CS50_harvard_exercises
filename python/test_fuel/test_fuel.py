from fuel import convert, gauge
import pytest

def test_fraction():
    assert convert("4 / 4") == 100

def test_print():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge (50) == "50%"

def test_ValueError():
    with pytest.raises(ValueError):
        convert("cat/4")
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

