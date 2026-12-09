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
