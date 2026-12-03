from collections import OrderedDict
from itertools import combinations

from ..tools.read_input import read_as_grid
from .base import BaseSolution


class Day3(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is None:
            pass
        else:
            grid = read_as_grid(input)
            rows, cols = len(grid), len(grid[0])

            tree: OrderedDict[tuple[int, int], bool] = OrderedDict()
            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] == "#":
                        tree[(i, j)] = True

            self.input = tree

    def provide_input(self, input: list[list[str]]):
        rows, cols = len(input), len(input[0])

        tree: OrderedDict[tuple[int, int], bool] = OrderedDict()
        for i in range(rows):
            for j in range(cols):
                if input[i][j] == "#":
                    tree[(i, j)] = True

        self.input = tree

    def section1(self) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        num_squares = 0
        all_trees = self.input.keys()

        for pair1, pair2 in combinations(all_trees, 2):
            x, y = pair1[0], pair1[1]
            dx, dy = pair2[0] - pair1[0], pair2[1] - pair1[1]

            if (
                dx == 0
                and dy > 0
                and self.input.get((x + dy, y), False)
                and self.input.get((x + dy, y + dy), False)
            ):
                num_squares += 1

        return str(num_squares)

    def section2(self) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        num_squares = 0
        all_trees = self.input.keys()

        for pair1, pair2 in combinations(all_trees, 2):
            x, y = pair1[0], pair1[1]
            dx, dy = pair2[0] - pair1[0], pair2[1] - pair1[1]

            if (
                dx >= 0
                and dy > 0
                and self.input.get((x + dy, y - dx), False)
                and self.input.get((x + dx + dy, y + dy - dx), False)
            ):
                num_squares += 1

        return str(num_squares)
