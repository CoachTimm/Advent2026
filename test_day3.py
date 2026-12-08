import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day3 import count_squares, main, parse_map


class ParseMapTests(unittest.TestCase):
    def test_parses_map_and_trailing_newline(self) -> None:
        self.assertEqual(parse_map("#.\n.#\n"), ["#.", ".#"])

    def test_rejects_empty_map(self) -> None:
        with self.assertRaisesRegex(ValueError, "no rows"):
            parse_map("\n ")

    def test_rejects_ragged_rows(self) -> None:
        with self.assertRaisesRegex(ValueError, "same width"):
            parse_map("#.\n#")

    def test_rejects_unknown_characters(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid map character"):
            parse_map("#x")


class CountSquaresTests(unittest.TestCase):
    def test_counts_single_square(self) -> None:
        rows = ["#...#", ".....", ".....", ".....", "#...#"]
        self.assertEqual(count_squares(rows), 1)

    def test_counts_two_squares_from_prompt(self) -> None:
        rows = ["#..#", ".##.", ".##.", "#..#"]
        self.assertEqual(count_squares(rows), 2)

    def test_counts_squares_of_multiple_sizes(self) -> None:
        rows = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
        self.assertEqual(count_squares(rows), 5)

    def test_fully_filled_five_by_five_map_has_30_squares(self) -> None:
        self.assertEqual(count_squares(["#####" for _ in range(5)]), 30)

    def test_diagonal_corners_alone_do_not_form_a_grid_aligned_square(self) -> None:
        self.assertEqual(count_squares(["#.", ".#"]), 0)


class CliTests(unittest.TestCase):
    def test_reads_map_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO("#..#\n.##.\n.##.\n#..#\n")), redirect_stdout(
            output
        ):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Squares: 2", output.getvalue())


if __name__ == "__main__":
    unittest.main()
