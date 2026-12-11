from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day06.txt"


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


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    adjecency_list = parse_input(puzzle_input)

    corners_ids = {
        node_id
        for node_id, adjacent_ids in adjecency_list.items()
        if len(adjacent_ids) == 2
    }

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

    return next(
        node_id_1
        for node_id_1, distances in distances.items()
        if are_all_equal(
            distance
            for node_id_2, distance in distances.items()
            if node_id_2 in corners_ids
        )
    )


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """

    pass


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
