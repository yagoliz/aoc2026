from abc import ABC, abstractmethod
from typing import Any


class BaseSolution(ABC):
    @abstractmethod
    def __init__(self, input: str | None):
        pass

    def solve(self, day: int, section: int | None = None):
        match section:
            case None:
                print(f"Day {day} - Section 1: {self.section1()}")
                print(f"Day {day} - Section 2: {self.section2()}")
            case 1:
                print(f"Day {day} - Section 1: {self.section1()}")
            case 2:
                print(f"Day {day} - Section 2: {self.section2()}")
            case _:
                raise RuntimeError(f"Unsupported section number {section}")

    @abstractmethod
    def provide_input(self, input: Any):
        self.input = input

    @abstractmethod
    def section1(self) -> str:
        pass

    @abstractmethod
    def section2(self, **kwargs) -> str:
        pass
