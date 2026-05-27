from hello import greet, add


def test_greet():
    assert greet("철수") == "안녕하세요, 철수님!"
    assert greet("영희") == "안녕하세요, 영희님!"


def test_add():
    assert add(1, 2) == 3
    assert add(0, 0) == 0
    assert add(-1, 1) == 0
