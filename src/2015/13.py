"""
Solution to the 2015/12/13 Advent of Code puzzle
"""

from argparse import ArgumentParser

import numpy as np


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    map = {}
    conv = lambda c: (-1 if c.split(" ")[0] == "lose" else 1) * int(c.split(" ")[1])
    with open(args.puzzle, "r") as f:
        for ln in f:
            name, rest = ln.rstrip("\n").rstrip(".").split(" would ")
            change, other = rest.split(" happiness units by sitting next to ")
            if name in map:
                map[name][other] = conv(change)
            else:
                map[name] = {other: conv(change)}

    mat = np.zeros((len(map), len(map)), dtype=np.int64)
    people = list(map)
    for i, p in enumerate(people):
        for o in map[p]:
            j = people.index(o)
            mat[i, j] = map[p][o]
    for i in range(len(mat)):
        mat[i, i] = np.iinfo(np.int64).min

    part_one = sum(
        mat[i, j]
        for i in range(len(mat))
        for j in mat[i, :].argsort(descending=True)[:2]
    )
    print(f"The total change in happiness is {part_one}")


if __name__ == "__main__":
    main()
