from aoc2026 import Day2


def test_section1():
    solver = Day2()
    solver.provide_input("roygbv")
    assert solver.section1() == "11"

    solver.provide_input("vbgyor")
    assert solver.section1() == "30"

    solver.provide_input("vvvvvv")
    assert solver.section1() == "35"


def test_section2():
    solver = Day2()
    solver.provide_input("vrvbvg")
    assert solver.section2() == "33"

    solver.provide_input("groovyyoyo")
    assert solver.section2() == "55"

    solver.provide_input("roygbvroygbvroygbv")
    assert solver.section2() == "103"
