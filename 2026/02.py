"""
Solution to the 2026/12/02 Advent of Code puzzle
"""

from argparse import ArgumentParser
from collections import Counter


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    map = {
        "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
        "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
        "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
        "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
        "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }

    part_one = 0
    with open(args.puzzle, "r") as f:
        curr, instruction = "r", None
        while True:
            instruction = f.read(1)
            if instruction == "\n":
                continue
            if not instruction:
                break
            part_one += map[curr][instruction]
            curr = instruction

    instructions = None
    with open(args.puzzle, "r") as f:
        instructions = f.read().strip("\n")

    count = Counter(instructions)
    colors = list(map)
    start = colors.index("r")
    sweep = [colors[(start - i) % len(colors)] for i in range(len(colors))]

    part_two = 0
    curr = "r"
    for c in sweep:
        for _ in range(count[c]):
            part_two += map[curr][c]
            curr = c

    print(f"The robot travels a total distance of {part_one}")
    print(f"The robot can travel a maximum distance of {part_two}")


if __name__ == "__main__":
    main()
