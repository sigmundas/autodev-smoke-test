# Word count

A word is a maximal run of non-whitespace characters. The helper uses
Python's default `str.split()`, which recognizes whitespace including spaces,
tabs, newlines, and Unicode whitespace. Consecutive whitespace acts as one
separator, and leading or trailing whitespace contributes no words. Empty
and whitespace-only strings return zero. Punctuation stays part of its word.
