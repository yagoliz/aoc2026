from aoc2026 import Day1

NUMBERS = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def test_section1():
    solver = Day1()
    solver.provide_input(NUMBERS)
    assert solver.section1() == "186276"


def test_section2():
    solver = Day1()
    solver.provide_input(NUMBERS)
    assert solver.section2() == "193050"
