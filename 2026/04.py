"""
Solution to the 2026/12/04 Advent of Code puzzle
"""

from argparse import ArgumentParser
from collections import Counter
from pprint import pprint


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    part_one = 0
    with open(args.puzzle, "r") as f:
        for ln in f:
            l = ln.rstrip("\n")
            count = Counter(l)
            mi = max(sum(c != "?" for c in count), 1)
            if mi == 1:
                part_one += 1
                continue
            # Check if the minimum works

            # indices = {}
            # for c in count:
            # if c == "?":
            # continue
            # indices[c] = [l.find(c)]
            # while indices[c][-1] != -1:
            # indices[c].append(l.find(c, indices[c][-1] + 1))
            # indices[c] = indices[c][:-1]
            # pprint(indices)

    print(f"The total number of required instructions is {part_one}")


if __name__ == "__main__":
    main()
