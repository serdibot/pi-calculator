"""
Pi Calculator - A console application to calculate the value of Pi.
Uses the Bailey–Borwein–Plouffe formula for efficient computation.
"""

import sys
from decimal import Decimal, getcontext


def calculate_pi_bbp(digits: int) -> Decimal:
    """
    Calculate Pi using the Bailey–Borwein–Plouffe formula.
    
    Args:
        digits: Number of decimal places to calculate
        
    Returns:
        Pi value as a Decimal object
        
    Raises:
        ValueError: If digits is less than 1
    """
    if digits < 1:
        raise ValueError("Number of digits must be at least 1")
    
    # Set precision higher than needed to avoid rounding errors
    getcontext().prec = digits + 10
    
    pi = Decimal(0)
    
    for k in range(digits):
        term = (
            Decimal(1) / (16 ** k) * (
                Decimal(4) / (8 * k + 1) -
                Decimal(2) / (8 * k + 4) -
                Decimal(1) / (8 * k + 5) -
                Decimal(1) / (8 * k + 6)
            )
        )
        pi += term
    
    # Reset precision to requested digits
    getcontext().prec = digits
    return pi


def format_pi(pi_value: Decimal, decimal_places: int) -> str:
    """
    Format Pi value for display.
    
    Args:
        pi_value: The Pi value as Decimal
        decimal_places: Number of decimal places to show
        
    Returns:
        Formatted string representation of Pi
    """
    pi_str = str(pi_value)
    
    if '.' in pi_str:
        integer_part, fractional_part = pi_str.split('.')
        fractional_part = fractional_part[:decimal_places]
    else:
        integer_part = pi_str
        fractional_part = '0' * decimal_places
    
    return f"{integer_part}.{fractional_part}"


def main():
    """Main entry point for the Pi calculator console application."""
    if len(sys.argv) != 2:
        print("Usage: python pi_calculator.py <decimal_places>")
        print("Example: python pi_calculator.py 100")
        sys.exit(1)
    
    try:
        decimal_places = int(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a valid integer")
        sys.exit(1)
    
    if decimal_places < 1:
        print("Error: decimal_places must be at least 1")
        sys.exit(1)
    
    try:
        pi_value = calculate_pi_bbp(decimal_places)
        formatted_pi = format_pi(pi_value, decimal_places)
        print(f"Pi ({decimal_places} decimal places):\n{formatted_pi}")
    except Exception as e:
        print(f"Error calculating Pi: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
