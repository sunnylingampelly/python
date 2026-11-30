"""
Tests for calculator.py using the built-in unittest module.

Run (from this folder):
    python -m unittest                                 # finds test_*.py files
    python -m unittest -v test_calculator_unittest     # verbose, only this file
    python test_calculator_unittest.py                 # also works (see bottom)
"""

import unittest

from calculator import (Calculator, add, average, divide, is_even,
                        multiply, parse_expression, subtract)


class TestBasicOperations(unittest.TestCase):
    """Each method whose name starts with 'test' is one test."""

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_add_floats(self):
        # 0.1 + 0.2 is 0.30000000000000004 -> compare floats with assertAlmostEqual
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(5, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 4), 2.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(7))

    def test_average(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_average_empty_list_raises(self):
        with self.assertRaises(ValueError) as ctx:
            average([])
        self.assertIn("at least one", str(ctx.exception))


class TestParseExpression(unittest.TestCase):
    def test_valid_expressions(self):
        # subTest: one test, many cases; a failure shows which case broke
        cases = [("3 + 4", 7), ("10 - 15", -5), ("2 * 8", 16), ("9 / 3", 3)]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(parse_expression(text), expected)

    def test_invalid_expressions(self):
        for bad in ["3 +", "a + 1", "3 ^ 4", "", "1 + 2 + 3"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_expression(bad)


class TestCalculator(unittest.TestCase):
    def setUp(self):
        """Runs BEFORE every test: each test gets a fresh Calculator."""
        self.calc = Calculator()

    def tearDown(self):
        """Runs AFTER every test (close files, delete temp data, ...)."""
        self.calc.clear()

    def test_starts_empty(self):
        self.assertEqual(self.calc.history, [])
        self.assertIsNone(self.calc.last())

    def test_history_is_recorded(self):
        self.calc.calculate("3 + 4")
        self.calc.calculate("10 / 4")
        self.assertEqual(len(self.calc.history), 2)
        self.assertEqual(self.calc.last(), "10 / 4 = 2.5")

    def test_failed_calculation_not_recorded(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.calculate("1 / 0")
        self.assertEqual(self.calc.history, [])

    @unittest.skip("Example of a skipped test: power operator not built yet")
    def test_power(self):
        self.assertEqual(self.calc.calculate("2 ** 3"), 8)


if __name__ == "__main__":
    unittest.main()
