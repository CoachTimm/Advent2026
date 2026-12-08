import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day1 import main, most_common_ids, parse_numbers, sum_and_product


SAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


class ParseNumbersTests(unittest.TestCase):
    def test_parses_whitespace_and_comma_separated_integers(self) -> None:
        self.assertEqual(parse_numbers("1, 2\n-3 4"), [1, 2, -3, 4])

    def test_rejects_empty_input(self) -> None:
        with self.assertRaisesRegex(ValueError, "no numbers"):
            parse_numbers(" \n, ")

    def test_rejects_invalid_integer(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid integer"):
            parse_numbers("1 nope")


class MostCommonIdsTests(unittest.TestCase):
    def test_returns_ids_in_frequency_order(self) -> None:
        self.assertEqual(
            most_common_ids(parse_numbers(SAMPLE), 3),
            [(57, 6), (43, 5), (76, 4)],
        )

    def test_ties_keep_first_appearance_order(self) -> None:
        self.assertEqual(most_common_ids([8, 3, 8, 3, 5], 3), [(8, 2), (3, 2), (5, 1)])

    def test_returns_all_available_ids_when_n_is_too_large(self) -> None:
        self.assertEqual(most_common_ids([2, 1, 2], 5), [(2, 2), (1, 1)])

    def test_rejects_non_positive_n(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least 1"):
            most_common_ids([1], 0)


class SumAndProductTests(unittest.TestCase):
    def test_returns_sum_and_product(self) -> None:
        self.assertEqual(sum_and_product([76, 57, 43]), (176, 186276))


class CliTests(unittest.TestCase):
    def test_prints_sum_and_product(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Sum: 176", output.getvalue())
        self.assertIn("Product: 186276", output.getvalue())


if __name__ == "__main__":
    unittest.main()
