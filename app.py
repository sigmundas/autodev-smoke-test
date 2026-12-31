import argparse
from typing import Optional


def greeting(name: str) -> str:
    return f"Hello, {name}!"


def word_count(text: str) -> int:
    return len(text.split())


def line_count(text: str) -> int:
    return len(text.splitlines())


def main(argv: Optional[list[str]] = None) -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command")
    count = commands.add_parser("count", help="Count whitespace-separated words")
    count.add_argument("text")
    args = parser.parse_args(argv)

    if args.command == "count":
        print(word_count(args.text))
    else:
        print(greeting("world"))


if __name__ == "__main__":
    main()
