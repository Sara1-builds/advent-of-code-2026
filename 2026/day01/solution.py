"""Advent of Code 2026 - Day 1: Dusty Shed

Part 1: multiply the three most common IDs.
Part 2: multiply the three least common IDs.

Usage: python solution.py [input.txt]
"""
import sys
from collections import Counter
from math import prod


def parse(path):
    with open(path) as f:
        return [int(x) for x in f.read().split()]


def part1(ids):
    return prod(i for i, _ in Counter(ids).most_common(3))


def part2(ids):
    least = sorted(Counter(ids).items(), key=lambda t: t[1])[:3]
    return prod(i for i, _ in least)


if __name__ == "__main__":
    data = parse(sys.argv[1] if len(sys.argv) > 1 else "input.txt")
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
