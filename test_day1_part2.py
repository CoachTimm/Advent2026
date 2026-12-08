import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day1_part2 import least_common_ids, main, product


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


class LeastCommonIdsTests(unittest.TestCase):
    def test_returns_ids_in_frequency_order(self) -> None:
        self.assertEqual(
            least_common_ids([57, 57, 55, 57, 76, 78, 57, 45, 43, 78,
                              43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76], 3),
            [(55, 1), (45, 2), (78, 3)],
        )

    def test_ties_keep_first_appearance_order(self) -> None:
        self.assertEqual(least_common_ids([8, 3, 8, 3, 5], 3), [(5, 1), (8, 2), (3, 2)])

    def test_returns_all_available_ids_when_count_is_too_large(self) -> None:
        self.assertEqual(least_common_ids([2, 1, 2], 5), [(1, 1), (2, 2)])

    def test_rejects_non_positive_count(self) -> None:
        with self.assertRaisesRegex(ValueError, "at least 1"):
            least_common_ids([1], 0)


class ProductTests(unittest.TestCase):
    def test_returns_product(self) -> None:
        self.assertEqual(product([45, 78, 55]), 193050)


class CliTests(unittest.TestCase):
    def test_prints_least_common_ids_and_product(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("55: 1", output.getvalue())
        self.assertIn("45: 2", output.getvalue())
        self.assertIn("78: 3", output.getvalue())
        self.assertIn("Product: 193050", output.getvalue())


if __name__ == "__main__":
    unittest.main()
