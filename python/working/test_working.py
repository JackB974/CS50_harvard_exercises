from working import convert
import pytest

def test_colon():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("8:00 PM to 8:00 AM") == "20:00 to 08:00"

def test_no_colon():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 PM to 5 AM") == "21:00 to 05:00"

def test_colon_no_colon():
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10:00 PM to 5 AM") == "22:00 to 05:00"

def test_ValueError():
    with pytest.raises(ValueError):
        convert("9-5")
    with pytest.raises(ValueError):
        convert("10:60 AM to 13:00 PM")
