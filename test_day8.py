import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day8 import character_at, extend_seed, generate_password, main, parse_input


EXAMPLE_INPUT = """\
Seed: abcde
Password start: 60
Password length: 8
"""

EXAMPLE_EXTENDED = (
    "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"
)


class ParseInputTests(unittest.TestCase):
    def test_reads_seed_start_and_length(self) -> None:
        self.assertEqual(parse_input(EXAMPLE_INPUT), ("abcde", 60, 8))

    def test_rejects_malformed_input(self) -> None:
        with self.assertRaisesRegex(ValueError, "expected Seed"):
            parse_input("seed abcde")

    def test_rejects_zero_start(self) -> None:
        with self.assertRaisesRegex(ValueError, "start must be at least 1"):
            parse_input("Seed: abcde\nPassword start: 0\nPassword length: 8")

    def test_rejects_zero_length(self) -> None:
        with self.assertRaisesRegex(ValueError, "length must be at least 1"):
            parse_input("Seed: abcde\nPassword start: 1\nPassword length: 0")


class ExtendSeedTests(unittest.TestCase):
    def test_generates_example_string(self) -> None:
        self.assertEqual(extend_seed("abcde", len(EXAMPLE_EXTENDED)), EXAMPLE_EXTENDED)

    def test_returns_seed_when_already_long_enough(self) -> None:
        self.assertEqual(extend_seed("abcde", 3), "abcde")

    def test_rejects_empty_seed(self) -> None:
        with self.assertRaisesRegex(ValueError, "seed must not be empty"):
            extend_seed("", 2)


class GeneratePasswordTests(unittest.TestCase):
    def test_prompt_example_password(self) -> None:
        self.assertEqual(generate_password("abcde", 60, 8), "dceacbed")

    def test_first_position_is_one_based(self) -> None:
        self.assertEqual(generate_password("abcde", 1, 3), "abc")

    def test_random_access_matches_materialized_extension(self) -> None:
        generated = extend_seed("abcde", 300)
        for index, character in enumerate(generated):
            self.assertEqual(character_at("abcde", index), character)

    def test_rejects_seed_too_short_for_required_step(self) -> None:
        with self.assertRaisesRegex(ValueError, "too short"):
            character_at("a", 2)


class CliTests(unittest.TestCase):
    def test_reads_parameters_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(EXAMPLE_INPUT)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Password: dceacbed", output.getvalue())


if __name__ == "__main__":
    unittest.main()
