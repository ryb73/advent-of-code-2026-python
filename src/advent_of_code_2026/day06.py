from pprint import pprint
from math import sqrt, floor
from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day06.txt"
REFERENCE_COORDINATES_INPUT_PATH = (
    Path(__file__).parents[2] / "inputs" / "day06-pt-2-reference-coordinates.txt"
)


@dataclass
class ParsedLine:
    node_id: int
    adjacent_node_ids: list[int]


def parse_line(line: str):
    node_id, adjacent_node_ids = line.split("-")
    return ParsedLine(
        node_id=int(node_id),
        adjacent_node_ids=[int(id_str) for id_str in adjacent_node_ids.split(",")],
    )


def parse_input(puzzle_input: str):
    lines = (parse_line(line) for line in puzzle_input.splitlines())
    adjacency_list: dict[int, set[int]] = {}
    for line in lines:
        node_id_1 = line.node_id
        adjacency_list.setdefault(node_id_1, set())
        for node_id_2 in line.adjacent_node_ids:
            adjacency_list.setdefault(node_id_2, set())
            adjacency_list[node_id_1].add(node_id_2)
            adjacency_list[node_id_2].add(node_id_1)

    return adjacency_list


def are_all_equal(values: Iterator[object]) -> bool:
    try:
        first = next(values)
    except StopIteration:
        return True

    return all(v == first for v in values)


AdjacencyList = dict[int, set[int]]


def find_corners(adjecency_list: AdjacencyList):
    return {
        node_id
        for node_id, adjacent_ids in adjecency_list.items()
        if len(adjacent_ids) == 2
    }


def bfs(adjecency_list: AdjacencyList):
    distances: dict[int, dict[int, int]] = dict[int, dict[int, int]]()
    for outer_node_id in adjecency_list:
        distances[outer_node_id] = {outer_node_id: 0}

        queue = deque([outer_node_id])
        while queue:
            queued_node_id = queue.popleft()
            queued_adjacencies = adjecency_list[queued_node_id]
            for upcoming_node_id in queued_adjacencies:
                if upcoming_node_id not in distances[outer_node_id]:
                    distances[outer_node_id][upcoming_node_id] = (
                        distances[outer_node_id][queued_node_id] + 1
                    )
                    queue.append(upcoming_node_id)

    return distances


def prep_puzzle(
    puzzle_input: str,
) -> tuple[dict[int, set[int]], set[int], dict[int, dict[int, int]]]:
    adjecency_list = parse_input(puzzle_input)
    corner_ids = find_corners(adjecency_list)
    distances = bfs(adjecency_list)
    return adjecency_list, corner_ids, distances


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    _, corner_ids, distances = prep_puzzle(puzzle_input)

    return next(
        node_id_1
        for node_id_1, distances in distances.items()
        if are_all_equal(
            distance
            for node_id_2, distance in distances.items()
            if node_id_2 in corner_ids
        )
    )


def load_reference_coordinates():
    text = REFERENCE_COORDINATES_INPUT_PATH.read_text()
    return {
        i + 1: ([int(v) for v in line.split(",")])
        for i, line in enumerate(text.splitlines())
    }


def find_in_grid(grid: list[list[int]], target_id: int):
    for x in range(len(grid)):
        for y in range(len(grid)):
            if grid[x][y] == target_id:
                return x, y
    msg = f"node {target_id} not found"
    raise ValueError(msg)


