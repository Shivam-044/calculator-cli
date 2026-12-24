import math
import unittest
from unittest.mock import patch

from main import add, calculate, div, main, mul, read_number, sub


class ArithmeticTests(unittest.TestCase):
    def test_basic_operations(self):
        cases = [
            ("+", add, 5.0, 3.0, 8.0),
            ("-", sub, 10.0, 4.0, 6.0),
            ("*", mul, 6.0, 3.0, 18.0),
            ("/", div, 10.0, 2.0, 5.0),
        ]
        for operator, function, left, right, expected in cases:
            with self.subTest(operator=operator):
                self.assertEqual(function(left, right), expected)
                self.assertEqual(calculate(left, right, operator), expected)

    def test_division_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(10.0, 0.0, "/")

    def test_unknown_operator_raises(self):
        with self.assertRaisesRegex(ValueError, "Unsupported operation"):
            calculate(2.0, 3.0, "%")


class InputTests(unittest.TestCase):
    def test_read_number_parses_float(self):
        with patch("builtins.input", return_value=" 2.75 "):
            self.assertEqual(read_number("Number: "), 2.75)

    def test_read_number_rejects_invalid_text(self):
        with patch("builtins.input", return_value="two"):
            with self.assertRaisesRegex(ValueError, "valid number"):
                read_number("Number: ")

    def test_read_number_rejects_nan_and_infinity(self):
        for value in ("nan", "inf", "-inf"):
            with self.subTest(value=value), patch("builtins.input", return_value=value):
                with self.assertRaisesRegex(ValueError, "finite number"):
                    read_number("Number: ")


class CliTests(unittest.TestCase):
    def test_successful_calculation(self):
        with patch("builtins.input", side_effect=["+", "5", "3"]),                 patch("builtins.print") as output:
            exit_code = main()
        self.assertEqual(exit_code, 0)
        output.assert_any_call("Result: 8.0")

    def test_invalid_operator_stops_before_reading_numbers(self):
        with patch("builtins.input", return_value="%"),                 patch("builtins.print") as output:
            exit_code = main()
        self.assertEqual(exit_code, 1)
        output.assert_any_call("Invalid operation. Choose one of: +, -, *, /.")

    def test_division_by_zero_is_reported(self):
        with patch("builtins.input", side_effect=["/", "4", "0"]),                 patch("builtins.print") as output:
            exit_code = main()
        self.assertEqual(exit_code, 1)
        output.assert_any_call("Error: Division by zero is not allowed.")

    def test_invalid_number_is_reported(self):
        with patch("builtins.input", side_effect=["+", "not-a-number"]),                 patch("builtins.print") as output:
            exit_code = main()
        self.assertEqual(exit_code, 1)
        output.assert_any_call("Error: Please enter a valid number.")


if __name__ == "__main__":
    unittest.main()
