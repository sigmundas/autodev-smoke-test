# Autodev Smoke Test

A tiny repository used to test autonomous-development workflows.

## Usage

Run `python3 app.py` to print `Hello, world!`.

Run `python3 app.py count "a b c"` to count whitespace-separated words and print
`3`. Quote the text to pass it as one argument.

The `line_count(text)` helper in `app.py` counts lines the way `str.splitlines`
does: an empty string has 0 lines, and a trailing newline does not start an
extra line.
