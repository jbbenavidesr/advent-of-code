#!/bin/bash
# Usage: ./scripts/new_day.sh YEAR DAY
# Example: ./scripts/new_day.sh 2024 1

if [ $# -lt 2 ]; then
    echo "Usage: $0 YEAR DAY"
    echo "Example: $0 2024 1"
    exit 1
fi

year=$1
day=$(printf "%02d" $2)

day_dir="$year/day$day"

if [ -d "$day_dir" ]; then
    echo "Error: $day_dir already exists!"
    exit 1
fi

echo "Creating $day_dir..."
mkdir -p "$day_dir"

# Copy template files
cp template/solution.py "$day_dir/"
cp template/README.md "$day_dir/"
cp template/example.txt "$day_dir/"

# Update README and python template with actual year and day
sed -i '' "s/XX/$day/g" "$day_dir/README.md"
sed -i '' "s/YYYY/$year/g" "$day_dir/README.md"
sed -i '' "s/XX/$day/g" "$day_dir/solution.py"
sed -i '' "s/YYYY/$year/g" "$day_dir/solution.py"

# Create empty input.txt
touch "$day_dir/input.txt"

echo "Successfully created $day_dir"
echo ""
echo "Next steps:"
echo "  1. Copy example input from puzzle to $day_dir/example.txt"
echo "  2. Copy your personal input to $day_dir/input.txt"
echo "  3. Update $day_dir/solution.py with year and day number"
echo "  4. Start solving!"
