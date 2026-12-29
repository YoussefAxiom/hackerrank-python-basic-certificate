"""Tests for solutions.py. Run with: python -m unittest -v"""
import unittest

from solutions import (
    fizz_buzz,
    is_palindrome,
    merge_intervals,
    running_total,
    second_largest,
    word_frequencies,
)


class TestBasics(unittest.TestCase):
    def test_fizz_buzz(self):
        self.assertEqual(fizz_buzz(5), ["1", "2", "Fizz", "4", "Buzz"])
        self.assertEqual(fizz_buzz(15)[-1], "FizzBuzz")

    def test_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("Youssef"))

    def test_second_largest(self):
        self.assertEqual(second_largest([4, 9, 9, 2]), 4)
        self.assertIsNone(second_largest([7]))

    def test_word_frequencies(self):
        counts = word_frequencies("The cat and the hat. The end!")
        self.assertEqual(counts["the"], 3)
        self.assertEqual(counts["hat"], 1)

    def test_merge_intervals(self):
        self.assertEqual(
            merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]),
            [(1, 6), (8, 10), (15, 18)],
        )
        self.assertEqual(merge_intervals([]), [])

    def test_running_total(self):
        self.assertEqual(running_total([1, 2, 3.5]), [1.0, 3.0, 6.5])


if __name__ == "__main__":
    unittest.main()
