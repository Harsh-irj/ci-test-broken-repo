import pytest
from src.calculator import multiply, add

def test_multiply():
    result = multiply(3, 4)
    assert result == 12   

def test_add():
    assert add(5, 2) == 7
