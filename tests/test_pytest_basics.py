# Basic test and assertion
def test_first():
    assert 1 == 1

# More assertions
def test_addition():
    assert 2 + 2 == 4
    assert 3 * 3 != 10

# Parameterized testing
import pytest

@pytest.mark.parametrize("num, expected", [
    (2, 4),
    (3, 9),
    (4, 16)
])
def test_square(num, expected):
    assert num * num == expected