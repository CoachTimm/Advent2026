"""Find the center light in an undirected square-grid connection graph."""

from __future__ import annotations

import argparse
from math import isqrt
import re
from collections import deque

from day1 import read_input

LINE_PATTERN = re.compile(r"(\d+)\s*-\s*(\d+(?:\s*,\s*\d+)*)")


def parse_connections(text: str) -> dict[int, set[int]]:
    """Parse each light's undirected connections from the instruction manual."""
    graph: dict[int, set[int]] = {}

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        match = LINE_PATTERN.fullmatch(line)
        if match is None:
            raise ValueError(f"invalid connection on line {line_number}: {line!r}")

        light = int(match.group(1))
        if light in graph:
            raise ValueError(f"light {light} is listed more than once")
        neighbors = {int(value.strip()) for value in match.group(2).split(",")}
        if light in neighbors:
            raise ValueError(f"light {light} cannot be connected to itself")
        graph[light] = neighbors

    if not graph:
        raise ValueError("the instruction manual contains no connections")

    for light, neighbors in list(graph.items()):
        for neighbor in neighbors:
            graph.setdefault(neighbor, set())
            graph[neighbor].add(light)

    return graph


def _distances_from(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    distances = {start: 0}
    pending = deque([start])
    while pending:
        light = pending.popleft()
        for neighbor in graph[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                pending.append(neighbor)
    return distances


def find_center_light(graph: dict[int, set[int]]) -> int:
    """Find the unique center of a connected odd-width square grid."""
    if not graph:
        raise ValueError("the connection graph contains no lights")

    light_count = len(graph)
    width = isqrt(light_count)
    if width < 3 or width * width != light_count or width % 2 == 0:
        raise ValueError("the map must be a square grid with an odd width")

    distances = _distances_from(graph, next(iter(graph)))
    if len(distances) != light_count:
        raise ValueError("the connection graph is not connected")

    expected_degrees = {2: 4, 3: 4 * (width - 2), 4: (width - 2) ** 2}
    actual_degrees: dict[int, int] = {}
    for neighbors in graph.values():
        degree = len(neighbors)
        actual_degrees[degree] = actual_degrees.get(degree, 0) + 1
    if actual_degrees != {degree: count for degree, count in expected_degrees.items() if count}:
        raise ValueError("the connections do not have square-grid degrees")

    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    middle_distance = width - 1
    corner_distances = [_distances_from(graph, corner) for corner in corners]
    centers = [
        light
        for light in graph
        if all(distances[light] == middle_distance for distances in corner_distances)
    ]
    if len(centers) != 1:
        raise ValueError("the connection graph does not have a unique middle light")
    return centers[0]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the ID of the center light in a square-grid graph."
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="file containing light connections; reads stdin when omitted "
        "or when set to '-'",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        graph = parse_connections(read_input(args.input))
        center = find_center_light(graph)
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Center light ID: {center}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
