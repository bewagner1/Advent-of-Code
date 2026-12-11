"""
Solution to the 2026/12/11 Advent of Code puzzle
"""

from argparse import ArgumentParser


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    part_one = 450
    with open(args.puzzle, "r") as f:
        for ln in f:
            l = ln.rstrip("\n").split(" = ")[-1]
            condition = True
            if "if" in l:
                n = int(l.split(" ")[-1])
                condition = (
                    part_one > n if ">" in l else part_one < n if "<" in l else False
                )
            if condition:
                terms = l.split(" ")
                plus = terms[1] == "+"
                left = "a" in terms[0]
                delta = int(terms[2] if left else terms[0])
                part_one = (part_one if left else delta) + (
                    delta if left else part_one
                ) * (-1) ** (not plus)

    # Work backwards, bifurcating on condtions for part 2
    part_two = {2026}
    rev = reversed(list(open(args.puzzle, "r")))
    for line in rev:
        l = line.rstrip().split(" = ")[-1]
        has_condition = "if" in l
        temp = set()
        terms = l.split(" ")
        plus = terms[1] == "+"
        left = "a" in terms[0]
        for v in part_two:
            if has_condition:
                temp.add(v)
            delta = int(terms[2] if left else terms[0])
            if left:
                temp.add(v + delta * (-1) ** plus)
            else:
                temp.add((v - delta) * (-1) ** (not plus))
        part_two = temp

    print(f"The logistics software reports location ID of {part_one}")
    print(f"{len(part_two)} location IDs produce item number 2026")


if __name__ == "__main__":
    main()
