from collections import defaultdict
from itertools import product

from ..io.read_input import read_as_str_list
from ..utils.bfs import bfs
from .base import BaseSolution

INF = 1_000_000_000


class Day6(BaseSolution):
    def __init__(self, input: str | None = None):
        self.default_targets = {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }

        if input is not None:
            connections = read_as_str_list(input)
            self.build_graph(connections)

    def build_graph(self, connections: list[str]):
        g = defaultdict(set)
        for connection in connections:
            a, rest = connection.split("-")
            for b in rest.split(","):
                g[int(a)].add(int(b))
                g[int(b)].add(int(a))

        self.input = g

    def provide_input(self, input: str):
        self.build_graph(input.strip().split("\n"))

    def section1(self) -> str:
        n = round(len(self.input) ** 0.5)
        corners = [v for v in self.input if len(self.input[v]) == 2]
        dists = [bfs(c, self.input) for c in corners]

        return str(next(v for v in self.input if all(d[v] == n - 1 for d in dists)))

    def section2(self, **kwargs) -> str:
        query = kwargs.get("query", 2026)
        targets = kwargs.get("targets", self.default_targets)
        n = round(len(self.input) ** 0.5)
        corners = [v for v in self.input if len(self.input[v]) == 2]
        A = corners[0]
        dA = bfs(A, self.input)
        B = next(c for c in corners if dA[c] == n - 1)  # corner on the same edge as A
        dB = bfs(B, self.input)

        # A is (0,0), B is (n-1,0): dA = x+y, dB = (n-1-x)+y
        pos = {
            v: ((dA[v] - dB[v] + n - 1) // 2, (dA[v] + dB[v] - n + 1) // 2)
            for v in self.input
        }

        for swap, sx, sy in product([0, 1], [1, -1], [1, -1]):

            def T(p):
                x, y = (p[1], p[0]) if swap else p
                return (sx * x, sy * y)

            t1 = T(pos[1])
            off = (targets[1][0] - t1[0], targets[1][1] - t1[1])
            place = lambda v: (T(pos[v])[0] + off[0], T(pos[v])[1] + off[1])
            if all(place(i) == targets[i] for i in (1, 2, 3)):
                x, y = place(query)
                return f"{x},{y}"

        raise ValueError("No orientation matches targets")
