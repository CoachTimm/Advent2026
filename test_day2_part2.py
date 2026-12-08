import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day2_part2 import main, rearrange_for_distance


class RearrangeForDistanceTests(unittest.TestCase):
    def test_examples(self) -> None:
        examples = {
            "rybryb": ("rrbbyy", 32),
            "vrvbvg": ("rvvvbg", 33),
            "groovyyoyo": (None, 55),
            "roygbvroygbvroygbv": (None, 103),
        }
        for program, (expected_program, expected_distance) in examples.items():
            with self.subTest(program=program):
                rearranged, distance = rearrange_for_distance(program)
                self.assertEqual(distance, expected_distance)
                if expected_program is not None:
                    self.assertEqual(rearranged, expected_program)

    def test_rearrangement_preserves_instruction_counts(self) -> None:
        program = "rybryb"
        rearranged, _ = rearrange_for_distance(program)
        self.assertCountEqual(rearranged, program)

    def test_rejects_empty_program(self) -> None:
        with self.assertRaisesRegex(ValueError, "no instructions"):
            rearrange_for_distance(" \n ")

    def test_rejects_unknown_colors(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid waypoint"):
            rearrange_for_distance("rox")


class CliTests(unittest.TestCase):
    def test_reads_program_from_stdin_and_prints_rearrangement_and_distance(
        self,
    ) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO("rybryb")), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Rearranged program: rrbbyy", output.getvalue())
        self.assertIn("Total distance: 32", output.getvalue())


if __name__ == "__main__":
    unittest.main()
