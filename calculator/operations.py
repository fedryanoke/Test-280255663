"""Calculator operations module.

This module provides basic arithmetic operations with full type hints and validation.
All operations support both integers and floats.

Operations:
    - add(a, b): Addition
    - subtract(a, b): Subtraction
    - multiply(a, b): Multiplication
    - divide(a, b): Division with zero-check

Example:
    >>> from calculator.operations import add, divide
    >>> add(2, 3)
    5
    >>> divide(10, 2)
    5.0
"""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Add two numbers.
    
    Performs addition of two numeric values (int or float).
    
    Args:
        a: First number (addend)
        b: Second number (addend)
    
    Returns:
        The sum of a and b
        
    Example:
        >>> add(2, 3)
        5
        >>> add(-1, 1)
        0
    """
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Subtract two numbers.
    
    Performs subtraction of two numeric values (int or float).
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
    
    Returns:
        The difference of a and b (a - b)
        
    Example:
        >>> subtract(5, 3)
        2
        >>> subtract(0, 5)
        -5
    """
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Multiply two numbers.
    
    Performs multiplication of two numeric values (int or float).
    
    Args:
        a: First number (multiplicand)
        b: Second number (multiplier)
    
    Returns:
        The product of a and b
        
    Example:
        >>> multiply(3, 4)
        12
        >>> multiply(-2, 5)
        -10
    """
    return a * b


def divide(a: Number, b: Number) -> float:
    """Divide two numbers.
    
    Performs division of two numeric values (int or float).
    Always returns a float result.
    
    Args:
        a: Dividend (numerator)
        b: Divisor (denominator)
    
    Returns:
        The quotient of a divided by b as a float
    
    Raises:
        ValueError: If b (divisor) is zero
        TypeError: If arguments are not numeric types
        
    Example:
        >>> divide(10, 2)
        5.0
        >>> divide(7, 2)
        3.5
        >>> divide(10, 0)
        Traceback (most recent call last):
            ...
        ValueError: Cannot divide by zero
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numeric (int or float)")
    
    if b == 0:
        raise ValueError("Cannot divide by zero")
    
    return float(a) / float(b)
