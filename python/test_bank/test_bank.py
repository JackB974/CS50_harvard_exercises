from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0

def test_h():
    assert value("helios") == 20
    assert value("Helios") == 20

def test_hundred():
    assert value("good morning") == 100
    assert value("Good morning") == 100
