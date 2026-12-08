"""Rearrange a waypoint program to maximize each next move."""

from __future__ import annotations

import argparse
from collections import Counter

from day1 import read_input
from day2 import WAYPOINTS, parse_program


def rearrange_for_distance(program: str) -> tuple[str, int]:
    """Return the greedy rearrangement and the distance it travels."""
    remaining = Counter(parse_program(program))
    position = WAYPOINTS.index("r")
    rearranged: list[str] = []
    distance = 0

    while remaining:
        best_color = ""
        best_distance = 0
        for color in WAYPOINTS:
            if remaining[color] == 0:
                continue
            destination = WAYPOINTS.index(color)
            step_distance = (destination - position) % len(WAYPOINTS)
            if step_distance == 0:
                step_distance = len(WAYPOINTS)
            if step_distance > best_distance:
                best_color = color
                best_distance = step_distance

        rearranged.append(best_color)
        remaining[best_color] -= 1
        if remaining[best_color] == 0:
            del remaining[best_color]
        position = WAYPOINTS.index(best_color)
        distance += best_distance

    return "".join(rearranged), distance


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Rearrange a waypoint program to maximize each next move."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing the waypoint program; reads stdin when omitted "
        "or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        program = read_input(args.input)
        rearranged, distance = rearrange_for_distance(program)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Rearranged program: {rearranged}")
    print(f"Total distance: {distance}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
