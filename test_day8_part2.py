import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day8_part2 import PASSWORD_START_OFFSET, main
from day8 import generate_password


EXAMPLE_INPUT = """\
Seed: abcde
Password start: 60
Password length: 8
"""


class PartTwoTests(unittest.TestCase):
    def test_prompt_example_at_large_start(self) -> None:
        self.assertEqual(
            generate_password(
                "abcde", 60 + PASSWORD_START_OFFSET, 8
            ),
            "edebcaac",
        )

    def test_reads_parameters_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(EXAMPLE_INPUT)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Password: edebcaac", output.getvalue())


if __name__ == "__main__":
    unittest.main()
