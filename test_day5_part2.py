import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day5 import parse_buttons
from day5_part2 import (
    MAX_DISPLAY_VALUE,
    main,
    press_button_with_limit,
    reachable_values,
    sum_reachable_values,
)


SAMPLE_BUTTONS = "[9] [*9] [/2] [1->9] [oct] [bksp]"


class PressButtonWithLimitTests(unittest.TestCase):
    def test_overflow_leaves_original_value_unchanged(self) -> None:
        self.assertEqual(
            press_button_with_limit(8192, ("multiply", 2, 0)),
            8192,
        )

    def test_allows_exactly_four_digits(self) -> None:
        self.assertEqual(
            press_button_with_limit(999, ("append", 9, 0)),
            MAX_DISPLAY_VALUE,
        )

    def test_append_overflow_is_a_no_op(self) -> None:
        self.assertEqual(
            press_button_with_limit(9999, ("append", 9, 0)),
            9999,
        )


class ReachableValuesTests(unittest.TestCase):
    def test_prompt_example_sums_to_35332647(self) -> None:
        buttons = parse_buttons(SAMPLE_BUTTONS)
        self.assertEqual(sum_reachable_values(buttons), 35332647)

    def test_reachable_values_stay_within_four_digits(self) -> None:
        buttons = parse_buttons("[9] [*9]")
        values = reachable_values(buttons)
        self.assertIn(9999, values)
        self.assertTrue(all(0 <= value <= MAX_DISPLAY_VALUE for value in values))

    def test_overflowing_button_can_still_reach_other_values(self) -> None:
        buttons = parse_buttons("[9] [*2]")
        values = reachable_values(buttons)
        self.assertIn(9999, values)
        self.assertIn(999, values)


class CliTests(unittest.TestCase):
    def test_reads_buttons_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE_BUTTONS)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Sum of reachable values: 35332647", output.getvalue())


if __name__ == "__main__":
    unittest.main()
