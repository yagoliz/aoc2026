from itertools import combinations

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS = (U, D, L, R)
OPPOSITE = {U: D, D: U, L: R, R: L}

SHAPES = {
    "|": frozenset({U, D}),
    "-": frozenset({L, R}),
    "F": frozenset({D, R}),
    "7": frozenset({D, L}),
    "L": frozenset({U, R}),
    "J": frozenset({U, L}),
}
BY_EDGES = {edges: ch for ch, edges in SHAPES.items()}
BASE = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def edge_info(grid, r, c):
    """For a '.' tile: (edges forced on, edges still possible)."""
    rows, cols = len(grid), len(grid[0])
    on, possible = set(), set()
    for d in DIRS:
        nr, nc = r + d[0], c + d[1]
        if not (0 <= nr < rows and 0 <= nc < cols):
            continue
        n = grid[nr][nc]
        if n == "#":
            continue
        if n == ".":
            possible.add(d)
        elif OPPOSITE[d] in SHAPES[n]:
            on.add(d)
            possible.add(d)
    return on, possible


def propagate(grid, queue):
    """Fill every forced tile. Returns False on contradiction."""
    rows, cols = len(grid), len(grid[0])
    while queue:
        r, c = queue.pop()
        if grid[r][c] != ".":
            continue
        on, possible = edge_info(grid, r, c)
        if len(on) > 2 or len(possible) < 2:
            return False
        if len(on) == 2:
            edges = on
        elif len(possible) == 2:
            edges = possible
        else:
            continue
        grid[r][c] = BY_EDGES[frozenset(edges)]
        for d in DIRS:
            nr, nc = r + d[0], c + d[1]
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == ".":
                queue.append((nr, nc))
    return True


def dots(grid):
    return [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "."
    ]


def no_small_loops(grid, total):
    """A closed loop is only allowed if it covers every trace tile."""
    parent, size = {}, {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] in SHAPES:
                parent[(r, c)] = (r, c)
                size[(r, c)] = 1
    for (r, c) in list(parent):
        for d in (D, R):  # each edge counted once
            if d not in SHAPES[grid[r][c]]:
                continue
            n = (r + d[0], c + d[1])
            if n not in parent:
                continue
            a, b = find((r, c)), find(n)
            if a == b:
                if size[a] != total:
                    return False
            else:
                parent[a] = b
                size[b] += size[a]
    return True


def solve_loop(grid, total):
    if not no_small_loops(grid, total):
        return None
    todo = dots(grid)
    if not todo:
        return grid
    r, c = todo[0]
    on, possible = edge_info(grid, r, c)
    for pair in combinations(possible, 2):
        if not on <= set(pair):
            continue
        g = [row[:] for row in grid]
        g[r][c] = BY_EDGES[frozenset(pair)]
        queue = [
            (r + d[0], c + d[1])
            for d in DIRS
            if 0 <= r + d[0] < len(g) and 0 <= c + d[1] < len(g[0])
        ]
        if propagate(g, queue):
            result = solve_loop(g, total)
            if result is not None:
                return result
    return None


def score(grid):
    return sum(
        BASE[ch] * (1 + r + 1000 * c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch in BASE
    )
