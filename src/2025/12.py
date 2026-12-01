"""
Solution to the 2025/12/12 Advent of Code puzzle
"""

from argparse import ArgumentParser

def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    with open(args.puzzle, "r") as f:
        pass


if __name__ == "__main__":
    main()
