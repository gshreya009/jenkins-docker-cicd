from app.main import greet, add


def test_greet():
    assert greet() == "Hello, Developer! Welcome to Jenkins CI/CD."


def test_add():
    assert add(10, 20) == 30


def test_add_zero():
    assert add(5, 0) == 5
