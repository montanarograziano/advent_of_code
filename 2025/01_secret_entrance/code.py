"""AoC 1, 2025."""

# Standard library imports
import pathlib
import sys

INPUT_FILE = "input.txt"


def parse_data(puzzle_input: str):
    """Parse input."""
    return puzzle_input.splitlines()


def part1(data):
    """Solve part 1."""
    result = 0
    start = 50
    for line in data:
        direction = line[0]
        distance = int(line[1:])
        start = (
            (start + distance) % 100 if direction == "R" else (start - distance) % 100
        )
        if start == 0:
            result += 1

    return result


def part2(data):
    """Solve part 2."""
    result = 0
    start = 50
    for line in data:
        direction = line[0]
        distance = int(line[1:])
        for _ in range(distance):
            start = (start + 1) % 100 if direction == "R" else (start - 1) % 100
            if start == 0:
                result += 1

    return result


def solve(puzzle_input):
    """Solve the puzzle for the given input."""
    data = parse_data(puzzle_input)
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
