from calculator import add,subtract

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(-5, -5) == -10

def test_subtract():
    assert add(5, -3) == 2
    assert add(-2, 4) == 2
    assert add(0, -1) == -1
    assert add(-3, -7) == -10