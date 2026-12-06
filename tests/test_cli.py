import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path

from app import main

VALID_STYLES = "Valid styles are plain, formal, and shout."


def run_main(argv):
    stdout, stderr = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        status = main(argv)
    return status, stdout.getvalue(), stderr.getvalue()


class CliTests(unittest.TestCase):
    def test_no_arguments_prints_hello_world(self):
        self.assertEqual(run_main([]), (0, "Hello, world!\n", ""))

    def test_name_argument(self):
        self.assertEqual(run_main(["Ada"]), (0, "Hello, Ada!\n", ""))

    def test_documented_styles(self):
        cases = {
            "plain": "Hello, Ada!\n",
            "formal": "Good day, Ada.\n",
            "shout": "HELLO, ADA!\n",
        }
        for style, expected in cases.items():
            with self.subTest(style=style):
                self.assertEqual(run_main(["Ada", "--style", style]), (0, expected, ""))

    def test_style_without_name_uses_world(self):
        self.assertEqual(run_main(["--style", "shout"]), (0, "HELLO, WORLD!\n", ""))
        self.assertEqual(run_main(["--style=formal"]), (0, "Good day, world.\n", ""))

    def test_name_is_stripped(self):
        self.assertEqual(run_main(["  Ada  "]), (0, "Hello, Ada!\n", ""))

    def test_unknown_style_exits_2_with_library_message(self):
        for style in ("unknown", "Plain"):
            with self.subTest(style=style):
                status, out, err = run_main(["Ada", "--style", style])
                self.assertEqual(status, 2)
                self.assertEqual(out, "")
                self.assertEqual(err, f"Unknown style {style!r}. {VALID_STYLES}\n")

    def test_empty_name_exits_2_with_library_message(self):
        status, out, err = run_main(["   "])
        self.assertEqual((status, out), (2, ""))
        self.assertEqual(err, f"Name must not be empty. {VALID_STYLES}\n")

    def test_usage_error_exits_2(self):
        status, out, err = run_main(["Ada", "--bogus"])
        self.assertEqual((status, out), (2, ""))
        self.assertIn("unrecognized arguments", err)


class ScriptTests(unittest.TestCase):
    """Run app.py as a real process to check the exit status reaches the shell."""

    APP = Path(__file__).resolve().parent.parent / "app.py"

    def run_script(self, *args):
        return subprocess.run(
            [sys.executable, str(self.APP), *args], capture_output=True, text=True
        )

    def test_script_no_arguments(self):
        result = self.run_script()
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "Hello, world!\n", ""))

    def test_script_unknown_style(self):
        result = self.run_script("--style", "loud")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, f"Unknown style 'loud'. {VALID_STYLES}\n")


if __name__ == "__main__":
    unittest.main()
