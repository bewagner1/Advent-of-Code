"""
Solution to the 2026/12/06 Advent of Code puzzle
"""

from argparse import ArgumentParser
from pprint import pprint


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    ids = {}
    with open(args.puzzle, "r") as f:
        for line in f:
            ln = line.rstrip("\n")
            head, tail = ln.split("-")
            if "," in tail:
                tail = [i for i in tail.split(",")]
            else:
                tail = [tail]
            if head in ids:
                ids[head].update([t for t in tail])
            else:
                ids[head] = set(tail)
            for t in tail:
                if t in ids:
                    ids[t].add(head)
                else:
                    ids[t] = {head}

    # coords = {"1": 47 + 30j, "2": 29 + 59j, "3": 56 + 35j}
    coords = {"1": 11 + 20j, "2": 10 + 22j, "3": 12 + 20j}

    while len(ids) > 1:
        discard = {id for id in ids if len(ids[id]) < 4}
        for d in discard:
            ids.pop(d)
        for id in ids:
            ids[id] -= discard

    (part_one,) = ids
    print(f"The ID of the light in the middle is {part_one}")


if __name__ == "__main__":
    main()
