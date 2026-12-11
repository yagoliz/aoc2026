
from aoc2026 import Day9

TEST_INPUT_1 = """
...#..
......
F...F.
L..7..
......
...#..
"""


TEST_INPUT_2 = """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""

def test_section_1():
    solver = Day9()

    solver.provide_input(TEST_INPUT_1)
    assert solver.section1() == "290521"

    solver.provide_input(TEST_INPUT_2)
    assert solver.section1() == "1853455"


def test_section_2():
    solver = Day9()

    solver.provide_input(TEST_INPUT_1)
    assert solver.section2() == "662985"

    solver.provide_input(TEST_INPUT_2)
    assert solver.section2() == "2663193"
