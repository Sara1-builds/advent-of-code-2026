"""Advent of Code 2026, Day 8: Word Pass.
"""
import sys
from math import isqrt

OFFSET = 100_000_000_000_000


def char_at(seed: str, p: int) -> str:
    """Letter at 1-based position p of the infinitely extended string.

    After step n the length is len(seed) + n(n+1)/2, and the k-th letter
    appended by step n copies the letter at position 2n - k, so we can walk
    p back down into the seed without building the string.
    """
    m = len(seed)
    while p > m:
        n = (isqrt(8 * (p - m) + 1) - 1) // 2
        while m + n * (n + 1) // 2 < p:
            n += 1
        while n > 1 and m + (n - 1) * n // 2 >= p:
            n -= 1
        k = p - (m + (n - 1) * n // 2)  # 1..n
        p = 2 * n - k
    return seed[p - 1]


def password(seed: str, start: int, length: int) -> str:
    return "".join(char_at(seed, start + i) for i in range(length))


if __name__ == "__main__":
    seed, start, length = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print("Part 1:", password(seed, start, length))
    print("Part 2:", password(seed, start + OFFSET, length))
