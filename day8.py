"""Generate the Day 8 pass password from its seed and parameters."""

from __future__ import annotations

import argparse
import re
from math import isqrt

from day1 import read_input

INPUT_PATTERN = re.compile(
    r"Seed:\s*([A-Za-z]+)\s+"
    r"Password start:\s*(\d+)\s+"
    r"Password length:\s*(\d+)",
    re.IGNORECASE,
)


def parse_input(text: str) -> tuple[str, int, int]:
    """Parse the seed, one-based password start, and password length."""
    match = INPUT_PATTERN.fullmatch(text.strip())
    if match is None:
        raise ValueError(
            "expected Seed, Password start, and Password length fields"
        )

    seed, start_text, length_text = match.groups()
    start = int(start_text)
    length = int(length_text)
    if start < 1:
        raise ValueError("password start must be at least 1")
    if length < 1:
        raise ValueError("password length must be at least 1")
    return seed, start, length


def extend_seed(seed: str, required_length: int) -> str:
    """Apply successive reversed-block extension steps until long enough."""
    if not seed:
        raise ValueError("seed must not be empty")
    if required_length < 0:
        raise ValueError("required length must not be negative")

    generated = seed
    step = 1
    while len(generated) < required_length:
        start_index = step - 1
        block = generated[start_index : start_index + step]
        if len(block) != step:
            raise ValueError(
                f"seed is too short to perform extension step {step}"
            )
        generated += block[::-1]
        step += 1
    return generated


def character_at(seed: str, index: int) -> str:
    """Return a zero-based character without materializing earlier extensions."""
    if not seed:
        raise ValueError("seed must not be empty")
    if index < 0:
        raise ValueError("index must not be negative")

    seed_length = len(seed)
    while index >= seed_length:
        distance = index - seed_length
        step = (isqrt(8 * distance + 1) - 1) // 2
        while step * (step + 1) // 2 <= distance:
            step += 1

        previous_length = seed_length + (step - 1) * step // 2
        offset = index - previous_length
        source_index = 2 * step - 2 - offset
        if 2 * step - 2 >= previous_length:
            raise ValueError(
                f"seed is too short to perform extension step {step}"
            )
        index = source_index

    return seed[index]


def generate_password(seed: str, start: int, length: int) -> str:
    """Generate the password at a one-based start position."""
    if start < 1:
        raise ValueError("password start must be at least 1")
    if length < 1:
        raise ValueError("password length must be at least 1")

    return "".join(
        character_at(seed, index)
        for index in range(start - 1, start - 1 + length)
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate the pass password from its seed."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing seed and password parameters; reads stdin "
        "when omitted or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        seed, start, length = parse_input(read_input(args.input))
        password = generate_password(seed, start, length)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Password: {password}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
