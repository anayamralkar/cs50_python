from hello import hello


def test_hello():
    assert hello() == "hello, world"


def test_argument():
    assert hello("Anay") == "hello, Anay"
    
