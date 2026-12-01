"""
Solution to the 2025/12/12 Advent of Code puzzle
"""

from argparse import ArgumentParser
from math import prod

def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    presents, regions = [], []
    with open(args.puzzle, "r") as f:
        ln = f.readline()
        while ln:
            if ":" in ln and "x" in ln:
                r = ln.split(": ")
                r[0] = [int(x) for x in r[0].split("x")]
                r[1] = [int(x) for x in r[1].split(" ")]
                regions.append(r)

            elif ":" in ln:
                ln = f.readline()
                p = []
                while ln != "\n":
                    p.append(ln.rstrip('\n'))
                    ln = f.readline()
                presents.append(p)

            ln = f.readline()

    area = lambda present: sum(sum(c == "#" for c in p) for p in present)
    impossible = lambda region: prod(region[0]) < sum(region[1][i] * area(presents[i]) for i in range(len(region[1])))
    trivial = lambda region: prod(region[0]) // sum(len(p) * len(p[0]) for p in presents)

    imp, triv, amb = 0, 0, 0
    for r in regions:
        if impossible(r):
            imp += 1
        elif trivial(r):
            triv += 1
        else:
            amb += 1

    if amb > 0:
        print(f"There are {amb} ambigous regions")
    else:
        print(f"There are {triv} valid regions")


if __name__ == "__main__":
    main()
