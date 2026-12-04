"""Advent of Code 2026, Day 4: Perilous Pier.

Usage: python solve.py input.txt
"""
import sys


def min_period(s: str) -> int:
    """Smallest p such that the known characters of s are consistent
    with a pattern of length p repeated across the whole string.

    Position i uses instruction i % p, so every residue class mod p
    may contain at most one distinct known color ('?' matches anything).
    """
    n = len(s)
    for p in range(1, n + 1):
        seen = {}
        for i, c in enumerate(s):
            if c == "?":
                continue
            if seen.setdefault(i % p, c) != c:
                break
        else:
            return p
    return max(n, 1)


def part1(lines):
    return sum(min_period(line) for line in lines)


def part2(lines):
    return min_period("".join(lines))


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        lines = [line.strip() for line in f if line.strip()]
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
