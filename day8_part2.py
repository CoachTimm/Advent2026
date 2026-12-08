"""Generate the Day 8 Part 2 pass password."""

from __future__ import annotations

import argparse

from day1 import read_input
from day8 import generate_password, parse_input

PASSWORD_START_OFFSET = 100_000_000_000_000


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate the updated Day 8 pass password."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing seed and password parameters; reads stdin "
        "when omitted or when set to '-'",
    )
    args = parser.parse_args(argv)

    try:
        seed, start, length = parse_input(read_input(args.input))
        password = generate_password(
            seed, start + PASSWORD_START_OFFSET, length
        )
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Password: {password}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
