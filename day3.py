"""Count grid-aligned squares whose four corners contain trees."""

from __future__ import annotations

import argparse

from day1 import read_input


def parse_map(text: str) -> list[str]:
    """Parse a rectangular map containing only trees and ground."""
    rows = [line.strip() for line in text.splitlines() if line.strip()]
    if not rows:
        raise ValueError("the map contains no rows")

    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("map rows must all have the same width")

    invalid = sorted({cell for row in rows for cell in row} - {".", "#"})
    if invalid:
        raise ValueError(f"invalid map character(s): {', '.join(repr(c) for c in invalid)}")
    return rows


def count_squares(rows: list[str]) -> int:
    """Count all axis-aligned squares with trees at all four corners."""
    if not rows or not rows[0]:
        raise ValueError("the map must contain at least one cell")

    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("map rows must all have the same width")
    if any(cell not in ".#" for row in rows for cell in row):
        raise ValueError("map may contain only '.' and '#'")

    tree_masks = [
        sum(1 << column for column, cell in enumerate(row) if cell == "#")
        for row in rows
    ]

    total = 0
    height = len(rows)
    for top in range(height - 1):
        last_bottom = min(height, top + width)
        for bottom in range(top + 1, last_bottom):
            side = bottom - top
            shared_tree_columns = tree_masks[top] & tree_masks[bottom]
            left_corner_candidates = shared_tree_columns & (
                shared_tree_columns >> side
            )
            total += left_corner_candidates.bit_count()

    return total


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Count grid-aligned squares whose corners are all trees."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing the tree map; reads stdin when omitted or when "
        "set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        rows = parse_map(read_input(args.input))
        total = count_squares(rows)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Squares: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
