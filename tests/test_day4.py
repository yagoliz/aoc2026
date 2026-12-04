
from aoc2026 import Day4

TEST_INPUT = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

def test_section_1():
    solver = Day4()
    solver.provide_input(TEST_INPUT)
    assert solver.section1() == "16"


def test_section_2():
    solver = Day4()
    solver.provide_input(TEST_INPUT)
    assert solver.section1() == "16"
