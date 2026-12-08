"""Run an Advent of Code solution for Days 1–8."""

from __future__ import annotations

import argparse
import importlib
from collections.abc import Callable


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run an Advent of Code solution for Days 1–8."
    )
    parser.add_argument(
        "-d",
        "--day",
        type=int,
        required=True,
        choices=range(1, 9),
        help="day number to run (1–8)",
    )
    parser.add_argument(
        "-p",
        "--part",
        type=int,
        choices=(1, 2),
        default=1,
        help="puzzle part to run (default: 1)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args, forwarded_args = parser.parse_known_args(argv)

    module_name = f"day{args.day}"
    if args.part == 2:
        module_name += "_part2"
    module = importlib.import_module(module_name)
    run_solution: Callable[[list[str]], int] = module.main
    return run_solution([f"day{args.day}.txt", *forwarded_args])


if __name__ == "__main__":
    raise SystemExit(main())
