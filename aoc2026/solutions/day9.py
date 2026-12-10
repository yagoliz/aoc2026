from ..io.read_input import read_as_str_list
from .base import BaseSolution


class Day9(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_str_list(input)

    def provide_input(self, input: str):
        self.input = input.strip().splitlines()

    def section1(self) -> str:
        return super().section1()

    def section2(self, **kwargs) -> str:
        return super().section2()
