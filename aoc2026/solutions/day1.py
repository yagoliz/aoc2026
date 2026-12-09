import math

from ..io.read_input import read_as_int_list
from .base import BaseSolution


class Day1(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_int_list(input)

    def provide_input(self, input: list[int]):
        self.input = input

    def section1(self) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        id_list = {}
        for number in self.input:
            id_list[number] = id_list.get(number, 0) + 1

        top3 = [
            x[0] for x in sorted(id_list.items(), key=lambda x: x[1], reverse=True)
        ][0:3]
        return str(math.prod(top3))

    def section2(self, **kwargs) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        id_list = {}
        for number in self.input:
            id_list[number] = id_list.get(number, 0) + 1

        bottom3 = [x[0] for x in sorted(id_list.items(), key=lambda x: x[1])][0:3]
        return str(math.prod(bottom3))
