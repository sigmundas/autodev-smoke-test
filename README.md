# Autodev Smoke Test

A tiny repository used to test autonomous-development workflows.

## Usage

Run `python3 app.py` to print `Hello, world!`.

Run `python3 app.py count "a b c"` to count whitespace-separated words and print
`3`. Quote the text to pass it as one argument.

In Python, import `char_count` from `app` to count characters. `char_count("a b")`
returns `3`. Pass `spaces=False` to ignore whitespace, including tabs, newlines,
and Unicode whitespace. `char_count("a b", spaces=False)` returns `2`.
