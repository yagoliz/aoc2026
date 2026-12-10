import heapq
from collections import deque


def bfs(s: int, g: dict) -> dict:
    d = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)

    return d


UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)


def shortest_path(graph: list[str], S: tuple[int, int], pattern: str = "S") -> int:

    q = deque()
    q.append(S)
    dist = {S: 0}

    while q:
        state = q.popleft()

        if graph[state[0]][state[1]] == pattern:
            return dist[state]

        for dx, dy in (UP, DOWN, LEFT, RIGHT):
            nxt = (state[0] + dx, state[1] + dy)

            if graph[nxt[0]][nxt[1]] != "#" and nxt not in dist:
                dist[nxt] = dist[state] + 1
                q.append(nxt)

    raise RuntimeError("Did not find target position")


def dist_to_nearest(graph: list[str], pattern: str) -> dict[tuple[int, int], int]:
    rows, cols = len(graph), len(graph[0])

    h = {}
    q = deque()
    for i in range(rows):
        for j in range(cols):
            if graph[i][j] == pattern:
                h[(i,j)] = 0
                q.append((i, j))

    while q:
        x, y = q.popleft()
        for dx, dy in (UP, DOWN, LEFT, RIGHT):
            nxt = (x + dx, y + dy)
            if graph[nxt[0]][nxt[1]] != "#" and nxt not in h:
                h[nxt] = h[(x,y)] + 1
                q.append(nxt)

    return h


def shortest_path_multi(graph: list[str], S: str, pattern="S"):
    h = dist_to_nearest(graph, pattern)  # step 1: dict {(x, y): steps}
    H = lambda s: max(h[p] for p in s)

    start = tuple(S)
    dist = {start: 0}
    pq = [(H(start), 0, start)]

    while pq:
        f, d, state = heapq.heappop(pq)
        if d > dist[state]:
            continue
        if f == d:
            return d

        for dx, dy in (UP, DOWN, LEFT, RIGHT):
            nxt = tuple(
                (x, y) if graph[x + dx][y + dy] == "#" else (x + dx, y + dy)
                for x, y in state
            )
            if nxt not in dist or d + 1 < dist[nxt]:
                dist[nxt] = d + 1
                heapq.heappush(pq, (d + 1 + H(nxt), d + 1, nxt))

    raise RuntimeError("Did not find target position")
