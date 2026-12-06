def embed(g):
    """Give each light (x, y) coordinates relative to a corner."""
    corners = [n for n in g if len(g[n]) == 2]
    a = corners[0]
    da = bfs(g, a)
    side = min(da[c] for c in corners if c != a)      # adjacent corner
    b = next(c for c in corners if c != a and da[c] == side)
    db = bfs(g, b)
    pos = {}
    for n in g:
        y = (da[n] + db[n] - side) // 2
        pos[n] = (da[n] - y, y)
    return pos


def part2(g, targets=None, query=2026):
    """Try all 8 rotations/reflections; keep the one that puts the
    anchor lights at their required coordinates."""
    targets = targets or {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    pos = embed(g)
    mats = [(1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1),
            (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0)]
    for a, b, c, d in mats:
        def f(p):
            return (a * p[0] + b * p[1], c * p[0] + d * p[1])
        f1 = f(pos[1])
        off = (targets[1][0] - f1[0], targets[1][1] - f1[1])

        def at(n):
            q = f(pos[n])
            return (q[0] + off[0], q[1] + off[1])

        if all(at(k) == v for k, v in targets.items()):
            return at(query)
