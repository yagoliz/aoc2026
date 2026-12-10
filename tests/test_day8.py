
from aoc2026 import Day8

TEST_INPUT = """
Seed: abcde
Password start: 60
Password length: 8
"""


def test_section_1():
    solver = Day8()
    solver.provide_input(TEST_INPUT)

    assert solver.section1() == "dceacbed"


def test_section_2():
    solver = Day8()
    solver.provide_input(TEST_INPUT)

    assert solver.section2() == "edebcaac"
