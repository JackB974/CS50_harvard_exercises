from numb3rs import validate

def test_correctnumb():
    assert validate("1.2.3.4") == True
    assert validate("255.255.255.255") == True
    assert validate("25.255.14.0") == True

def test_uncorrectnumb():
    assert validate("256.1.2.3") == False
    assert validate("2001:0db8:85a3:0000:0000:8a2e:0370:7334") == False
    assert validate("8.8.8") == False
    assert validate("12.256.255.1") == False

def test_alpha():
    assert validate("cat") == False
    assert validate("1.cat.2.3") == False
