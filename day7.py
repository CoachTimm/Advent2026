"""Resolve the SHOVEL location from a set of coordinate instructions."""

from __future__ import annotations

import argparse
import re

from day1 import read_input

LocationRule = tuple[str, tuple[int, int] | str, str | None]
LocationRules = dict[str, list[LocationRule]]
NAME = r"[A-Z]+"
ABSOLUTE_PATTERN = re.compile(
    rf"({NAME})\s+is\s+at\s+([+-]?\d+)\s*,\s*([+-]?\d+)"
)
OFFSET_PATTERN = re.compile(
    rf"({NAME})\s+is\s+([+-]\d+)\s*,\s*([+-]\d+)\s+from\s+({NAME})"
)
MIDPOINT_PATTERN = re.compile(rf"({NAME})\s+is\s+between\s+({NAME})\s+and\s+({NAME})")


def parse_instructions(text: str) -> LocationRules:
    """Parse absolute, relative, and midpoint location instructions."""
    rules: LocationRules = {}

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        if match := ABSOLUTE_PATTERN.fullmatch(line):
            name, x, y = match.groups()
            rule: LocationRule = ("absolute", (int(x), int(y)), None)
        elif match := OFFSET_PATTERN.fullmatch(line):
            name, dx, dy, reference = match.groups()
            rule = ("offset", (int(dx), int(dy)), reference)
        elif match := MIDPOINT_PATTERN.fullmatch(line):
            name, first, second = match.groups()
            rule = ("midpoint", first, second)
        else:
            raise ValueError(f"invalid instruction on line {line_number}: {line!r}")

        rules.setdefault(name, []).append(rule)

    if not rules:
        raise ValueError("the instruction list is empty")
    return rules


def resolve_location(
    name: str,
    rules: LocationRules,
) -> tuple[int, int]:
    """Resolve one named location, following only its required dependencies."""
    resolved: dict[str, tuple[int, int]] = {}
    resolving: set[str] = set()

    def resolve(current: str) -> tuple[int, int]:
        if current in resolved:
            return resolved[current]
        if current in resolving:
            raise ValueError(f"cyclic location instructions involve {current}")
        if current not in rules:
            raise ValueError(f"location {current} has no instruction")

        resolving.add(current)
        try:
            coordinates = []
            for kind, first, second in rules[current]:
                if kind == "absolute":
                    assert isinstance(first, tuple)
                    coordinate = first
                elif kind == "offset":
                    assert isinstance(first, tuple)
                    assert second is not None
                    base_x, base_y = resolve(second)
                    coordinate = (base_x + first[0], base_y + first[1])
                else:
                    assert isinstance(first, str)
                    assert second is not None
                    first_x, first_y = resolve(first)
                    second_x, second_y = resolve(second)
                    x_sum = first_x + second_x
                    y_sum = first_y + second_y
                    if x_sum % 2 or y_sum % 2:
                        raise ValueError(
                            f"midpoint for {current} is not at integer coordinates"
                        )
                    coordinate = (x_sum // 2, y_sum // 2)
                coordinates.append(coordinate)

            if any(coordinate != coordinates[0] for coordinate in coordinates[1:]):
                raise ValueError(f"instructions for {current} resolve to different locations")
            resolved[current] = coordinates[0]
            return coordinates[0]
        finally:
            resolving.remove(current)

    return resolve(name)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Resolve the SHOVEL coordinates from location instructions."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing location instructions; reads stdin when omitted "
        "or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        rules = parse_instructions(read_input(args.input))
        x, y = resolve_location("SHOVEL", rules)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"SHOVEL: {x},{y}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
