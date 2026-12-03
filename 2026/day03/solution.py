"""Advent of Code 2026 - Day 3: Foggy Forest

Part 1: count squares whose four corners are trees (grid-aligned only).
Part 2: count squares at any rotation.

Usage: python solution.py [input.txt]
"""
import sys


def count_squares(lines, rotated):
    lines = [l for l in lines if l]
    trees = {(r, c) for r, row in enumerate(lines)
             for c, ch in enumerate(row) if ch == "#"}
    n = max(len(lines), max(len(l) for l in lines))
    total = 0
    for r, c in trees:
        # Edge vector (a, b) with a >= 1, b >= 0 counts each square once.
        # Its 90-degree rotation is (-b, a). Part 1 only allows b == 0.
        for a in range(1, n):
            for b in range(0, n if rotated else 1):
                if ((r + a, c + b) in trees
                        and (r - b, c + a) in trees
                        and (r + a - b, c + a + b) in trees):
                    total += 1
    return total


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    grid = open(path).read().split()
    print("Part 1:", count_squares(grid, rotated=False))
    print("Part 2:", count_squares(grid, rotated=True))
