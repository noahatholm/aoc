#!/bin/bash

YEAR=$1
DAY=$2
DIR="$YEAR/day$DAY"
PY_FILE="$DIR/day$DAY.py"
TXT_FILE="$DIR/day$DAY.txt"

if [ -z "$YEAR" ] || [ -z "$DAY" ]; then
    echo "Usage: $0 <year> <day>"
    exit 1
fi

mkdir -p "$DIR"
echo "Created directory: $DIR"

if [ ! -f "$PY_FILE" ]; then
    cat << EOF > "$PY_FILE"
def readfile(filename: str = "day$DAY.txt"):
    with open(filename) as f:
        return f.read().splitlines()


def task1(data):
    pass


def task2(data):
    pass


def main():
    data = readfile("day$DAY.txt")
    print("Task 1:", task1(data))
    print("Task 2:", task2(data))


if __name__ == "__main__":
    main()
EOF
    echo "Created: $PY_FILE"
else
    echo "Skipped: $PY_FILE already exists"
fi

touch "$TXT_FILE"
echo "Created: $TXT_FILE"