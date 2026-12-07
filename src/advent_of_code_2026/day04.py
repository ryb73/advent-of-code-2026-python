from collections.abc import Iterator
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day04.txt"


def determine_candidate_chars(char: str):
    if char == "?":
        return ["r", "o", "y", "b", "g", "v"]
    return [char]


def test_instruction_set(barcode: str, instruction_set: str):
    for i in range(len(barcode)):
        if (
            barcode[i] != "?"
            and barcode[i] != instruction_set[i % len(instruction_set)]
        ):
            return False
    return True


def calculate_minimal_instructions(barcode: str):
    for size in range(1, len(barcode)):
        instruction_set = barcode[0:size]
        is_match = test_instruction_set(barcode, instruction_set)

        if is_match:
            return len(instruction_set)
    return len(barcode)


def generate_instruction_sets(barcode: str) -> Iterator[str]:
    prefixes = [""]
    for char in barcode:
        prefixes = [p + c for p in prefixes for c in determine_candidate_chars(char)]
        yield from prefixes


def score_barcode(barcode: str):
    for instruction_set_size in range(1, len(barcode)):
        # Assume the instruction set matches until proven otherwise
        instruction_set_matches = True

        for instruction_set_index in range(instruction_set_size):
            locked_in_character = None
            for barcode_index in range(
                instruction_set_index, len(barcode), instruction_set_size
            ):
                if barcode[barcode_index] == "?":
                    pass
                elif locked_in_character is None:
                    locked_in_character = barcode[barcode_index]
                elif locked_in_character != barcode[barcode_index]:
                    instruction_set_matches = False
                    break

            if not instruction_set_matches:
                break

        if instruction_set_matches:
            return instruction_set_size

    return len(barcode)


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    extracted_value_1 = [score_barcode(line) for line in puzzle_input.splitlines()]
    # print("scores", extracted_value_1)
    return sum(extracted_value_1)


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """

    # n = time()
    extracted_value = score_barcode("".join(puzzle_input.splitlines()))
    # print("time", time() - n)
    return extracted_value


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
