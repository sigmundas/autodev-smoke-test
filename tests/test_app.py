import unittest
from contextlib import redirect_stdout
from io import StringIO

from app import greeting, line_count, main, word_count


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


class LineCountTests(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(line_count(""), 0)

    def test_single_line_without_newline(self):
        self.assertEqual(line_count("one"), 1)

    def test_trailing_newline_is_not_a_line(self):
        self.assertEqual(line_count("one\ntwo\n"), 2)

    def test_lone_newline(self):
        self.assertEqual(line_count("\n"), 1)

    def test_blank_lines_count(self):
        self.assertEqual(line_count("one\n\nthree"), 3)

    def test_mixed_line_endings(self):
        self.assertEqual(line_count("a\r\nb\rc\n"), 3)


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
