"""
Solution to the 2026/12/07 Advent of Code puzzle
"""

from argparse import ArgumentParser


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    file = open(args.puzzle, "r")
    f = file.readlines()
    file.close()

    map = {}
    while "SHOVEL" not in map:
        for line in f:
            l = line.rstrip().split(" is ")
            k, v = l[0], l[1]
            if k in map:
                continue
            if "at" in v:
                map[k] = [int(c) for c in v.split(" ")[-1].split(",")]
            elif "from" in v:
                v = v.split(" from ")
                delta = [int(c) for c in v[0].split(",")]
                other = v[1]
                if other in map:
                    map[k] = [map[other][0] + delta[0], map[other][1] + delta[1]]
            elif "between" in v:
                v = v.split(" ")
                l, r = v[-3], v[-1]
                if l in map and r in map:
                    map[k] = [
                        (map[l][0] + map[r][0]) // 2,
                        (map[l][1] + map[r][1]) // 2,
                    ]

    print(f"SHOVEL is at {map['SHOVEL']}")


if __name__ == "__main__":
    main()
