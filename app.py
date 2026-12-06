import argparse
import sys

from greetings import format_greeting


def greeting(name: str) -> str:
    return f"Hello, {name}!"


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="world", help='name to greet (default: "world")')
    parser.add_argument(
        "--style",
        default="plain",
        help="greeting style: plain, formal or shout (default: plain); see docs/greeting-styles.md",
    )
    return parser


def main(argv=None) -> int:
    try:
        args = _build_parser().parse_args(argv)
    except SystemExit as exit_:
        # argparse exits on --help (0) and usage errors (2); return the code instead.
        return exit_.code if isinstance(exit_.code, int) else 2

    try:
        message = format_greeting(args.name, args.style)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
