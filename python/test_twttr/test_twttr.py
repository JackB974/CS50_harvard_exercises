from twttr import shorten

def test_a():
    assert shorten("cat") == "ct"
    assert shorten("CAT") == "CT"

def test_e():
    assert shorten("yes") == "ys"
    assert shorten("YES") == "YS"

def test_i():
    assert shorten("milk") == "mlk"
    assert shorten("MILK") == "MLK"

def test_o():
    assert shorten("zoo") == "z"
    assert shorten("ZOO") == "Z"

def test_u():
    assert shorten("bus") == "bs"
    assert shorten("BUS") == "BS"

def test_number():
    assert shorten("2") == "2"

def test_punct():
    assert shorten("!") == "!"
