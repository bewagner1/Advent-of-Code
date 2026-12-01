"""
Solution to the 2026/12/01 Advent of Code puzzle
"""

from argparse import ArgumentParser
from collections import Counter
from heapq import nlargest

def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    f = open(args.puzzle, "r")
    ids = [int(id) for id in f.read().rstrip('\n').split('\n')]
    f.close()

    count = Counter(ids)

    part_one = 1
    for id, freq in nlargest(3, count.items(), key=lambda item: item[-1]):
        part_one *= id
    print(f"The product of the three most frequent IDs is {part_one}")
    


if __name__ == "__main__":
    main()
