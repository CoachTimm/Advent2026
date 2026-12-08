"""Count squares with tree corners, including rotated squares."""

from __future__ import annotations

import argparse
from itertools import combinations

from day1 import read_input
from day3 import parse_map

Point = tuple[int, int]
Square = tuple[Point, Point, Point, Point]


def count_rotated_squares(rows: list[str]) -> int:
    """Count all squares whose four integer-grid corners contain trees."""
    if not rows or not rows[0]:
        raise ValueError("the map must contain at least one cell")

    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("map rows must all have the same width")
    if any(cell not in ".#" for row in rows for cell in row):
        raise ValueError("map may contain only '.' and '#'")

    trees = [
        (column, row_index)
        for row_index, row in enumerate(rows)
        for column, cell in enumerate(row)
        if cell == "#"
    ]
    tree_set = set(trees)
    squares: set[Square] = set()

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1
        for perpendicular_x, perpendicular_y in ((-dy, dx), (dy, -dx)):
            third = (x1 + perpendicular_x, y1 + perpendicular_y)
            fourth = (x2 + perpendicular_x, y2 + perpendicular_y)
            if third in tree_set and fourth in tree_set:
                squares.add(tuple(sorted(((x1, y1), (x2, y2), third, fourth))))

    return len(squares)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Count squares with tree corners, including rotated squares."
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
        total = count_rotated_squares(rows)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Squares: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
