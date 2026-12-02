"""Advent of Code 2026, day 1."""

from collections import Counter
from math import prod
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day01.txt"


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """
    counts = Counter(puzzle_input.splitlines())
    three_most_common = counts.most_common(3)
    return prod(int(k) for k, _ in three_most_common)


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """
    counts = Counter(map(int, puzzle_input.split()))
    # return list(counts.most_common())
    three_least_common = counts.most_common()[:-4:-1]
    # three_least_common = counts.most_common()
    return prod(k for k, _ in three_least_common)
    # return list(three_least_common)


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
