import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from task import multiply, is_even, clamp, celsius_to_fahrenheit, is_palindrome, apply_discount


def test_file_imports_without_errors():
    """task.py must import without crashing."""
    try:
        import task
    except Exception as e:
        pytest.fail(
            f"task.py failed to import with error: {e}\n"
            "Fix any syntax errors before running other tests."
        )


def test_multiply_basic():
    """multiply() must return the product of two numbers."""
    assert multiply(3, 4) == 12, "multiply(3, 4) should return 12"
    assert multiply(0, 5) == 0, "multiply(0, 5) should return 0"
    assert multiply(-2, 3) == -6, "multiply(-2, 3) should return -6"
    assert multiply(2, 2) == 4, "multiply(2, 2) should return 4"


def test_is_even_true():
    """is_even() must return True for even numbers."""
    assert is_even(4) is True, "is_even(4) should return True"
    assert is_even(0) is True, "is_even(0) should return True (0 is even)"
    assert is_even(100) is True, "is_even(100) should return True"


def test_is_even_false():
    """is_even() must return False for odd numbers."""
    assert is_even(3) is False, "is_even(3) should return False"
    assert is_even(1) is False, "is_even(1) should return False"
    assert is_even(-3) is False, "is_even(-3) should return False"


def test_is_even_returns_bool():
    """is_even() must return a bool."""
    result = is_even(4)
    assert isinstance(result, bool), (
        f"is_even() should return a bool but got {type(result).__name__}.\n"
        "Return True or False directly, not a string."
    )


def test_clamp_within_range():
    """clamp() must return the value unchanged when within range."""
    assert clamp(5, 1, 10) == 5, "clamp(5, 1, 10) should return 5 (within range)"
    assert clamp(1, 1, 10) == 1, "clamp(1, 1, 10) should return 1 (at minimum boundary)"
    assert clamp(10, 1, 10) == 10, "clamp(10, 1, 10) should return 10 (at maximum boundary)"


def test_clamp_below_minimum():
    """clamp() must return minimum when value is too low."""
    assert clamp(-3, 1, 10) == 1, (
        "clamp(-3, 1, 10) should return 1 (below minimum)."
    )
    assert clamp(0, 1, 10) == 1, (
        "clamp(0, 1, 10) should return 1 (below minimum)."
    )


def test_clamp_above_maximum():
    """clamp() must return maximum when value is too high."""
    assert clamp(15, 1, 10) == 10, (
        "clamp(15, 1, 10) should return 10 (above maximum)."
    )
    assert clamp(100, 1, 10) == 10, (
        "clamp(100, 1, 10) should return 10 (above maximum)."
    )


def test_celsius_to_fahrenheit_basic():
    """celsius_to_fahrenheit() must use the correct formula."""
    assert celsius_to_fahrenheit(100) == 212.0, (
        "celsius_to_fahrenheit(100) should return 212.0.\n"
        "Formula: (celsius * 9/5) + 32"
    )
    assert celsius_to_fahrenheit(0) == 32.0, (
        "celsius_to_fahrenheit(0) should return 32.0."
    )


def test_celsius_to_fahrenheit_decimal():
    """celsius_to_fahrenheit() must round to 2 decimal places."""
    result = celsius_to_fahrenheit(37)
    assert result == pytest.approx(98.6, abs=0.01), (
        f"celsius_to_fahrenheit(37) should return 98.6 but got {result}."
    )


def test_is_palindrome_true():
    """is_palindrome() must return True for palindromes."""
    assert is_palindrome("racecar") is True, (
        "is_palindrome('racecar') should return True."
    )
    assert is_palindrome("Racecar") is True, (
        "is_palindrome('Racecar') should return True (ignore case).\n"
        "Use .lower() before comparing."
    )
    assert is_palindrome("madam") is True, (
        "is_palindrome('madam') should return True."
    )


def test_is_palindrome_false():
    """is_palindrome() must return False for non-palindromes."""
    assert is_palindrome("hello") is False, (
        "is_palindrome('hello') should return False."
    )
    assert is_palindrome("python") is False, (
        "is_palindrome('python') should return False."
    )


def test_apply_discount_basic():
    """apply_discount() must return the correct discounted price."""
    assert apply_discount(100, 20) == 80.0, (
        "apply_discount(100, 20) should return 80.0 (20% off 100)."
    )
    assert apply_discount(50, 10) == 45.0, (
        "apply_discount(50, 10) should return 45.0 (10% off 50)."
    )


def test_apply_discount_zero():
    """apply_discount() with 0% should return the original price."""
    assert apply_discount(100, 0) == 100.0, (
        "apply_discount(100, 0) should return 100.0 (no discount)."
    )


def test_apply_discount_full():
    """apply_discount() with 100% should return 0."""
    assert apply_discount(100, 100) == 0.0, (
        "apply_discount(100, 100) should return 0.0 (full discount)."
    )
