"""Find the least frequent IDs and calculate their product."""

from __future__ import annotations

import argparse
import math

from day1 import parse_numbers, positive_int, read_input


def least_common_ids(numbers: list[int], count: int) -> list[tuple[int, int]]:
    """Return up to count (ID, frequency) pairs, least frequent first."""
    if count < 1:
        raise ValueError("count must be at least 1")
    frequencies = {}
    for number in numbers:
        frequencies[number] = frequencies.get(number, 0) + 1
    return sorted(frequencies.items(), key=lambda item: item[1])[:count]


def product(numbers: list[int]) -> int:
    """Return the product of a list of IDs."""
    return math.prod(numbers)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the least common IDs and calculate their product."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing integers (whitespace or comma separated); "
        "reads stdin when omitted or when set to '-'",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=positive_int,
        default=3,
        help="number of least common IDs to select (default: 3)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        numbers = parse_numbers(read_input(args.input))
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    selected = least_common_ids(numbers, args.count)
    if len(selected) < args.count:
        print(
            f"Requested {args.count} IDs, but found only "
            f"{len(selected)} unique ID(s)."
        )

    ids = [number for number, _ in selected]
    print("Least common IDs:")
    for number, frequency in selected:
        print(f"  {number}: {frequency}")
    print(f"Product: {product(ids)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
