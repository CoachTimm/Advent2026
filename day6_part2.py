"""Find a light's coordinates using three known grid coordinates."""

from __future__ import annotations

import argparse
from itertools import combinations
from math import isqrt

from day1 import read_input
from day6 import _distances_from, parse_connections

ACTUAL_ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET_LIGHT = 2026


def find_light_coordinates(
    graph: dict[int, set[int]],
    light_id: int,
    anchor_coordinates: dict[int, tuple[int, int]],
) -> tuple[int, int]:
    """Embed the grid and orient it using three known light coordinates."""
    if light_id not in graph:
        raise ValueError(f"light {light_id} is not in the connection graph")
    if len(anchor_coordinates) != 3:
        raise ValueError("exactly three anchor coordinates are required")
    if any(anchor not in graph for anchor in anchor_coordinates):
        raise ValueError("every anchor light must be in the connection graph")

    width = isqrt(len(graph))
    if width < 3 or width * width != len(graph):
        raise ValueError("the connection graph is not a square grid")

    expected_degrees = {2: 4, 3: 4 * (width - 2), 4: (width - 2) ** 2}
    actual_degrees: dict[int, int] = {}
    for neighbors in graph.values():
        actual_degrees[len(neighbors)] = actual_degrees.get(len(neighbors), 0) + 1
    if actual_degrees != {degree: count for degree, count in expected_degrees.items() if count}:
        raise ValueError("the connections do not have square-grid degrees")

    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    distances = {corner: _distances_from(graph, corner) for corner in corners}
    if any(len(by_light) != len(graph) for by_light in distances.values()):
        raise ValueError("the connection graph is not connected")

    side_length = width - 1
    intrinsic: dict[int, tuple[int, int]] | None = None
    for first_corner, second_corner in combinations(corners, 2):
        if distances[first_corner][second_corner] != side_length:
            continue

        coordinates: dict[int, tuple[int, int]] = {}
        valid = True
        for light in graph:
            first_distance = distances[first_corner][light]
            second_distance = distances[second_corner][light]
            x_numerator = first_distance - second_distance + side_length
            y_numerator = first_distance + second_distance - side_length
            if x_numerator % 2 or y_numerator % 2:
                valid = False
                break
            coordinates[light] = (x_numerator // 2, y_numerator // 2)

        coordinate_values = list(coordinates.values())
        if not valid or not all(
            0 <= x <= side_length and 0 <= y <= side_length
            for x, y in coordinate_values
        ):
            continue
        if len(set(coordinate_values)) != len(graph):
            continue
        if not all(
            abs(coordinates[first][0] - coordinates[second][0])
            + abs(coordinates[first][1] - coordinates[second][1])
            == 1
            for first, neighbors in graph.items()
            for second in neighbors
        ):
            continue
        intrinsic = coordinates
        break

    if intrinsic is None:
        raise ValueError("could not embed connections as a square grid")

    def oriented(x: int, y: int, swap: bool, flip_x: bool, flip_y: bool) -> tuple[int, int]:
        if swap:
            x, y = y, x
        if flip_x:
            x = side_length - x
        if flip_y:
            y = side_length - y
        return x, y

    anchors = list(anchor_coordinates.items())
    first_anchor, (first_target_x, first_target_y) = anchors[0]
    possible_targets: set[tuple[int, int]] = set()
    for swap in (False, True):
        for flip_x in (False, True):
            for flip_y in (False, True):
                first_x, first_y = oriented(
                    *intrinsic[first_anchor], swap, flip_x, flip_y
                )
                offset_x = first_target_x - first_x
                offset_y = first_target_y - first_y
                if not all(
                    (
                        oriented(*intrinsic[anchor], swap, flip_x, flip_y)[0]
                        + offset_x,
                        oriented(*intrinsic[anchor], swap, flip_x, flip_y)[1]
                        + offset_y,
                    )
                    == coordinate
                    for anchor, coordinate in anchors[1:]
                ):
                    continue
                target_x, target_y = oriented(
                    *intrinsic[light_id], swap, flip_x, flip_y
                )
                possible_targets.add((target_x + offset_x, target_y + offset_y))

    if len(possible_targets) != 1:
        raise ValueError(
            "anchor coordinates do not uniquely orient the grid "
            f"({len(possible_targets)} possible target coordinates)"
        )
    return possible_targets.pop()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the coordinates of light 2026 in the oriented grid."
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
        coordinates = find_light_coordinates(
            graph,
            TARGET_LIGHT,
            ACTUAL_ANCHORS,
        )
    except (OSError, UnicodeError, ValueError) as exc:
        parser.error(str(exc))

    print(f"Light {TARGET_LIGHT}: {coordinates[0]},{coordinates[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
