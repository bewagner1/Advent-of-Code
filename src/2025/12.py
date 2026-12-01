"""
Solution to the 2025/12/12 Advent of Code puzzle
"""

from argparse import ArgumentParser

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



if __name__ == "__main__":
    main()
