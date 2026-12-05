"""Advent of Code 2026, Day 5: Rhythmic Factory.

Usage: python solve.py input.txt
"""
import re
import sys


def press(v: int, b: str) -> int:
    """Apply one microwave button to the displayed value."""
    s = str(v)
    if b == "oct":
        return int(format(v, "o"))
    if b == "bksp":
        return int(s[:-1]) if len(s) > 1 else 0
    if "->" in b:
        a, c = b.split("->")
        return int(s.replace(a, c))
    if b[0] == "*":
        return v * int(b[1:])
    if b[0] == "/":
        return v // int(b[1:])
    return int(b) if v == 0 else int(s + b)  # append digit(s)


def parse(text: str):
    return re.findall(r"\[([^\]]+)\]", text)


def part1(buttons, presses=3):
    """Sum of distinct values reachable in at most `presses` presses."""
    reach = {0}
    frontier = {0}
    for _ in range(presses):
        frontier = {press(v, b) for v in frontier for b in buttons}
        reach |= frontier
    return sum(reach)


def part2(buttons, limit=9999):
    """Sum of distinct values reachable in any number of presses.

    The screen shows at most four digits; a press that would exceed
    that does nothing.
    """
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for b in buttons:
            w = press(v, b)
            if w > limit:
                continue  # button does nothing
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return sum(seen)


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        buttons = parse(f.read())
    print("Part 1:", part1(buttons))
    print("Part 2:", part2(buttons))
