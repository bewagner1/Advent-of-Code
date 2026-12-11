"""
Solution to the 2026/12/05 Advent of Code puzzle
"""

from argparse import ArgumentParser
from itertools import product
from os import read


def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    reachable = {0}
    buttons = []
    with open(args.puzzle, "r") as f:
        buttons = [b[1:-1] for b in f.read().rstrip("\n").split(" ")]

    israwnum = lambda b: (
        "->" not in b
        and "*" not in b
        and "/" not in b
        and "oct" not in b
        and "bksp" not in b
    )
    arrow = lambda s, b: (
        reachable.add(int(b.split("->")[-1]))
        if "->" in b and b.split("->")[0] == s
        else None
    )
    for b in buttons:
        if "->" in b:
            s = "0"
            l, r = b.split("->")
            if l == s:
                reachable.add(int(r))
        elif israwnum(b):
            reachable.add(int(b))
    for b1, b2 in product(buttons, repeat=2):
        s = "0"
        if "->" in b1:
            l, r = b1.split("->")
            if l == s:
                s = r
        elif israwnum(b1):
            s = b1
        if "->" in b2:
            l, r = b2.split("->")
            for i, c in enumerate(s):
                if c == l:
                    s = s[:i] + l + s[i + 1 :]
        elif israwnum(b2):
            s += b2
        elif "*" in b2:
            s = str(int(s) * int(b2[1:]))
        elif "/" in b2:
            s = str(int(s) // int(b2[1:]))
        elif "oct" == b2:
            s = oct(int(s))[2:]
        elif "bksp" == b2:
            s = s[:-1] if len(s) > 1 else "0"
        reachable.add(int(s))
    for b1, b2, b3 in product(buttons, repeat=3):
        s = "0"
        if "->" in b1:
            l, r = b1.split("->")
            if l == s:
                s = r
        elif israwnum(b1):
            s = b1
        if "->" in b2:
            l, r = b2.split("->")
            for i, c in enumerate(s):
                if c == l:
                    s = s[:i] + l + s[i + 1 :]
        elif israwnum(b2):
            s += b2
        elif "*" in b2:
            s = str(int(s) * int(b2[1:]))
        elif "/" in b2:
            s = str(int(s) // int(b2[1:]))
        elif "oct" == b2:
            s = oct(int(s))[2:]
        elif "bksp" == b2:
            s = s[:-1] if len(s) > 1 else "0"
        if "->" in b3:
            l, r = b3.split("->")
            for i, c in enumerate(s):
                if c == l:
                    s = s[:i] + r + s[i + 1 :]
        elif israwnum(b3):
            s += b3
        elif "*" in b3:
            s = str(int(s) * int(b3[1:]))
        elif "/" in b3:
            s = str(int(s) // int(b3[1:]))
        elif "oct" == b3:
            s = oct(int(s))[2:]
        elif "bksp" == b3:
            s = s[:-1] if len(s) > 1 else "0"
        reachable.add(int(s))

    part_one = sum(reachable)
    print(
        f"The sum of every number reachable in at most 3 button presses is {part_one}"
    )


if __name__ == "__main__":
    main()
