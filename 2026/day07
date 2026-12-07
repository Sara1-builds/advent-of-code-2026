"""Advent of Code 2026, Day 7: Lava Flows.
"""
import re
import sys
from fractions import Fraction


def parse(text):
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            rules.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            rules.append(("off", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            rules.append(("mid", m[1], m[2], m[3]))
    return rules


def solve_axis(rules, axis, targets):
    """Each rule is a linear equation in one coordinate; solve by
    Gaussian elimination and report only uniquely determined values."""
    names = {}

    def idx(n):
        return names.setdefault(n, len(names))

    eqs = []
    for r in rules:
        if r[0] == "at":
            eqs.append(({idx(r[1]): 1}, r[2 + axis]))
        elif r[0] == "off":
            _, y, dx, dy, x = r
            e = {}
            e[idx(y)] = e.get(idx(y), 0) + 1
            e[idx(x)] = e.get(idx(x), 0) - 1
            eqs.append((e, (dx, dy)[axis]))
        else:
            _, z, a, b = r
            e = {}
            for n, c in ((z, 2), (a, -1), (b, -1)):
                e[idx(n)] = e.get(idx(n), 0) + c
            eqs.append((e, 0))

    n = len(names)
    piv = {}
    for e, c in eqs:
        row = [Fraction(0)] * (n + 1)
        for k, v in e.items():
            row[k] = Fraction(v)
        row[n] = Fraction(c)
        for col in range(n):
            if row[col] != 0 and col in piv:
                f = row[col]
                row = [a - f * b for a, b in zip(row, piv[col])]
        nz = [c2 for c2 in range(n) if row[c2] != 0]
        if not nz:
            continue
        p = nz[0]
        f = row[p]
        row = [a / f for a in row]
        for k, pr in piv.items():
            if pr[p] != 0:
                g = pr[p]
                piv[k] = [a - g * b for a, b in zip(pr, row)]
        piv[p] = row

    out = {}
    for t in targets:
        i = names.get(t)
        if i in piv and all(piv[i][c] == 0 for c in range(n) if c != i):
            out[t] = int(piv[i][n])
        else:
            out[t] = None
    return out


def locate(rules, name):
    xs = solve_axis(rules, 0, [name])[name]
    ys = solve_axis(rules, 1, [name])[name]
    return xs, ys


if __name__ == "__main__":
    rules = parse(open(sys.argv[1]).read())
    print("Part 1: %d,%d" % locate(rules, "SHOVEL"))
    print("Part 2: %d,%d" % locate(rules, "X"))
