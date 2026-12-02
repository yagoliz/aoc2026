import argparse

from aoc2026 import PROBLEM_SET


def solve_all():
    for i, problem in enumerate(PROBLEM_SET):
        input = f"./input/day{i + 1}.txt"
        solver = problem(input)
        solver.solve(i + 1)


def main(args):

    # Extract args
    day = args.day
    if day is None:
        solve_all()

    else:
        section = args.section
        test = args.test
        input = args.input

        if input is None:
            input = f"./input/day{day}_test.txt" if test else f"./input/day{day}.txt"

        solver = PROBLEM_SET[day - 1](input)
        solver.solve(day, section)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        prog="AoC 2026", description="Our classic AoC solver"
    )
    parser.add_argument("-d", "--day", default=None, type=int)
    parser.add_argument("-s", "--section", default=None, type=int, choices=[1, 2])
    parser.add_argument("-t", "--test", action="store_true")
    parser.add_argument("-i", "--input", default=None)

    args = parser.parse_args()
    main(args)
