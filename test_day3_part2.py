import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day3_part2 import count_rotated_squares, main
from day3 import parse_map


class CountRotatedSquaresTests(unittest.TestCase):
    def test_examples_with_one_square(self) -> None:
        examples = [
            "#...#\n.....\n.....\n.....\n#...#",
            ".#...\n....#\n.....\n#....\n...#.",
            "..#..\n.....\n#...#\n.....\n..#..",
            "....#..\n.......\n#......\n.......\n......#\n.......\n..#....",
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertEqual(count_rotated_squares(parse_map(example)), 1)

    def test_examples_with_six_squares(self) -> None:
        examples = [
            "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#",
            "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..",
        ]
        for example in examples:
            with self.subTest(example=example):
                self.assertEqual(count_rotated_squares(parse_map(example)), 6)

    def test_five_by_five_example_has_five_squares(self) -> None:
        rows = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
        self.assertEqual(count_rotated_squares(rows), 5)

    def test_fully_filled_seven_by_seven_map_has_196_squares(self) -> None:
        self.assertEqual(count_rotated_squares(["#######" for _ in range(7)]), 196)

    def test_rejects_ragged_rows(self) -> None:
        with self.assertRaisesRegex(ValueError, "same width"):
            count_rotated_squares(["#.", "#"])

    def test_rejects_unknown_characters(self) -> None:
        with self.assertRaisesRegex(ValueError, "only"):
            count_rotated_squares(["#x"])


class CliTests(unittest.TestCase):
    def test_reads_map_from_stdin(self) -> None:
        output = StringIO()
        with (
            patch("day1.sys.stdin", StringIO("#..#\n.##.\n.##.\n#..#\n")),
            redirect_stdout(output),
        ):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Squares: 2", output.getvalue())


if __name__ == "__main__":
    unittest.main()
