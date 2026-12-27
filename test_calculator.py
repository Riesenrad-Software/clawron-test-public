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
    def test_value_below_minimum_returns_minimum(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_value_above_maximum_returns_maximum(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_value_within_range_is_unchanged(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_value_equal_to_minimum_is_unchanged(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_value_equal_to_maximum_is_unchanged(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_minimum_greater_than_maximum_raises_value_error(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)

    def test_supports_floats(self):
        self.assertEqual(clamp(1.5, 0.0, 1.0), 1.0)


if __name__ == "__main__":
    unittest.main()
