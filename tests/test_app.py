import unittest

from app import greeting, word_count


class GreetingTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting("world"), "Hello, world!")


class WordCountTests(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(word_count(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(word_count(" \t\n "), 0)

    def test_multiple_spaces(self):
        self.assertEqual(word_count("  one   two  "), 2)

    def test_tabs_and_newlines(self):
        self.assertEqual(word_count("one\ttwo\nthree"), 3)

    def test_unicode_whitespace(self):
        self.assertEqual(word_count("one\u00a0two"), 2)


if __name__ == "__main__":
    unittest.main()
