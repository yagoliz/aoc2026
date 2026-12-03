from aoc2026 import Day3

# 1 Square
m11 = """
#...#
.....
.....
.....
#...#
"""

m12 = """
.#..#
.....
.....
.#..#
.....
"""

m1r1 = """
.#...
....#
.....
#....
...#.
"""

m1r2 = """
..#..
.....
#...#
.....
..#..
"""


# 2 Squares
m21 = """
#...#
.....
..#.#
.....
#.#.#
"""

# 5 squares
m51 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

m5r1 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

# 6 squares
m6r1 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

m6r2 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

# 30 squares
m301 = """
#####
#####
#####
#####
#####
"""

m196r1 = """
#######
#######
#######
#######
#######
#######
#######
"""


def convert_str_to_grid(input: str) -> list[list[str]]:
    return [list(chars) for chars in input.strip().split("\n")]

def test_section1():
    solver = Day3()

    solver.provide_input(convert_str_to_grid(m11))
    assert solver.section1() == "1"

    solver.provide_input(convert_str_to_grid(m12))
    assert solver.section1() == "1"

    # 2 square counts
    solver.provide_input(convert_str_to_grid(m21))
    assert solver.section1() == "2"

    # 5 square counts
    solver.provide_input(convert_str_to_grid(m51))
    assert solver.section1() == "5"

    # 30 square counts
    solver.provide_input(convert_str_to_grid(m301))
    assert solver.section1() == "30"


def test_section2():
    solver = Day3()

    solver.provide_input(convert_str_to_grid(m1r1))
    assert solver.section2() == "1"

    solver.provide_input(convert_str_to_grid(m1r2))
    assert solver.section2() == "1"

    # 5 square counts
    solver.provide_input(convert_str_to_grid(m5r1))
    assert solver.section2() == "5"

    # 6 square counts
    solver.provide_input(convert_str_to_grid(m6r1))
    assert solver.section2() == "6"

    solver.provide_input(convert_str_to_grid(m6r2))
    assert solver.section2() == "6"

    # 196 square counts (with rotation)
    solver.provide_input(convert_str_to_grid(m196r1))
    assert solver.section2() == "196"
