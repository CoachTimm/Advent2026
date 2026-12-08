import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day4_part2 import main, parse_barcode_document
from day4 import minimum_instruction_count


SAMPLE = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

SAMPLE_COMPACT = (
    "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or"
    "????r?o????????r??v?r"
)


class ParseBarcodeDocumentTests(unittest.TestCase):
    def test_removes_newlines_and_whitespace(self) -> None:
        self.assertEqual(parse_barcode_document("r?o\n?g \n"), "r?o?g")

    def test_rejects_empty_document(self) -> None:
        with self.assertRaisesRegex(ValueError, "no colors"):
            parse_barcode_document("\n \t")

    def test_rejects_unknown_characters_after_joining(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid barcode"):
            parse_barcode_document("r\nx")


class MinimumInstructionCountTests(unittest.TestCase):
    def test_prompt_example_requires_sixteen_instructions(self) -> None:
        barcode = parse_barcode_document(SAMPLE)
        self.assertEqual(barcode, SAMPLE_COMPACT)
        self.assertEqual(minimum_instruction_count(barcode), 16)

    def test_fully_unknown_barcode_needs_one_instruction(self) -> None:
        self.assertEqual(minimum_instruction_count(parse_barcode_document("??\n??")), 1)


class CliTests(unittest.TestCase):
    def test_reads_multiline_barcode_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Instructions: 16", output.getvalue())


if __name__ == "__main__":
    unittest.main()
