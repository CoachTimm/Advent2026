import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from day6 import find_center_light, main, parse_connections


SAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


class ParseConnectionsTests(unittest.TestCase):
    def test_builds_undirected_adjacencies(self) -> None:
        graph = parse_connections("1-2,3\n2-4\n3-4\n4-1")
        self.assertEqual(graph[1], {2, 3, 4})
        self.assertIn(1, graph[2])

    def test_rejects_malformed_line(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid connection"):
            parse_connections("1-2,")

    def test_neighbor_without_own_line_is_still_in_graph(self) -> None:
        graph = parse_connections("1-2")
        self.assertEqual(graph, {1: {2}, 2: {1}})

    def test_rejects_duplicate_light_listing(self) -> None:
        with self.assertRaisesRegex(ValueError, "listed more than once"):
            parse_connections("1-2\n1-3")

    def test_rejects_empty_manual(self) -> None:
        with self.assertRaisesRegex(ValueError, "no connections"):
            parse_connections("\n ")


class FindCenterLightTests(unittest.TestCase):
    def test_prompt_example_has_center_light_six(self) -> None:
        self.assertEqual(find_center_light(parse_connections(SAMPLE)), 6)

    def test_finds_center_of_three_by_three_grid(self) -> None:
        graph = parse_connections(
            "1-2,4\n"
            "2-3,5\n"
            "3-6\n"
            "4-5,7\n"
            "5-6,8\n"
            "6-9\n"
            "7-8\n"
            "8-9\n"
        )
        self.assertEqual(find_center_light(graph), 5)

    def test_rejects_disconnected_graph(self) -> None:
        graph = parse_connections(
            "1-2,4\n"
            "2-3,5\n"
            "3-6\n"
            "4-5,7\n"
            "5-6,8\n"
            "6-9\n"
            "7-8\n"
            "8-9\n"
        )
        graph[4].clear()
        for neighbors in graph.values():
            neighbors.discard(4)
        with self.assertRaisesRegex(ValueError, "not connected"):
            find_center_light(graph)

    def test_rejects_non_square_graph(self) -> None:
        graph = parse_connections("1-2\n2-3")
        with self.assertRaisesRegex(ValueError, "square grid"):
            find_center_light(graph)


class CliTests(unittest.TestCase):
    def test_reads_connections_from_stdin(self) -> None:
        output = StringIO()
        with patch("day1.sys.stdin", StringIO(SAMPLE)), redirect_stdout(output):
            status = main([])
        self.assertEqual(status, 0)
        self.assertIn("Center light ID: 6", output.getvalue())


if __name__ == "__main__":
    unittest.main()
