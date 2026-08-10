from hello import greet


def test_greet():
    assert greet("Matt") == "Hello, Matt!"


def test_greet_default():
    assert greet() == "Hello, world!"
