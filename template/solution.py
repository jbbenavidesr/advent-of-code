"""
Advent of Code YYYY - Day XX
https://adventofcode.com/YYYY/day/XX
"""

from pathlib import Path


def parse_input(filename: Path):
    """Parse the puzzle input."""
    with filename.open() as f:
        return f.read().strip()


def part1(data):
    """Solve part 1."""
    pass


def part2(data):
    """Solve part 2."""
    pass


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
