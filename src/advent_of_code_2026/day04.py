from re import fullmatch
from typing import assert_never
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day04.txt"


def determine_candidate_chars(char: str):
    if char == "?":
        return ["r", "o", "y", "b", "g", "v"]
    return [char]


def add_candidates(possibilities: list[str], candidate_chars: list[str]):
    # print("add_candidates", possibilities, candidate_chars)
    extracted_value = [p + c for p in possibilities for c in candidate_chars]
    return extracted_value


def test_instruction_set(barcode: str, instruction_set: str):
    # print("testing", instruction_set)
    repetitions = len(barcode) // len(instruction_set)
    remainder = len(barcode) % len(instruction_set)
    # print("rep", repetitions, remainder)
    repeated_instructions = (repetitions * instruction_set) + instruction_set[
        :remainder
    ]
    # print("repeated_instructions", repeated_instructions)
    match = fullmatch(barcode.replace("?", "."), repeated_instructions)
    return match is not None


def calculate_minimal_instructions(barcode: str):
    for size in range(1, len(barcode)):
        instruction_set = barcode[0:size]
        is_match = test_instruction_set(barcode, instruction_set)

        if is_match:
            return len(instruction_set)
    return len(barcode)


def generate_instruction_sets(barcode: str):
    prefixes = [""]
    for char in barcode:
        prefixes = [p + c for p in prefixes for c in determine_candidate_chars(char)]
        yield from prefixes


def score_line(line: str):
    # print("score_line:", line)
    # possibilities: list[str] = [""]
    # for char in line:
    #     # print("poss:", possibilities, "char:", char)
    #     possibilities = add_candidates(possibilities, determine_candidate_chars(char))
    # # print("final possibilities:", possibilities)
    # return min(calculate_minimal_instructions(s) for s in possibilities)
    # print([*generate_instruction_sets(line)])
    for instruction_set in generate_instruction_sets(line):
        if test_instruction_set(line, instruction_set):
            return len(instruction_set)
    msg = f"no result found for '{line}'"
    raise AssertionError(msg)


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    return sum(score_line(line) for line in puzzle_input.splitlines())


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
