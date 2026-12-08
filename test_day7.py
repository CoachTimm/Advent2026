import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day7 import main, parse_instructions, resolve_location


SAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


class ParseInstructionsTests(unittest.TestCase):
    def test_parses_all_instruction_types(self) -> None:
        rules = parse_instructions(
            "A is at 1,2\n"
            "B is +3,-4 from A\n"
            "C is between A and B\n"
        )
        self.assertEqual(rules["A"], [("absolute", (1, 2), None)])
        self.assertEqual(rules["B"], [("offset", (3, -4), "A")])
        self.assertEqual(rules["C"], [("midpoint", "A", "B")])

    def test_rejects_malformed_instruction(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid instruction"):
            parse_instructions("A is somewhere")

    def test_keeps_multiple_definitions_for_a_location(self) -> None:
        rules = parse_instructions("A is at 1,2\nA is at 1,2")
        self.assertEqual(len(rules["A"]), 2)

    def test_rejects_conflicting_definitions_when_resolved(self) -> None:
        rules = parse_instructions(
            "SHOVEL is +0,+0 from A\n"
            "A is at 1,2\n"
            "A is at 3,4"
        )
        with self.assertRaisesRegex(ValueError, "different locations"):
            resolve_location("SHOVEL", rules)

    def test_rejects_empty_instruction_list(self) -> None:
        with self.assertRaisesRegex(ValueError, "empty"):
            parse_instructions("\n ")


class ResolveLocationTests(unittest.TestCase):
    def test_resolves_prompt_example_with_forward_references(self) -> None:
        rules = parse_instructions(SAMPLE)
        self.assertEqual(resolve_location("SHOVEL", rules), (10185, 13797))

    def test_ignores_unrelated_unresolvable_instruction(self) -> None:
        rules = parse_instructions(SAMPLE)
        self.assertEqual(resolve_location("SHOVEL", rules), (10185, 13797))

    def test_reports_missing_dependency(self) -> None:
        rules = parse_instructions("SHOVEL is +1,+2 from MISSING")
        with self.assertRaisesRegex(ValueError, "has no instruction"):
            resolve_location("SHOVEL", rules)

    def test_reports_dependency_cycle(self) -> None:
        rules = parse_instructions(
            "SHOVEL is +1,+2 from A\n"
            "A is +1,+2 from SHOVEL"
        )
        with self.assertRaisesRegex(ValueError, "cyclic"):
            resolve_location("SHOVEL", rules)

    def test_requires_integer_midpoint(self) -> None:
        rules = parse_instructions(
            "A is at 0,0\n"
            "B is at 1,1\n"
            "SHOVEL is between A and B"
        )
        with self.assertRaisesRegex(ValueError, "not at integer coordinates"):
            resolve_location("SHOVEL", rules)


class CliTests(unittest.TestCase):
    def test_reads_instructions_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("SHOVEL: 10185,13797", output.getvalue())


if __name__ == "__main__":
    unittest.main()
