from aoc2026 import Day7

TEST_STRING = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def test_section_1():
    solver = Day7()
    solver.provide_input(TEST_STRING)

    assert solver.section1() == "10185,13797"


def test_section_2():
    pass