@dataclass(frozen=True, slots=True)
class Orientation:
    x: tuple[int, int]
    y: tuple[int, int]


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """

    adjecency_list, corner_ids, distances = prep_puzzle(puzzle_input)

    reference_coordinates = load_reference_coordinates()

    grid_size = floor(sqrt(len(adjecency_list)))
    grid = [[-1] * grid_size for _ in range(grid_size)]

    corner_iter = iter(corner_ids)
    # Start with guessed orientation, then fill out the grid, and after rotate to match
    # reference
    ul = next(corner_iter)
    grid[0][0] = ul
    lr = ur = ll = None

    corner_2 = next(corner_iter)
    # If the distance > grid_size, this is the opposite corner
    if distances[corner_2][ul] > grid_size:
        lr = corner_2
    else:
        ur = corner_2

    corner_3 = next(corner_iter)
    corner_4 = next(corner_iter)
    if distances[corner_3][ul] > grid_size:
        lr = corner_3
        ll = corner_4
    elif lr:
        ur = corner_3
        ll = corner_4
    else:
        ll = corner_3
        lr = corner_4

    assert ur

    grid[-1][-1] = lr
    grid[-1][0] = ur
    grid[-1][-1] = lr
    grid[0][-1] = ll

    queue = deque(
        (node_id, (grid_size, grid_size, grid_size * 2), (0, 0))
        for node_id in adjecency_list[ul]
    )
    seen = {ul, ur, ll, lr}
    while queue:
        node_id, previous_distances, previous_coordinates = queue.popleft()
        if node_id in seen:
            continue

        seen.add(node_id)

        prev_distance_ur, prev_distance_ll, previous_distance_lr = previous_distances
        previous_x, previous_y = previous_coordinates

        # print()
        # print("node:", node_id)
        # print("previous:", previous_distances, previous_coordinates)

        node_distances = distances[node_id]
        distance_ur = node_distances[ur]
        distance_ll = node_distances[ll]
        distance_lr = node_distances[lr]

        if distance_ur < prev_distance_ur and distance_lr < previous_distance_lr:
            direction = (1, 0)
        elif distance_ur > prev_distance_ur and distance_lr > previous_distance_lr:
            direction = (-1, 0)
        elif distance_ll < prev_distance_ll and distance_lr < previous_distance_lr:
            direction = (0, 1)
        else:
            direction = (0, -1)

        # print("new distances:", distance_ur, distance_ll, distance_lr)
        # print("direction:", direction)

        new_x = previous_x + direction[0]
        new_y = previous_y + direction[1]
        assert grid[new_x][new_y] == -1, (
            f"slot {new_x},{new_y} already occupied by {grid[new_x][new_y]}"
        )
        grid[new_x][new_y] = node_id

        queue.extend(
            (adj_node_id, (distance_ur, distance_ll, distance_lr), (new_x, new_y))
            for adj_node_id in adjecency_list[node_id]
        )

    pprint(grid)

    assert all(cell > 0 for column in grid for cell in column)

    one_x_virtual, one_y_virtual = find_in_grid(grid, 1)
    two_x_virtual, two_y_virtual = find_in_grid(grid, 2)
    three_x_virtual, three_y_virtual = find_in_grid(grid, 3)

    one_x_actual, one_y_actual = reference_coordinates[1]
    two_x_actual, two_y_actual = reference_coordinates[2]
    three_x_actual, three_y_actual = reference_coordinates[3]

    dx_one_two_virtual = two_x_virtual - one_x_virtual
    dx_two_three_virtual = three_x_virtual - two_x_virtual
    dy_one_two_virtual = two_y_virtual - one_y_virtual
    dy_two_three_virtual = three_y_virtual - two_y_virtual
    dx_one_two_actual = two_x_actual - one_x_actual
    dx_two_three_actual = three_x_actual - two_x_actual
    dy_one_two_actual = two_y_actual - one_y_actual
    dy_two_three_actual = three_y_actual - two_y_actual

    pprint(
        {
            "one_actual": (one_x_actual, one_y_actual),
            "two_actual": (two_x_actual, two_y_actual),
            "three_actual": (three_x_actual, three_y_actual),
            "dx_one_two_actual": dx_one_two_actual,
            "dx_two_three_actual": dx_two_three_actual,
            "dy_one_two_actual": dy_one_two_actual,
            "dy_two_three_actual": dy_two_three_actual,
        }
    )
    pprint(
        {
            "one_virtual": (one_x_virtual, one_y_virtual),
            "two_virtual": (two_x_virtual, two_y_virtual),
            "three_virtual": (three_x_virtual, three_y_virtual),
            "dx_one_two_virtual": dx_one_two_virtual,
            "dx_two_three_virtual": dx_two_three_virtual,
            "dy_one_two_virtual": dy_one_two_virtual,
            "dy_two_three_virtual": dy_two_three_virtual,
        }
    )

    hypotheses = [
        Orientation(
            x=((rotate & 1) * flip_x, (rotate ^ 1) * flip_y),
            y=((rotate ^ 1) * flip_x, (rotate & 1) * flip_y),
        )
        for rotate in [0, 1]
        for flip_x in [-1, 1]
        for flip_y in [-1, 1]
    ]

    found: list[Orientation] = []
    for hypothesis in hypotheses:
        print()
        print("hypothesis", hypothesis)

        two_x_guess, two_y_guess = apply_orientation(
            (one_x_actual, one_y_actual),
            hypothesis,
            (dx_one_two_virtual, dy_one_two_virtual),
        )
        if two_x_guess != two_x_actual:
            continue
        if two_y_guess != two_y_actual:
            continue

        three_x_guess, three_y_guess = apply_orientation(
            (two_x_actual, two_y_actual),
            hypothesis,
            (dx_two_three_virtual, dy_two_three_virtual),
        )
        if three_x_guess != three_x_actual:
            continue
        if three_y_guess != three_y_actual:
            continue

        found.append(hypothesis)

    # print("found", found)

    assert len(found) == 1, f"len(found) == {len(found)}"
    # print(
    #     "applied (2):",
    #     apply_orientation(
    #         (one_x_actual, one_y_actual),
    #         found[0],
    #         (dx_one_two_virtual, dy_one_two_virtual),
    #         debug=True,
    #     ),
    # )

    # for y in range(grid_size):
    #     for x in range(grid_size):
    #         stdout.write(f"{grid[x][y]}\t")
    #     stdout.write("\n")

    twenty26_x_virtual, twenty26_y_virtual = find_in_grid(grid, 2026)
    dx_one_twenty26_virtual = twenty26_x_virtual - one_x_virtual
    dy_one_twenty26_virtual = twenty26_y_virtual - one_y_virtual
    return apply_orientation(
        (one_x_actual, one_y_actual),
        found[0],
        (dx_one_twenty26_virtual, dy_one_twenty26_virtual),
        debug=True,
    )


def apply_orientation(
    start_actual: tuple[int, int],
    orientation: Orientation,
    vector_virtual: tuple[int, int],
    *,
    debug: bool = False,
) -> tuple[int, int]:
    if debug:
        print()
        print("start_actual:", start_actual)
        print("orientation:", orientation)
        print("vector_virtual:", vector_virtual)

    x = (
        start_actual[0]
        + orientation.x[0] * vector_virtual[0]
        + orientation.x[1] * vector_virtual[1]
    )
    y = (
        start_actual[1]
        + orientation.y[0] * vector_virtual[0]
        + orientation.y[1] * vector_virtual[1]
    )
    return x, y


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
