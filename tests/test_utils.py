"""Tests for utils module."""

import pytest
from src.utils import double, greet, is_even, factorial


class TestDouble:
    """Tests for double function."""

    def test_double_positive(self):
        assert double(2) == 4
        assert double(5) == 10

    def test_double_zero(self):
        assert double(0) == 0

    def test_double_negative(self):
        assert double(-3) == -6


class TestGreet:
    """Tests for greet function."""

    def test_greet_normal(self):
        assert greet("Alice") == "Hello, Alice!"

    def test_greet_empty(self):
        assert greet("") == "Hello, !"

    def test_greet_special_chars(self):
        assert greet("Bob@123") == "Hello, Bob@123!"


class TestIsEven:
    """Tests for is_even function."""

    @pytest.mark.parametrize("number,expected", [
        (0, True),
        (1, False),
        (2, True),
        (3, False),
        (10, True),
        (11, False),
        (-2, True),
        (-3, False),
    ])
    def test_is_even(self, number, expected):
        assert is_even(number) == expected


class TestFactorial:
    """Tests for factorial function."""

    @pytest.mark.parametrize("n,expected", [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 6),
        (4, 24),
        (5, 120),
        (10, 3628800),
    ])
    def test_factorial(self, n, expected):
        assert factorial(n) == expected

    def test_factorial_negative_raises(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)

    def test_factorial_negative_raises_5(self):
        with pytest.raises(ValueError):
            factorial(-5)