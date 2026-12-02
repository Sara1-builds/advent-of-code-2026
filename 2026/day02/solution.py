"""Advent of Code 2026 - Day 2: Fulminating Farmland

Part 1: total distance the robot travels following the program as given.
Part 2: rearrange the program so each step goes as far as possible.

Usage: python solution.py [input.txt]
"""
import sys
from collections import Counter

COLORS = "roygbv"


def dist(pos, target):
    # Distance to the next waypoint of a color; same color = full cycle (6)
    return (target - pos) % 6 or 6


def part1(program):
    pos, total = 0, 0
    for c in program.strip():
        t = COLORS.index(c)
        total += dist(pos, t)
        pos = t
    return total


def part2(program):
    left = Counter(program.strip())
    pos, total = 0, 0
    while sum(left.values()):
        best = max((c for c in left if left[c] > 0),
                   key=lambda c: dist(pos, COLORS.index(c)))
        t = COLORS.index(best)
        total += dist(pos, t)
        pos = t
        left[best] -= 1
    return total


if __name__ == "__main__":
    data = open(sys.argv[1] if len(sys.argv) > 1 else "input.txt").read()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
