"""Sum every value reachable on a four-digit fancy microwave."""

from __future__ import annotations

import argparse
from collections import deque

from day1 import read_input
from day5 import Button, parse_buttons, press_button

MAX_DISPLAY_VALUE = 9999


def press_button_with_limit(value: int, button: Button) -> int:
    """Press a button, leaving the display unchanged if the result exceeds 4 digits."""
    result = press_button(value, button)
    return value if result > MAX_DISPLAY_VALUE else result


def reachable_values(buttons: list[Button]) -> set[int]:
    """Return all distinct values reachable after any number of presses."""
    reachable = {0}
    pending = deque([0])

    while pending:
        value = pending.popleft()
        for button in buttons:
            result = press_button_with_limit(value, button)
            if result not in reachable:
                reachable.add(result)
                pending.append(result)

    return reachable


def sum_reachable_values(buttons: list[Button]) -> int:
    """Return the sum of all distinct values reachable from zero."""
    return sum(reachable_values(buttons))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Sum every distinct value reachable on a four-digit microwave."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing bracketed buttons; reads stdin when omitted "
        "or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        buttons = parse_buttons(read_input(args.input))
        total = sum_reachable_values(buttons)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Sum of reachable values: {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
