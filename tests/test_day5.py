
from aoc2026 import Day5


def test_section_1():
    input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    solver = Day5(None)
    solver.provide_input(input)

    assert solver.section1() == "4268"


def test_section_2():
    input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    solver = Day5(None)
    solver.provide_input(input)

    assert solver.section2() == "35332647"
