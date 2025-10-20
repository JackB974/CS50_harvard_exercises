from plates import is_valid

def test_lenght():
    assert is_valid("CSCSCS50") == False

def test_punct():
    assert is_valid("CS??") == False

def test_firstalpha():
    assert is_valid("12") == False

def test_numberpos():
    assert is_valid("CS50CS") == False

def test_zerofirst():
    assert is_valid("CS05") == False
