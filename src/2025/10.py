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
        part_one, part_two = 0, 0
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
            v1, v2 = np.asarray(lights), np.asarray(joltages)
            c = np.concatenate([np.ones(n), np.zeros(m)])
            A = np.hstack([M, -2.0 * np.eye(m)])

            constraints1 = LinearConstraint(A, lb=v1, ub=v1)
            constraints2 = LinearConstraint(M, lb=v2, ub=v2)
            k = M.sum(axis = 1) // 2
            bounds1 = Bounds(lb = np.zeros(n + m), ub = np.concatenate([np.ones(n), k]))
            bounds2 = Bounds(lb=np.zeros(n))

            res1 = milp(c, constraints=constraints1, integrality=np.ones(n + m), bounds=bounds1)
            part_one += np.round(res1.x[:n]).astype(int).sum()
            res2 = milp(c[:n], constraints=constraints2, integrality=np.ones(n), bounds=bounds2)
            part_two += np.round(res2.x).astype(int).sum()

        print(f"The fewest number of button presses is {part_one}")
        print(f"The fewest number of button presses is {part_two}")

    return

if __name__ == "__main__":
    main()
