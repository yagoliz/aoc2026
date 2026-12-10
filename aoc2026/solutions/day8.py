from math import isqrt

from ..io.read_input import read_as_str_list
from .base import BaseSolution


class Day8(BaseSolution):
    def __init__(self, input: str | None = None):

        if input is not None:
            lines = read_as_str_list(input)
            self.parse_lines(lines)

    def provide_input(self, input: str):
        self.parse_lines(input.strip().splitlines())

    def parse_lines(self, lines: list[str]):
        for line in lines:
            parts = line.split(":")
            if parts[0] == "Seed":
                self.seed = parts[1].strip()
            elif parts[0] == "Password start":
                self.start = int(parts[1])
            else:
                self.length = int(parts[1])

    def section1(self) -> str:
        min_length = self.start + self.length
        password_str = self.seed

        i = 0
        while len(password_str) <= min_length:
            chunk = password_str[i : 2 * i + 1]
            password_str += chunk[::-1]
            i += 1

        return password_str[self.start - 1 : self.start - 1 + self.length]

    def section2(self, **kwargs) -> str:
        offset = kwargs.get("offset", 100_000_000_000_000)

        L = len(self.seed)

        password_str = ""
        for i in range(self.start + offset, self.start + offset + self.length):
            p = i
            while p > L:
                a = 1
                b = -1
                c = -2 * (p - L - 1)

                N = (-b + isqrt(b**2 - 4 * a * c)) // 2
                s = p - L - N * (N - 1) // 2

                p = 2 * N - s

            password_str += self.seed[p - 1]

        assert len(password_str) == self.length
        return password_str
