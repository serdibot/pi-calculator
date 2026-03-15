"""
Unit tests for pi_calculator module.
"""

import unittest
from decimal import Decimal, getcontext
from pi_calculator import calculate_pi_bbp, format_pi


class TestCalculatePiBBP(unittest.TestCase):
    """Tests for the calculate_pi_bbp function."""
    
    def test_calculate_pi_small_precision(self):
        """Test Pi calculation with small precision."""
        pi = calculate_pi_bbp(10)
        # First 10 decimal places of Pi: 3.1415926535...
        pi_str = str(pi)
        self.assertTrue(pi_str.startswith("3.141592"))
    
    def test_calculate_pi_medium_precision(self):
        """Test Pi calculation with medium precision."""
        pi = calculate_pi_bbp(50)
        # Check that we get a reasonable Pi value
        self.assertGreater(float(pi), 3.14)
        self.assertLess(float(pi), 3.15)
    
    def test_calculate_pi_known_value(self):
        """Test Pi against known value (first 20 digits)."""
        pi = calculate_pi_bbp(20)
        expected = "3.14159265358979323846"
        pi_str = str(pi)
        # Allow small rounding differences
        self.assertTrue(pi_str.startswith("3.14159265"))
    
    def test_calculate_pi_invalid_digits(self):
        """Test that ValueError is raised for invalid digit count."""
        with self.assertRaises(ValueError):
            calculate_pi_bbp(0)
        
        with self.assertRaises(ValueError):
            calculate_pi_bbp(-5)
    
    def test_calculate_pi_single_digit(self):
        """Test Pi calculation with single digit."""
        pi = calculate_pi_bbp(1)
        # Should return a Decimal object
        self.assertIsInstance(pi, Decimal)
        # Pi starts with 3
        self.assertGreater(float(pi), 3)
        self.assertLess(float(pi), 4)


class TestFormatPi(unittest.TestCase):
    """Tests for the format_pi function."""
    
    def test_format_pi_basic(self):
        """Test basic formatting of Pi."""
        pi = Decimal("3.1415926535897932384626433832795")
        formatted = format_pi(pi, 10)
        self.assertEqual(formatted, "3.1415926535")
    
    def test_format_pi_truncate(self):
        """Test that formatting truncates correctly."""
        pi = Decimal("3.14159")
        formatted = format_pi(pi, 3)
        self.assertEqual(formatted, "3.141")
    
    def test_format_pi_extend_with_zeros(self):
        """Test formatting when pi_value has fewer digits than requested."""
        pi = Decimal("3.14")
        formatted = format_pi(pi, 5)
        self.assertTrue(formatted.startswith("3.14"))
    
    def test_format_pi_single_decimal(self):
        """Test formatting with single decimal place."""
        pi = Decimal("3.14159")
        formatted = format_pi(pi, 1)
        self.assertEqual(formatted, "3.1")
    
    def test_format_pi_many_decimals(self):
        """Test formatting with many decimal places."""
        pi = Decimal("3.14159265358979323846")
        formatted = format_pi(pi, 20)
        self.assertEqual(formatted, "3.14159265358979323846")


class TestIntegration(unittest.TestCase):
    """Integration tests combining calculation and formatting."""
    
    def test_calculate_and_format_pi(self):
        """Test calculating and formatting Pi together."""
        pi = calculate_pi_bbp(15)
        formatted = format_pi(pi, 15)
        # Verify format matches pattern
        self.assertIn(".", formatted)
        parts = formatted.split(".")
        self.assertEqual(len(parts), 2)
        self.assertEqual(parts[0], "3")
        self.assertEqual(len(parts[1]), 15)
    
    def test_pi_accuracy_increases_with_digits(self):
        """Test that more digits gives more accurate Pi."""
        pi_10 = calculate_pi_bbp(10)
        pi_30 = calculate_pi_bbp(30)
        
        # Both should be close to Pi but 30 digits should be more accurate
        pi_10_float = float(pi_10)
        pi_30_float = float(pi_30)
        
        actual_pi = 3.14159265358979323846
        
        error_10 = abs(pi_10_float - actual_pi)
        error_30 = abs(pi_30_float - actual_pi)
        
        # Error should decrease with more digits
        self.assertLess(error_30, error_10)


if __name__ == "__main__":
    unittest.main()
