"""Utility functions for the project."""


def double(value: int) -> int:
    """Double the input value.

    Args:
        value: The integer to double.

    Returns:
        The doubled value.
    """
    return value * 2


def greet(name: str) -> str:
    """Generate a greeting message.

    Args:
        name: The name to greet.

    Returns:
        A greeting string.
    """
    return f"Hello, {name}!"


def is_even(number: int) -> bool:
    """Check if a number is even.

    Args:
        number: The number to check.

    Returns:
        True if even, False otherwise.
    """
    return number % 2 == 0


def factorial(n: int) -> int:
    """Calculate factorial of a number.

    Args:
        n: Non-negative integer.

    Returns:
        Factorial of n.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result