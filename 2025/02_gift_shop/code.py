"""AoC 2, 2025."""

# Standard library imports
import pathlib
import sys

INPUT_FILE = "input.txt"


def parse_data(puzzle_input: str):
    """Parse input."""
    return puzzle_input.split(",")


def is_divisible_by_two(s):
    length = len(s)

    if length % 2 != 0:
        return False

    mid = length // 2

    first_half = s[:mid]
    second_half = s[mid:]

    return first_half == second_half


def part1(data: str):
    """Solve part 1."""

    res = 0
    for line in data:
        first_id, last_id = line.split("-")
        for id in range(int(first_id), int(last_id) + 1):
            w = str(id)
            if is_divisible_by_two(w):
                res += int(w)

    return res


def is_divisible(s):
    return s in (s + s)[1:-1]


def part2(data):
    """Solve part 2."""
    res = 0
    for line in data:
        first_id, last_id = line.split("-")
        for id in range(int(first_id), int(last_id) + 1):
            w = str(id)
            if is_divisible(w):
                res += int(w)

    return res


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse_data(puzzle_input)

    def has_equal_substrings(s: str) -> bool:
        """Check if string is made of equal repeating substrings."""
        length = len(s)
        for divisor in range(1, length // 2 + 1):
            if length % divisor == 0:
                substring = s[:divisor]
                if substring * (length // divisor) == s:
                    return True
        return False

    yield part1(data)
    yield part2(data)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        path = sys.argv[1]
        print(f"\n{path}:")
        solutions = solve(puzzle_input=pathlib.Path(path).read_text().rstrip())
        print("\n".join(str(solution) for solution in solutions))
    else:
        solutions = solve(puzzle_input=pathlib.Path(INPUT_FILE).read_text().rstrip())
        print("\n".join(str(solution) for solution in solutions))
