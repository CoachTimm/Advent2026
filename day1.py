"""Find the most frequent IDs and calculate their sum and product."""

from __future__ import annotations

import argparse
import math
import sys
from collections import Counter
from pathlib import Path
from typing import TextIO


def parse_numbers(text: str) -> list[int]:
    """Parse integers separated by whitespace and/or commas."""
    tokens = text.replace(",", " ").split()
    if not tokens:
        raise ValueError("the input contains no numbers")

    try:
        return [int(token) for token in tokens]
    except ValueError as exc:
        raise ValueError(f"invalid integer in input: {exc}") from exc


def most_common_ids(numbers: list[int], count: int) -> list[tuple[int, int]]:
    """Return up to count (ID, frequency) pairs, most frequent first."""
    if count < 1:
        raise ValueError("count must be at least 1")
    return Counter(numbers).most_common(count)


def sum_and_product(numbers: list[int]) -> tuple[int, int]:
    """Return the sum and product of a list of IDs."""
    return sum(numbers), math.prod(numbers)


def positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return parsed


def read_input(path: str | None, stdin: TextIO | None = None) -> str:
    if path is None or path == "-":
        return (stdin if stdin is not None else sys.stdin).read()
    return Path(path).read_text(encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the most common IDs and calculate their sum and product."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing integers (whitespace or comma separated); "
        "reads stdin when omitted or when set to '-'",
    )
    parser.add_argument(
        "-n",
        "--top",
        type=positive_int,
        default=3,
        help="number of most common IDs to select (default: 3)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        numbers = parse_numbers(read_input(args.input))
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    selected = most_common_ids(numbers, args.top)
    if len(selected) < args.top:
        print(
            f"Requested {args.top} IDs, but found only {len(selected)} unique ID(s)."
        )

    ids = [number for number, _ in selected]
    print("Most common IDs:")
    for number, frequency in selected:
        print(f"  {number}: {frequency}")

    total, product = sum_and_product(ids)
    print(f"Sum: {total}")
    print(f"Product: {product}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
