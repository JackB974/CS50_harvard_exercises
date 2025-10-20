from seasons import get_date
import pytest


def test_date():
    with pytest.raises(TypeError):
        get_date("February 9th, 1959")
