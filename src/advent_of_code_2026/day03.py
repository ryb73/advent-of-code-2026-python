"""Advent of Code 2026, day 1."""

from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day03.txt"

NODE_ORDER = "roygbv"


def parse_grid(grid: str):
    splits = [
        [char == "#" for char in line] for line in grid.splitlines(keepends=False)
    ]
    return splits


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    grid = parse_grid(puzzle_input)
    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            corner1 = grid[y][x]
            if not corner1:
                continue

            for size in range(2, 1 + min(len(grid) - y, len(grid[y]) - x)):
                # print(f"{y}, {x}, {size}")
                corner2 = grid[y][x + size - 1]
                corner3 = grid[y + size - 1][x]
                corner4 = grid[y + size - 1][x + size - 1]
                if corner2 and corner3 and corner4:
                    count += 1

    return count


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """
    grid = parse_grid(puzzle_input)
    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            corner_upper_left = grid[y][x]
            if not corner_upper_left:
                continue

            for y_ur in range(y, len(grid)):
                # print(f"loop range: {x + 1}-{len(grid[y_ur])}")
                for x_ur in range(x + 1, len(grid[y_ur])):
                    corner_upper_right = grid[y_ur][x_ur]
                    if not corner_upper_right:
                        continue

                    dx = x_ur - x
                    dy = y_ur - y

                    y_lr = y_ur + dx
                    x_lr = x_ur - dy

                    if (
                        x_lr < 0
                        or y_lr < 0
                        or x_lr >= len(grid[y_ur])
                        or y_lr >= len(grid)
                    ):
                        continue

                    # print(
                    #     f"y={y}, x={x}, y_ur={y_ur}, x_ur={x_ur}, "
                    #     f"dy={dy}, dx={dx}, y_lr={y_lr}, x_lr={x_lr}"
                    # )

                    corner_lower_right = grid[y_lr][x_lr]

                    y_ll = y_lr - dy
                    x_ll = x_lr - dx

                    if (
                        x_ll < 0
                        or y_ll < 0
                        or x_ll >= len(grid[y_ur])
                        or y_ll >= len(grid)
                    ):
                        continue

                    corner_lower_left = grid[y_ll][x_ll]

                    if corner_lower_right and corner_lower_left:
                        count = count + 1

    return count


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
