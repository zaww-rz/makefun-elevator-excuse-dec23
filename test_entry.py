#!/usr/bin/env python3
"""Stdlib tests for the one-line elevator excuse entry."""

import unittest

from main import LINE


class TestEntryLine(unittest.TestCase):
    def test_single_line(self):
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())

    def test_length_limit(self):
        self.assertLessEqual(len(LINE), 160)

    def test_first_person_elevator(self):
        self.assertTrue(LINE.startswith("I "))

    def test_no_surrounding_quotes(self):
        self.assertFalse(LINE.startswith('"') and LINE.endswith('"'))
        self.assertFalse(LINE.startswith("'") and LINE.endswith("'"))


if __name__ == "__main__":
    unittest.main()
