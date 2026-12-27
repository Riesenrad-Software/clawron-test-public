"""Tests for calculator operations."""

import unittest

from calculator import add, clamp, subtract


class TestAdd(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)


class TestSubtract(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_negative_numbers(self):
        self.assertEqual(subtract(-4, -6), 2)

    def test_zero(self):
        self.assertEqual(subtract(0, 0), 0)


class TestClamp(unittest.TestCase):
    def test_clamps_value_into_inclusive_range(self):
        cases = [
            ("below minimum", -5, 0, 10, 0),
            ("above maximum", 15, 0, 10, 10),
            ("within range", 5, 0, 10, 5),
            ("equal to minimum", 0, 0, 10, 0),
            ("equal to maximum", 10, 0, 10, 10),
            ("identical minimum and maximum", 5, 3, 3, 3),
        ]
        for description, value, minimum, maximum, expected in cases:
            with self.subTest(description=description):
                self.assertEqual(clamp(value, minimum, maximum), expected)

    def test_minimum_greater_than_maximum_raises_value_error(self):
        cases = [
            ("integers", 5, 10, 0),
            ("floats", 0.5, 1.0, 0.0),
        ]
        for description, value, minimum, maximum in cases:
            with self.subTest(description=description):
                with self.assertRaises(ValueError):
                    clamp(value, minimum, maximum)

    def test_supports_floats(self):
        cases = [
            ("above maximum", 1.5, 0.0, 1.0, 1.0),
            ("within range", 0.5, 0.0, 1.0, 0.5),
            ("below minimum", -0.5, 0.0, 1.0, 0.0),
        ]
        for description, value, minimum, maximum, expected in cases:
            with self.subTest(description=description):
                self.assertEqual(clamp(value, minimum, maximum), expected)


if __name__ == "__main__":
    unittest.main()
