import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day2 import main, parse_program, total_distance


class ParseProgramTests(unittest.TestCase):
    def test_strips_whitespace_between_instructions(self) -> None:
        self.assertEqual(parse_program("r o\nygbv\n"), "roygbv")

    def test_rejects_empty_program(self) -> None:
        with self.assertRaisesRegex(ValueError, "no instructions"):
            parse_program(" \n ")

    def test_rejects_unknown_colors(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid waypoint"):
            parse_program("rox")


class TotalDistanceTests(unittest.TestCase):
    def test_example_programs(self) -> None:
        examples = {
            "obbvb": 16,
            "roygbv": 11,
            "vbgyor": 30,
            "vvvvvv": 35,
        }
        for program, expected_distance in examples.items():
            with self.subTest(program=program):
                self.assertEqual(total_distance(program), expected_distance)

    def test_repeating_current_color_requires_a_full_cycle(self) -> None:
        self.assertEqual(total_distance("rr"), 12)


class CliTests(unittest.TestCase):
    def test_reads_program_from_stdin_and_prints_distance(self) -> None:
        output = StringIO()
        with (
            patch("day1.sys.stdin", StringIO("obbvb")),
            redirect_stdout(output),
        ):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Total distance: 16", output.getvalue())


if __name__ == "__main__":
    unittest.main()
