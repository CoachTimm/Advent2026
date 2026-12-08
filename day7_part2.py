"""Infer the coordinates of X from the Day 7 location instructions."""

from __future__ import annotations

import argparse
from fractions import Fraction

from day1 import read_input
from day7 import LocationRules, parse_instructions


def infer_location(
    name: str,
    rules: LocationRules,
) -> tuple[int, int]:
    """Solve all coordinate constraints and return a uniquely determined location."""
    names = set(rules)
    for location_rules in rules.values():
        for kind, first, second in location_rules:
            if kind == "offset":
                assert isinstance(second, str)
                names.add(second)
            elif kind == "midpoint":
                assert isinstance(first, str)
                assert isinstance(second, str)
                names.update((first, second))

    ordered_names = sorted(names)
    if name not in names:
        raise ValueError(f"no instruction references or defines {name}")
    indexes = {location: index for index, location in enumerate(ordered_names)}
    variable_count = len(ordered_names)
    equations: list[list[Fraction]] = []

    def add_equation(
        coefficients: dict[str, int],
        x_value: int = 0,
        y_value: int = 0,
    ) -> None:
        equation = [Fraction(0) for _ in range(variable_count + 2)]
        for location, coefficient in coefficients.items():
            equation[indexes[location]] += coefficient
        equation[-2] = Fraction(x_value)
        equation[-1] = Fraction(y_value)
        equations.append(equation)

    for location, location_rules in rules.items():
        for kind, first, second in location_rules:
            if kind == "absolute":
                assert isinstance(first, tuple)
                add_equation({location: 1}, first[0], first[1])
            elif kind == "offset":
                assert isinstance(first, tuple)
                assert isinstance(second, str)
                add_equation(
                    {location: 1, second: -1},
                    first[0],
                    first[1],
                )
            else:
                assert isinstance(first, str)
                assert isinstance(second, str)
                add_equation({location: 2, first: -1, second: -1})

    pivot_rows: dict[int, int] = {}
    pivot_row = 0
    for column in range(variable_count):
        selected_row = next(
            (
                row
                for row in range(pivot_row, len(equations))
                if equations[row][column]
            ),
            None,
        )
        if selected_row is None:
            continue

        equations[pivot_row], equations[selected_row] = (
            equations[selected_row],
            equations[pivot_row],
        )
        pivot = equations[pivot_row][column]
        equations[pivot_row] = [value / pivot for value in equations[pivot_row]]
        for row in range(len(equations)):
            if row == pivot_row or not equations[row][column]:
                continue
            factor = equations[row][column]
            equations[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(equations[row], equations[pivot_row])
            ]

        pivot_rows[column] = pivot_row
        pivot_row += 1
        if pivot_row == len(equations):
            break

    for equation in equations:
        if not any(equation[:variable_count]) and any(equation[-2:]):
            raise ValueError("the location instructions contain conflicting constraints")

    target_column = indexes[name]
    if target_column not in pivot_rows:
        raise ValueError(f"the instructions do not uniquely determine {name}")
    target_equation = equations[pivot_rows[target_column]]
    if any(
        target_equation[column]
        for column in range(variable_count)
        if column != target_column
    ):
        raise ValueError(f"the instructions do not uniquely determine {name}")

    x, y = target_equation[-2:]
    if x.denominator != 1 or y.denominator != 1:
        raise ValueError(f"the coordinates for {name} are not integers")
    return int(x), int(y)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Infer the coordinates of X from location instructions."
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
        coordinates = infer_location("X", rules)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"X: {coordinates[0]},{coordinates[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
