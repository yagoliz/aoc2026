from ..io.read_input import read_as_blocks
from ..utils.bfs import shortest_path, shortest_path_multi
from .base import BaseSolution


class Day10(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_blocks(input)

    def provide_input(self, input: str):
        self.input = {
            i: puzzle.split("\n")
            for i, puzzle in enumerate(input.strip().split("\n\n"))
        }

    def section1(self) -> str:

        multiplied_dists = 1
        for puzzle in self.input.values():
            rows, cols = len(puzzle), len(puzzle[0])

            all_dists = 0
            for i in range(rows):
                for j in range(cols):
                    if puzzle[i][j] == "@":
                        all_dists += shortest_path(puzzle, (i,j))

            multiplied_dists *= all_dists

        return str(multiplied_dists)

    def section2(self, **kwargs) -> str:
        multiplied_dists = 1
        for puzzle in self.input.values():
            rows, cols = len(puzzle), len(puzzle[0])

            visited = [[-1 for _ in range(cols)] for _ in range(rows)]
            S = []
            for i in range(rows):
                for j in range(cols):
                    if puzzle[i][j] == "@":
                        visited[i][j] = 0
                        S.append((i,j))
                    elif puzzle[i][j] == "#":
                        visited[i][j] = 0

            multiplied_dists *= shortest_path_multi(puzzle, S)

        return str(multiplied_dists)
