# Pi Calculator

A Python console application to calculate the value of Pi using the Bailey–Borwein–Plouffe (BBP) formula.

## Features

- Calculates Pi to arbitrary precision using the BBP formula
- Efficient digit-by-digit computation
- Clean command-line interface
- Comprehensive unit tests
- Supports calculating hundreds of digits

## Installation

```bash
git clone https://github.com/kserditov/pi-calculator.git
cd pi-calculator
```

No external dependencies required (uses only Python standard library).

## Usage

```bash
python3 pi_calculator.py <decimal_places>
```

### Examples

Calculate Pi to 10 decimal places:
```bash
python3 pi_calculator.py 10
```

Output:
```
Pi (10 decimal places):
3.1415926535
```

Calculate Pi to 100 decimal places:
```bash
python3 pi_calculator.py 100
```

## Running Tests

```bash
python3 -m unittest test_pi_calculator -v
```

All 12 tests verify:
- Correct Pi calculation at various precision levels
- Known Pi values
- Error handling for invalid inputs
- Output formatting
- Integration between calculation and formatting

## Algorithm

The BBP formula allows computing individual hexadecimal digits of Pi without calculating all preceding digits. The implementation uses Python's `Decimal` module for arbitrary precision arithmetic.

Formula:
```
π = Σ(k=0 to ∞) [1/16^k * (4/(8k+1) - 2/(8k+4) - 1/(8k+5) - 1/(8k+6))]
```

## Performance

- 10 digits: ~1ms
- 100 digits: ~10ms
- 1000 digits: ~1s

Performance depends on system hardware and background processes.

## License

MIT

## Author

Konstantin Serditov
