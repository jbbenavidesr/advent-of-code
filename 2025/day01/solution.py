"""
Advent of Code 2025 - Day 01
https://adventofcode.com/2025/day/01
"""

from pathlib import Path


def parse_input(filename: Path):
    """Parse the puzzle input."""
    with filename.open() as f:
        return f.read().strip()


def part1(data: str) -> int:
    """Solve part 1."""

    pointer = 50
    count = 0

    for line in data.split("\n"):
        if line[0] == "R":
            pointer = (pointer + int(line[1:])) % 100
        elif line[0] == "L":
            pointer = (pointer - int(line[1:])) % 100

        if pointer == 0:
            count += 1

    return count


def part2(data):
    """Solve part 2."""

    pointer = 50
    count = 0

    for line in data.split("\n"):
        for _ in range(int(line[1:])):
            if line[0] == "R":
                pointer += 1
            elif line[0] == "L":
                pointer -= 1

            pointer %= 100

            count += pointer == 0

    return count


if __name__ == "__main__":
    day_path = Path(__file__).parent

    # Test with example
    example_data = parse_input(day_path / "example.txt")
    print(f"Part 1 (example): {part1(example_data)}")
    print(f"Part 2 (example): {part2(example_data)}")

    # Solve with real input
    input_data = parse_input(day_path / "input.txt")
    print(f"Part 1: {part1(input_data)}")
    print(f"Part 2: {part2(input_data)}")
