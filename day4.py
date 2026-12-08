"""Find the minimum printer instruction count for damaged barcodes."""

from __future__ import annotations

import argparse

from day1 import read_input

COLORS = frozenset("roygbv")


def parse_barcodes(text: str) -> list[str]:
    """Parse and validate one damaged barcode per non-empty line."""
    barcodes = [line.strip() for line in text.splitlines() if line.strip()]
    if not barcodes:
        raise ValueError("the input contains no barcodes")

    for line_number, barcode in enumerate(barcodes, start=1):
        invalid = sorted(set(barcode) - COLORS - {"?"})
        if invalid:
            raise ValueError(
                f"invalid character(s) on barcode line {line_number}: "
                f"{', '.join(repr(char) for char in invalid)}"
            )
    return barcodes


def minimum_instruction_count(barcode: str) -> int:
    """Return the shortest repeating instruction sequence matching a barcode."""
    barcode = barcode.strip()
    if not barcode:
        raise ValueError("barcode must not be empty")

    invalid = sorted(set(barcode) - COLORS - {"?"})
    if invalid:
        raise ValueError(f"invalid barcode character(s): {', '.join(repr(c) for c in invalid)}")

    for period in range(1, len(barcode) + 1):
        instructions = [""] * period
        for index, color in enumerate(barcode):
            if color == "?":
                continue
            slot = index % period
            if instructions[slot] and instructions[slot] != color:
                break
            instructions[slot] = color
        else:
            return period

    return len(barcode)


def total_instruction_count(barcodes: list[str]) -> int:
    """Return the total minimum instruction count for all barcodes."""
    return sum(minimum_instruction_count(barcode) for barcode in barcodes)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the minimum printer instruction count for each barcode."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing one barcode per line; reads stdin when omitted "
        "or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        barcodes = parse_barcodes(read_input(args.input))
        total = total_instruction_count(barcodes)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Total instructions: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
