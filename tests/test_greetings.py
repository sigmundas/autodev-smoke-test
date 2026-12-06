import unittest

from greetings import format_greeting


class FormatGreetingTests(unittest.TestCase):
    def test_default_style_is_plain(self):
        self.assertEqual(format_greeting("Ada"), "Hello, Ada!")

    def test_plain_style(self):
        self.assertEqual(format_greeting("Ada", "plain"), "Hello, Ada!")

    def test_formal_style(self):
        self.assertEqual(format_greeting("Ada", "formal"), "Good day, Ada.")

    def test_shout_style(self):
        self.assertEqual(format_greeting("Ada", "shout"), "HELLO, ADA!")

    def test_strips_only_surrounding_name_whitespace(self):
        self.assertEqual(format_greeting("\t Ada  Lovelace \n"), "Hello, Ada  Lovelace!")

    def test_empty_name_raises_value_error(self):
        expected = "Name must not be empty. Valid styles are plain, formal, and shout."
        for name, style in (("", "plain"), (" \t\n", "plain"), ("", "unknown")):
            with self.subTest(name=name, style=style):
                with self.assertRaises(ValueError) as error:
                    format_greeting(name, style)
                self.assertEqual(str(error.exception), expected)

    def test_unknown_style_raises_value_error(self):
        for style in ("unknown", "Plain", " plain "):
            with self.subTest(style=style):
                with self.assertRaises(ValueError) as error:
                    format_greeting("Ada", style)
                self.assertEqual(
                    str(error.exception),
                    f"Unknown style {style!r}. Valid styles are plain, formal, and shout.",
                )
