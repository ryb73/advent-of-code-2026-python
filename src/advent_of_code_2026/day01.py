"""Advent of Code 2026, day 1."""

from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day01.txt"


def solve_part1(puzzle_input: str) -> int:
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """
    raise NotImplementedError


def solve_part2(puzzle_input: str) -> int:
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """
    raise NotImplementedError


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part1(puzzle_input)}")
    print(f"Part 2: {solve_part2(puzzle_input)}")


if __name__ == "__main__":
    main()
