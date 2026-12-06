"""Calculate the distance traveled by the waypoint-following robot."""

from __future__ import annotations

import argparse

from day1 import read_input

WAYPOINTS = "roygbv"


def parse_program(text: str) -> str:
    """Normalize and validate a program containing waypoint color codes."""
    program = "".join(text.split())
    if not program:
        raise ValueError("the program contains no instructions")

    invalid = sorted(set(program) - set(WAYPOINTS))
    if invalid:
        raise ValueError(
            f"invalid waypoint color(s): {', '.join(repr(color) for color in invalid)}"
        )
    return program


def total_distance(program: str) -> int:
    """Return the distance traveled, starting at a red waypoint."""
    position = WAYPOINTS.index("r")
    distance = 0

    for color in parse_program(program):
        destination = WAYPOINTS.index(color)
        step_distance = (destination - position) % len(WAYPOINTS)
        if step_distance == 0:
            step_distance = len(WAYPOINTS)
        distance += step_distance
        position = destination

    return distance


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Calculate the distance traveled by the waypoint robot."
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
        distance = total_distance(program)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Total distance: {distance}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
