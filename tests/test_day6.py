from aoc2026 import Day6

GRID = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_section_1():
    solver = Day6()
    solver.provide_input(GRID)

    assert solver.section1() == "6"


def test_section_2():
    solver = Day6()
    solver.provide_input(GRID)
    assert (
        solver.section2(query=7, targets={1: (11, 20), 2: (10, 22), 3: (12, 20)})
        == "12,22"
    )
