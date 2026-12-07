from collections.abc import Iterator
from dataclasses import dataclass
from functools import reduce
from pathlib import Path

INPUT_PATH = Path(__file__).parents[2] / "inputs" / "day05.txt"


@dataclass
class Digit:
    digit: int


@dataclass
class Multiply:
    factor: int


@dataclass
class Divide:
    divisor: int


@dataclass
class Replace:
    old: str
    new: str


@dataclass
class Octal:
    pass


@dataclass
class Backspace:
    pass


Button = Digit | Multiply | Divide | Replace | Octal | Backspace


def parse_button(button: str):
    without_brackets = button[1:-1]
    if without_brackets == "oct":
        return Octal()
    if without_brackets == "bksp":
        return Backspace()
    if without_brackets.startswith("*"):
        return Multiply(int(without_brackets[1:]))
    if without_brackets.startswith("/"):
        return Divide(int(without_brackets[1:]))

    replace_pieces = without_brackets.split("->")
    if len(replace_pieces) == 1:
        return Digit(int(replace_pieces[0]))

    return Replace((replace_pieces[0]), (replace_pieces[1]))


def parse_input(buttons: str):
    pieces = buttons.split()
    return [parse_button(p) for p in pieces]


def apply_button(initial_value: int, button: Button):
    match button:
        case Digit(digit):
            return initial_value * 10 + digit
        case Multiply(factor):
            return initial_value * factor
        case Divide(divisor):
            return initial_value // divisor
        case Backspace():
            return initial_value // 10
        case Octal():
            return int(f"{initial_value:o}")
        case Replace(old, new):
            return int(str(initial_value).replace(old, new))


def apply_buttons(buttons: list[Button]):
    return reduce(apply_button, buttons, 0)


def generate_combinations(
    buttons: list[Button], max_len: int = 3
) -> Iterator[list[Button]]:
    if max_len < 1:
        return

    for button in buttons:
        yield [button]

    for combination in generate_combinations(buttons, max_len - 1):
        for button in buttons:
            yield [button, *combination]


VALUE_UPPER_BOUND_INCLUSIVE = 9999


def generate_boundless_combinations(buttons: list[Button]) -> set[int]:
    result: set[int] = set()
    stack = [0]

    while len(stack) > 0:
        current_value = stack.pop()
        for button in buttons:
            new_value = apply_button(current_value, button)
            if new_value in result:
                continue

            if new_value <= VALUE_UPPER_BOUND_INCLUSIVE:
                result.add(new_value)
                stack.append(new_value)

    return result


def solve_part_1(puzzle_input: str):
    """Solve part 1 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 1.
    """

    buttons = parse_input(puzzle_input)
    return sum({apply_buttons(combo) for combo in generate_combinations(buttons)})


def solve_part_2(puzzle_input: str):
    """Solve part 2 of the puzzle.

    Args:
        puzzle_input: The raw puzzle input.

    Returns:
        The answer to part 2.
    """

    buttons = parse_input(puzzle_input)
    return sum(generate_boundless_combinations(buttons))


def main() -> None:
    """Read the default input file and print both answers."""
    puzzle_input = INPUT_PATH.read_text()
    print(f"Part 1: {solve_part_1(puzzle_input)}")
    print(f"Part 2: {solve_part_2(puzzle_input)}")


if __name__ == "__main__":
    main()
