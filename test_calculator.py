import pytest
from calculator import sum, sub, divide, multy

def test_sum():
    assert sum(2,3) == 5
    assert sum(-2,3) == -1
    assert sum(-2,-3) == -5
    assert sum(-2,0) == -2

def test_sub():
    assert sub(2,3) == -1
    assert sub(-2,3) == -1
    assert sub(-2,-3) == 1
    assert sub(-2,0) == -2
def test_divide():
    assert divide(5,0) == 2.5