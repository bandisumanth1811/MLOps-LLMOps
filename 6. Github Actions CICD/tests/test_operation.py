from src.math_operation import add, sub

def test_add():
    assert add(2,3)==5
    assert add(18,23) == 41
    assert add(91,58) == 149

def test_sub():
    assert sub(5,2)==3
    assert sub(6,3)==3
    assert sub(19,22)==-3