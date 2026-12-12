import unittest
from contextlib import redirect_stdout
from io import StringIO

from app import char_count, greeting, main, word_count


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


class CharCountTests(unittest.TestCase):
    def test_includes_whitespace_by_default(self):
        self.assertEqual(char_count("a b\t\né\u00a0"), 7)

    def test_ignores_whitespace_when_requested(self):
        self.assertEqual(char_count("a b\t\né\u00a0", spaces=False), 3)

    def test_empty_string(self):
        self.assertEqual(char_count(""), 0)
        self.assertEqual(char_count("", spaces=False), 0)


class CommandLineTests(unittest.TestCase):
    def test_no_arguments_prints_greeting(self):
        with redirect_stdout(StringIO()) as output:
            main([])
        self.assertEqual(output.getvalue(), "Hello, world!\n")

    def test_count_prints_word_count(self):
        with redirect_stdout(StringIO()) as output:
            main(["count", "a b c"])
        self.assertEqual(output.getvalue(), "3\n")


if __name__ == "__main__":
    unittest.main()
