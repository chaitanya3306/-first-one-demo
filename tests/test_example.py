"""Example tests for the project."""

import pytest


def test_example():
    """Simple example test."""
    assert True


def test_math():
    """Test basic math operations."""
    assert 1 + 1 == 2
    assert 2 * 3 == 6
    assert 10 / 2 == 5


@pytest.mark.parametrize("input_val,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
    (10, 20),
])
def test_double(input_val, expected):
    """Test doubling function."""
    assert input_val * 2 == expected


class TestStringOperations:
    """Test string operations."""

    def test_upper(self):
        assert "hello".upper() == "HELLO"

    def test_lower(self):
        assert "WORLD".lower() == "world"

    def test_strip(self):
        assert "  hello  ".strip() == "hello"

    def test_split(self):
        assert "a,b,c".split(",") == ["a", "b", "c"]


@pytest.fixture
def sample_data():
    """Sample data fixture."""
    return {"key": "value", "number": 42}


def test_fixture(sample_data):
    """Test using fixture."""
    assert sample_data["key"] == "value"
    assert sample_data["number"] == 42