"""Sum the values reachable on a fancy microwave in up to three presses."""

from __future__ import annotations

import argparse
import re

from day1 import read_input

Button = tuple[str, int, int]
BUTTON_PATTERN = re.compile(r"\[([^\[\]]+)\]")


def parse_buttons(text: str) -> list[Button]:
    """Parse bracketed microwave buttons from the input."""
    buttons: list[Button] = []
    position = 0

    for match in BUTTON_PATTERN.finditer(text):
        if text[position : match.start()].strip():
            raise ValueError("unexpected text between microwave buttons")

        label = match.group(1)
        if label == "oct":
            button = ("oct", 0, 0)
        elif label == "bksp":
            button = ("bksp", 0, 0)
        elif append_match := re.fullmatch(r"(\d+)", label):
            button = ("append", int(append_match.group(1)), 0)
        elif multiply_match := re.fullmatch(r"\*(\d+)", label):
            button = ("multiply", int(multiply_match.group(1)), 0)
        elif divide_match := re.fullmatch(r"/(\d+)", label):
            divisor = int(divide_match.group(1))
            if divisor == 0:
                raise ValueError("division button must not divide by zero")
            button = ("divide", divisor, 0)
        elif replace_match := re.fullmatch(r"(\d)->(\d)", label):
            button = (
                "replace",
                int(replace_match.group(1)),
                int(replace_match.group(2)),
            )
        else:
            raise ValueError(f"invalid microwave button: [{label}]")

        buttons.append(button)
        position = match.end()

    if text[position:].strip():
        raise ValueError("unexpected text after microwave buttons")
    if not buttons:
        raise ValueError("no microwave buttons found")
    return buttons


def press_button(value: int, button: Button) -> int:
    """Apply one parsed button to the displayed value."""
    operation, first, second = button
    if operation == "append":
        if value == 0:
            return first
        return value * (10 ** len(str(first))) + first
    if operation == "multiply":
        return value * first
    if operation == "divide":
        return value // first
    if operation == "replace":
        return int(str(value).replace(str(first), str(second)))
    if operation == "oct":
        return int(oct(value)[2:])
    if operation == "bksp":
        return value // 10
    raise ValueError(f"unknown microwave operation: {operation}")


def reachable_values(buttons: list[Button], presses: int = 3) -> set[int]:
    """Return all distinct values reachable in at most presses button pushes."""
    if presses < 0:
        raise ValueError("presses must not be negative")

    reachable = {0}
    frontier = {0}
    for _ in range(presses):
        next_frontier = {
            press_button(value, button)
            for value in frontier
            for button in buttons
        } - reachable
        reachable.update(next_frontier)
        frontier = next_frontier
    return reachable


def sum_reachable_values(buttons: list[Button], presses: int = 3) -> int:
    """Return the sum of distinct values reachable in at most presses pushes."""
    return sum(reachable_values(buttons, presses))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Sum all distinct values reachable on a fancy microwave."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing bracketed buttons; reads stdin when omitted "
        "or when set to '-'",
    )
    parser.add_argument(
        "-n",
        "--presses",
        type=int,
        default=3,
        help="maximum number of button presses (default: 3)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.presses < 0:
        parser.error("--presses must not be negative")

    try:
        buttons = parse_buttons(read_input(args.input))
        total = sum_reachable_values(buttons, args.presses)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Sum of reachable values: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
