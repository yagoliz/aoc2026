import argparse


def get_day_body(day: int) -> str:
    return f"""
from typing import Any

from .base import BaseSolution


class Day{day}(BaseSolution):
    def __init__(self, input: str):
        pass

    def provide_input(self, input: Any):
        return super().provide_input(input)

    def section1(self) -> str:
        return super().section1()

    def section2(self, **kwargs) -> str:
        return super().section2()
"""

def get_day_test_body(day: int) -> str:
    return f"""
from aoc2026 import Day{day}


def test_section_1():
    pass


def test_section_2():
    pass

"""


def main(day: int):
    program_str = get_day_body(day)
    with open(f"./aoc2026/solutions/day{day}.py", "w") as file:
        file.write(program_str)

    program_test_str = get_day_test_body(day)
    with open(f"./tests/test_day{day}.py", "w") as file:
        file.write(program_test_str)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="Generator 2026", description="Solution scaffolding generator"
    )
    parser.add_argument("-d", "--day", default=None, type=int, required=True)
    args = parser.parse_args()
    main(args.day)
