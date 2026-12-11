import sys

from ..io.read_input import read_as_str_list
from ..utils.circuits import *
from .base import BaseSolution


class Day9(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_str_list(input)

    def provide_input(self, input: str):
        self.input = input.strip().splitlines()

    def section1(self) -> str:
        grid = [list(line) for line in self.input]
        propagate(grid, dots(grid))
        return str(score(grid))

    def section2(self, **kwargs) -> str:
        sys.setrecursionlimit(100_000)
        grid = [list(line) for line in self.input]
        total = sum(ch != "#" for row in grid for ch in row)
        if not propagate(grid, dots(grid)):
            raise ValueError("contradiction in input")
        solved = solve_loop(grid, total)
        if solved is None:
            raise ValueError("no single-loop solution")
        return str(score(solved))
