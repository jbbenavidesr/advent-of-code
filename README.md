# Advent of Code

My personal workspace for [Advent of Code](https://adventofcode.com/) challenges. This repository is designed to be simple and flexible, supporting multiple years, languages, and approaches.

## Structure

```
advent-of-code/
├── template/           # Template files for starting each day
├── scripts/            # Helper scripts
│   └── new_day.sh     # Quick scaffold a new day
├── 2024/              # Solutions for 2024
│   └── day01/
│       ├── solution.py    # Solution code
│       ├── input.txt      # Personal puzzle input (gitignored)
│       ├── example.txt    # Example from puzzle description
│       └── README.md      # Notes and approach
└── 2025/              # Solutions for 2025
```

## Getting Started

### Quick Start for a New Day

**Option 1: Use the helper script**
```bash
./scripts/new_day.sh 2024 1
```

**Option 2: Manual setup**
```bash
mkdir -p 2024/day01
cp template/* 2024/day01/
```

Then:
1. Copy the example input from the puzzle into `example.txt`
2. Copy your personal puzzle input into `input.txt`
3. Update the solution file with your code
4. Run and solve!

## Running Solutions

### Python
```bash
cd 2024/day01
python solution.py
```

### Other Languages
Add alternative solutions alongside the Python file:
- Rust: `solution.rs` → `rustc solution.rs && ./solution`
- Go: `solution.go` → `go run solution.go`
- TypeScript: `solution.ts` → `ts-node solution.ts` or `deno run solution.ts`

## Workflow

1. **Create day folder**: Use script or copy template
2. **Add inputs**: Copy example and personal input
3. **Solve**: Write your solution
4. **Test**: Run with example input first
5. **Submit**: Run with real input
6. **Document** (optional): Add notes in README.md
7. **Commit**: Save your work

## Multi-Language Experiments

This repo is designed for experimentation! Feel free to:
- Solve the same day in multiple languages
- Compare approaches and performance
- Learn new languages during AoC

Just add additional solution files like `solution.rs`, `solution.go`, etc. in the same day folder.

## Notes

- Personal puzzle inputs (`input.txt`) are gitignored per Advent of Code guidelines
- Example inputs from puzzle descriptions are included for testing
- Each day's README can contain approach notes, complexity analysis, and learnings
