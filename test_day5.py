import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day5 import (
    main,
    parse_buttons,
    press_button,
    reachable_values,
    sum_reachable_values,
)


SAMPLE_BUTTONS = "[9] [*9] [/2] [1->9] [oct] [bksp]"


class ParseButtonsTests(unittest.TestCase):
    def test_parses_all_button_kinds(self) -> None:
        self.assertEqual(
            parse_buttons("[3] [*11] [/7] [1->8] [oct] [bksp]"),
            [
                ("append", 3, 0),
                ("multiply", 11, 0),
                ("divide", 7, 0),
                ("replace", 1, 8),
                ("oct", 0, 0),
                ("bksp", 0, 0),
            ],
        )

    def test_rejects_division_by_zero(self) -> None:
        with self.assertRaisesRegex(ValueError, "must not divide by zero"):
            parse_buttons("[/0]")

    def test_rejects_invalid_button(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid microwave button"):
            parse_buttons("[nope]")

    def test_rejects_unbracketed_text(self) -> None:
        with self.assertRaisesRegex(ValueError, "unexpected text"):
            parse_buttons("[3] extra")

    def test_rejects_empty_button_list(self) -> None:
        with self.assertRaisesRegex(ValueError, "no microwave buttons"):
            parse_buttons(" \n ")


class PressButtonTests(unittest.TestCase):
    def test_appends_digits(self) -> None:
        append_3 = ("append", 3, 0)
        self.assertEqual(press_button(0, append_3), 3)
        self.assertEqual(press_button(12, append_3), 123)

    def test_multiplies(self) -> None:
        self.assertEqual(press_button(123, ("multiply", 11, 0)), 1353)

    def test_divides_with_floor(self) -> None:
        self.assertEqual(press_button(118, ("divide", 7, 0)), 16)

    def test_replaces_all_instances_of_digit(self) -> None:
        self.assertEqual(press_button(101, ("replace", 1, 8)), 808)
        self.assertEqual(press_button(0, ("replace", 0, 8)), 8)

    def test_converts_to_octal_digits(self) -> None:
        self.assertEqual(press_button(123, ("oct", 0, 0)), 173)

    def test_backspace(self) -> None:
        button = ("bksp", 0, 0)
        self.assertEqual(press_button(26, button), 2)
        self.assertEqual(press_button(2, button), 0)
        self.assertEqual(press_button(0, button), 0)


class ReachableValuesTests(unittest.TestCase):
    def test_prompt_example_sums_to_4268(self) -> None:
        buttons = parse_buttons(SAMPLE_BUTTONS)
        self.assertEqual(sum_reachable_values(buttons), 4268)

    def test_includes_initial_value_and_shorter_sequences(self) -> None:
        buttons = parse_buttons("[3]")
        self.assertEqual(reachable_values(buttons, presses=2), {0, 3, 33})

    def test_zero_presses_only_reaches_initial_value(self) -> None:
        self.assertEqual(reachable_values(parse_buttons("[3]"), presses=0), {0})


class CliTests(unittest.TestCase):
    def test_reads_buttons_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE_BUTTONS)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Sum of reachable values: 4268", output.getvalue())


if __name__ == "__main__":
    unittest.main()
