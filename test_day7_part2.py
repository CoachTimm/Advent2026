import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day7_part2 import infer_location, main
from day7 import parse_instructions


SAMPLE = """\
A is at 10,20
B is at 5,7
B is +2,+3 from X
"""


class InferLocationTests(unittest.TestCase):
    def test_solves_missing_location_from_reverse_offset(self) -> None:
        rules = parse_instructions(SAMPLE)
        self.assertEqual(infer_location("X", rules), (3, 4))

    def test_solves_missing_midpoint_endpoint(self) -> None:
        rules = parse_instructions(
            "M is at 10,10\n"
            "B is at 4,6\n"
            "M is between X and B"
        )
        self.assertEqual(infer_location("X", rules), (16, 14))

    def test_rejects_conflicting_constraints(self) -> None:
        rules = parse_instructions(
            "A is at 5,7\n"
            "A is +2,+3 from X\n"
            "B is at 9,10\n"
            "B is +1,+1 from X"
        )
        with self.assertRaisesRegex(ValueError, "conflicting constraints"):
            infer_location("X", rules)

    def test_reports_when_location_is_not_referenced(self) -> None:
        rules = parse_instructions("A is at 5,7")
        with self.assertRaisesRegex(ValueError, "no instruction references"):
            infer_location("X", rules)


class CliTests(unittest.TestCase):
    def test_reads_rules_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("X: 3,4", output.getvalue())


if __name__ == "__main__":
    unittest.main()
