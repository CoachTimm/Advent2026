import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day6 import parse_connections
from day6_part2 import find_light_coordinates, main
import day6_part2


SAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

SAMPLE_ANCHORS = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20),
}


class FindLightCoordinatesTests(unittest.TestCase):
    def test_prompt_example_places_light_seven_at_twelve_twenty_two(self) -> None:
        graph = parse_connections(SAMPLE)
        self.assertEqual(find_light_coordinates(graph, 7, SAMPLE_ANCHORS), (12, 22))

    def test_rejects_missing_target(self) -> None:
        graph = parse_connections(SAMPLE)
        with self.assertRaisesRegex(ValueError, "not in the connection graph"):
            find_light_coordinates(graph, 99, SAMPLE_ANCHORS)

    def test_rejects_missing_anchor(self) -> None:
        graph = parse_connections(SAMPLE)
        anchors = {1: (11, 20), 2: (10, 22), 99: (12, 20)}
        with self.assertRaisesRegex(ValueError, "anchor light"):
            find_light_coordinates(graph, 7, anchors)

    def test_rejects_inconsistent_anchor_coordinates(self) -> None:
        graph = parse_connections(SAMPLE)
        anchors = {1: (11, 20), 2: (10, 22), 3: (20, 20)}
        with self.assertRaisesRegex(ValueError, "do not uniquely orient"):
            find_light_coordinates(graph, 7, anchors)


class CliTests(unittest.TestCase):
    def test_reads_graph_from_stdin(self) -> None:
        output = StringIO()
        with (
            patch("day1.sys.stdin", StringIO(SAMPLE)),
            patch.object(day6_part2, "ACTUAL_ANCHORS", SAMPLE_ANCHORS),
            patch.object(day6_part2, "TARGET_LIGHT", 7),
            redirect_stdout(output),
        ):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Light 7: 12,22", output.getvalue())


if __name__ == "__main__":
    unittest.main()
