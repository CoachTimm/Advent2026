import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day4 import (
    main,
    minimum_instruction_count,
    parse_barcodes,
    total_instruction_count,
)


SAMPLE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""


class ParseBarcodesTests(unittest.TestCase):
    def test_parses_one_barcode_per_line(self) -> None:
        self.assertEqual(parse_barcodes("rgb\n?rv\n"), ["rgb", "?rv"])

    def test_rejects_empty_input(self) -> None:
        with self.assertRaisesRegex(ValueError, "no barcodes"):
            parse_barcodes("\n ")

    def test_rejects_invalid_characters(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid character"):
            parse_barcodes("r?x")


class MinimumInstructionCountTests(unittest.TestCase):
    def test_prompt_examples(self) -> None:
        expected = [3, 2, 5, 4, 1, 1]
        for barcode, count in zip(SAMPLE.splitlines(), expected):
            with self.subTest(barcode=barcode):
                self.assertEqual(minimum_instruction_count(barcode), count)

    def test_unknowns_can_share_an_instruction(self) -> None:
        self.assertEqual(minimum_instruction_count("????"), 1)

    def test_non_divisor_period_can_match_truncated_repeat(self) -> None:
        self.assertEqual(minimum_instruction_count("royr"), 3)

    def test_rejects_empty_barcode(self) -> None:
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            minimum_instruction_count("")

    def test_rejects_invalid_barcode_character(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid barcode"):
            minimum_instruction_count("rx")


class CliTests(unittest.TestCase):
    def test_reads_barcodes_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Total instructions: 16", output.getvalue())

    def test_sums_counts_for_multiple_barcodes(self) -> None:
        self.assertEqual(total_instruction_count(["rgb", "?rv", "???"]), 6)


if __name__ == "__main__":
    unittest.main()
