"""Advent of Code 2026, Day 9: Peaceful Parlor.
"""
import sys
import threading
from collections import deque

SHAPES = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
SHAPE_OF = {frozenset(v): k for k, v in SHAPES.items()}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPP = {"U": "D", "D": "U", "L": "R", "R": "L"}


def part1(grid):
    """Constraint propagation: drop any candidate shape that would connect
    to a wall/obstruction/non-matching neighbour, or leave a neighbour's
    connection unmatched. Sum print time of every tile that is determined."""
    cand = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch != "#":
                cand[(r, c)] = set(SHAPES) if ch == "." else {ch}

    def conn(s, d):
        return d in SHAPES[s]

    changed = True
    while changed:
        changed = False
        for (r, c), cs in cand.items():
            keep = set()
            for s in cs:
                ok = True
                for d, (dr, dc) in DIRS.items():
                    nb = cand.get((r + dr, c + dc))  # None = wall / '#'
                    if conn(s, d):
                        if nb is None or not any(conn(t, OPP[d]) for t in nb):
                            ok = False
                            break
                    elif nb is not None and not any(not conn(t, OPP[d]) for t in nb):
                        ok = False
                        break
                if ok:
                    keep.add(s)
            if keep != cs:
                cand[(r, c)] = keep
                changed = True
    return sum(COST[next(iter(cs))] * (1 + r + 1000 * c)
               for (r, c), cs in cand.items() if len(cs) == 1)


def part2(grid):
    """Every non-'#' tile must lie on ONE closed loop (Hamiltonian cycle).
    Edge-based propagation + search, rejecting premature sub-loops."""
    H, W = len(grid), len(grid[0])
    cid = {}
    for r in range(H):
        for c in range(W):
            if grid[r][c] != "#":
                cid[(r, c)] = len(cid)
    N = len(cid)
    cells = [None] * N
    for k, v in cid.items():
        cells[v] = k
    edges, adj = [], [[] for _ in range(N)]
    for (r, c), i in cid.items():
        for d, (dr, dc) in (("R", (0, 1)), ("D", (1, 0))):
            j = cid.get((r + dr, c + dc))
            if j is not None:
                e = len(edges)
                edges.append((i, j))
                adj[i].append((e, j, d))
                adj[j].append((e, i, "L" if d == "R" else "U"))
    state = [0] * len(edges)          # 0 unknown, 1 on, -1 off
    other = list(range(N))            # other end of the path at each endpoint
    on_count = [0]
    trail, queue = [], deque()

    def set_edge(e, val):
        if state[e] == val:
            return True
        if state[e] != 0:
            return False
        a, b = edges[e]
        if val == 1:
            oa, ob = other[a], other[b]
            if oa == b:               # would close a loop
                if on_count[0] + 1 != N:
                    return False
            else:
                trail.append(("o", oa, other[oa]))
                trail.append(("o", ob, other[ob]))
                other[oa], other[ob] = ob, oa
            on_count[0] += 1
        state[e] = val
        trail.append(("s", e, val))
        queue.extend((a, b))
        if val == 1:
            queue.extend((other[a], other[b]))
        return True

    def undo(to):
        while len(trail) > to:
            t = trail.pop()
            if t[0] == "s":
                state[t[1]] = 0
                if t[2] == 1:
                    on_count[0] -= 1
            else:
                other[t[1]] = t[2]

    def propagate():
        while queue:
            x = queue.popleft()
            on, unk = 0, []
            for e, j, d in adj[x]:
                if state[e] == 1:
                    on += 1
                elif state[e] == 0:
                    unk.append(e)
            if on > 2 or on + len(unk) < 2:
                queue.clear()
                return False
            if on == 2 or on + len(unk) == 2:
                val = -1 if on == 2 else 1
                for e in unk:
                    if not set_edge(e, val):
                        queue.clear()
                        return False
            elif on == 1:             # forbid premature loops
                for e in unk:
                    a, b = edges[e]
                    if (other[a] == b and other[b] == a
                            and on_count[0] + 1 < N and state[e] == 0):
                        if not set_edge(e, -1):
                            queue.clear()
                            return False
        return True

    for (r, c), i in cid.items():     # tiles that are already known
        ch = grid[r][c]
        if ch in SHAPES:
            for e, j, d in adj[i]:
                if not set_edge(e, 1 if d in SHAPES[ch] else -1):
                    return None
    queue.extend(range(N))
    if not propagate():
        return None

    def pick():
        best, bk = None, 9
        for x in range(N):
            on, unk = 0, []
            for e, j, d in adj[x]:
                if state[e] == 1:
                    on += 1
                elif state[e] == 0:
                    unk.append(e)
            if on < 2 and unk:
                if on == 1 and len(unk) < bk:
                    best, bk = unk[0], len(unk)
                elif best is None:
                    best = unk[0]
        return best

    def dfs():
        e = pick()
        if e is None:
            return on_count[0] == N
        for val in (1, -1):
            t = len(trail)
            if set_edge(e, val) and propagate() and dfs():
                return True
            queue.clear()
            undo(t)
        return False

    if not dfs():
        return None
    total = 0
    for i, (r, c) in enumerate(cells):
        ds = frozenset(d for e, j, d in adj[i] if state[e] == 1)
        total += COST[SHAPE_OF[ds]] * (1 + r + 1000 * c)
    return total


def main():
    with open(sys.argv[1]) as f:
        grid = [line.rstrip("\n") for line in f if line.strip()]
    print("Part 1:", part1(grid))
    print("Part 2:", part2(grid))


if __name__ == "__main__":
    sys.setrecursionlimit(1_000_000)
    threading.stack_size(512 * 1024 * 1024)  # the search recurses deeply
    t = threading.Thread(target=main)
    t.start()
    t.join()
