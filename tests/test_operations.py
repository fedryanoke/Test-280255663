"""Test cases for calculator operations following TDD approach."""

import unittest
from calculator.operations import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):
    """Test suite for calculator operations."""

    # ==================== RED PHASE ====================
    # These tests were written FIRST (before implementation)
    # They initially FAILED, showing the RED phase
    # ====================================================

    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_numbers(self):
        """Test addition with negative result."""
        self.assertEqual(add(-1, 1), 0)

    def test_add_zeros(self):
        """Test addition of zeros."""
        self.assertEqual(add(0, 0), 0)

    def test_add_mixed_signs(self):
        """Test addition with mixed signs."""
        self.assertEqual(add(-5, 3), -2)

    def test_add_large_numbers(self):
        """Test addition of large numbers."""
        self.assertEqual(add(100, 200), 300)

    def test_subtract_positive_result(self):
        """Test subtraction with positive result."""
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_negative_result(self):
        """Test subtraction with negative result."""
        self.assertEqual(subtract(0, 5), -5)

    def test_subtract_negatives(self):
        """Test subtraction of negative numbers."""
        self.assertEqual(subtract(-1, -1), 0)

    def test_subtract_zero_difference(self):
        """Test subtraction resulting in zero."""
        self.assertEqual(subtract(10, 10), 0)

    def test_subtract_mixed(self):
        """Test mixed subtraction."""
        self.assertEqual(subtract(-10, 5), -15)

    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_negative_result(self):
        """Test multiplication resulting in negative."""
        self.assertEqual(multiply(-2, 5), -10)

    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        self.assertEqual(multiply(0, 100), 0)

    def test_multiply_by_one(self):
        """Test multiplication by one (identity)."""
        self.assertEqual(multiply(1, 42), 42)

    def test_multiply_two_negatives(self):
        """Test multiplication of two negative numbers."""
        self.assertEqual(multiply(-3, -4), 12)

    def test_divide_basic(self):
        """Test basic division."""
        self.assertEqual(divide(10, 2), 5)

    def test_divide_float_result(self):
        """Test division resulting in float."""
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_negative(self):
        """Test division with negative numbers."""
        self.assertEqual(divide(-10, 2), -5)

    def test_divide_by_one(self):
        """Test division by one."""
        self.assertEqual(divide(42, 1), 42)

    def test_divide_two_negatives(self):
        """Test division of two negative numbers."""
        self.assertEqual(divide(-10, -2), 5)

    def test_divide_by_zero(self):
        """Test division by zero raises ValueError."""
        with self.assertRaises(ValueError):
            divide(10, 0)

    # ==================== GREEN PHASE ====================
    # Once tests were written, we implemented the functions
    # in calculator/operations.py to make ALL tests PASS
    # This is the GREEN phase
    # =====================================================


if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)
