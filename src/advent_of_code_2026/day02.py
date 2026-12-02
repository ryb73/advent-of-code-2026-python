"""Advent of Code 2026, day 1."""

from collections import Counter
from collections.abc import Iterable
from functools import reduce
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day02.txt"

NODE_ORDER = "roygbv"


def calculate_distance_between(previous_stop: str, next_stop: str):
    if previous_stop == next_stop:
        return len(NODE_ORDER)

    previous_index = NODE_ORDER.index(previous_stop)
    next_index = NODE_ORDER.index(next_stop)
    return (next_index - previous_index) % len(NODE_ORDER)


def reducer(acc: tuple[int, str], next_stop: str):
    total, previous_stop = acc

    return (total + calculate_distance_between(previous_stop, next_stop), next_stop)


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """
    path = puzzle_input.strip()
    return reduce(reducer, path, (0, NODE_ORDER[0]))


def pick_longest_stop(origin: str, candidates: Iterable[str]):
    best_match = None
    for candidate in candidates:
        candidate_distance = calculate_distance_between(origin, candidate)
        if best_match is None or candidate_distance > best_match[1]:
            best_match = (candidate, candidate_distance)
    assert best_match is not None
    return best_match[0]


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """
    stops = puzzle_input.strip()
    stop_counts = Counter(stops)
    current_stop = "r"
    picked_stops: str = ""
    while len(stop_counts) > 0:
        next_stop = pick_longest_stop(current_stop, stop_counts.keys())
        picked_stops += next_stop * stop_counts[next_stop]
        del stop_counts[next_stop]
    return solve_part_1(picked_stops)


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
