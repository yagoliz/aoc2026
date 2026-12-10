from fractions import Fraction

from ..io.read_input import read_as_str_list
from ..utils.linalg import solve_determined
from .base import BaseSolution


class Day7(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            lines = read_as_str_list(input)
            self.parse_positions(lines)

    def parse_positions(self, lines: list[str]):
        cols: dict[str, int] = {}
        def col(name: str) -> int:
            return cols.setdefault(
                name, len(cols)
            )

        rows = []
        for line in lines:
            parts = line.split()
            if not parts:
                continue  # the test string has blank lines

            if parts[2] == "at":
                x, y = map(int, parts[3].split(","))
                terms = [(parts[0], 1)]
            elif parts[2] == "between":
                x, y = 0, 0
                terms = [(parts[0], 2), (parts[3], -1), (parts[5], -1)]
            else:  # Y is -2,+8 from X
                x, y = map(int, parts[2].split(","))
                terms = [(parts[0], 1), (parts[4], -1)]

            coeffs: dict[int, Fraction] = {}
            for name, value in terms:
                c = col(name)
                coeffs[c] = coeffs.get(c, 0) + Fraction(value)
            coeffs = {c: v for c, v in coeffs.items() if v != 0}

            rows.append([coeffs, Fraction(x), Fraction(y)])

        solved = solve_determined(rows, len(cols))
        names = {i: name for name, i in cols.items()}  # column index -> name
        self.positions = {names[c]: xy for c, xy in solved.items()}

    def provide_input(self, input: str):
        lines = input.strip().splitlines()
        self.parse_positions(lines)

    def section1(self) -> str:
        return f"{self.positions['SHOVEL'][0]},{self.positions['SHOVEL'][1]}"

    def section2(self, **kwargs) -> str:
        return f"{self.positions['X'][0]},{self.positions['X'][1]}"
