"""
Solution to the 2025/12/10 Advent of Code puzzle
"""

from argparse import ArgumentParser
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

def main():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=str, help="Path to puzzle")
    args = parser.parse_args()

    with open(args.puzzle, "r") as f:
        part_one = 0
        for ln in f:
            parts = ln.rstrip('\n').split(' ')
            lights = [0 if p == '.' else 1 for p in parts[0][1:-1]]
            buttons = [[int(p) for p in pa[1:-1].split(',')] for pa in parts[1:-1]]
            joltages = [int(p) for p in parts[-1][1:-1].split(',')]

            m, n = len(lights), len(buttons)
            if np.array_equal(lights, np.zeros(m)):
                continue
            M = np.zeros((m, n))
            for i in range(n):
                M[buttons[i], i] = 1
            v = np.asarray(lights)
            c = np.concatenate([np.ones(n), np.zeros(m)])
            A = np.hstack([M, -2.0 * np.eye(m)])

            constraints = LinearConstraint(A, lb = v, ub = v)
            k = M.sum(axis = 1) // 2
            bounds = Bounds(lb = np.zeros(n + m), ub = np.concatenate([np.ones(n), k]))

            res = milp(c, constraints = constraints, integrality = np.ones(n + m), bounds = bounds)
            part_one += np.round(res.x[:n]).astype(int).sum()

        print(f"The fewest number of button presses is {part_one}")

    return

if __name__ == "__main__":
    main()
