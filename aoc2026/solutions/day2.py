from ..io.read_input import read_as_str
from .base import BaseSolution


class Day2(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_str(input)

        # Order of words: 'roygbv'
        self.order = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5,
        }

    def provide_input(self, input: str):
        self.input = input

    def section1(self) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        curr_pos, distance, total_length = 0, 0, len(self.order.keys())
        for letter in self.input:
            next_pos = self.order[letter]
            if curr_pos < next_pos:
                distance += next_pos - curr_pos
            else:
                distance += total_length - curr_pos + next_pos

            curr_pos = next_pos

        return str(distance)

    def section2(self, **kwargs) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        total_letters = {
            "r": 0,
            "o": 0,
            "y": 0,
            "g": 0,
            "b": 0,
            "v": 0,
        }

        total_length = len(self.order.keys())
        for letter in self.input:
            total_letters[letter] += 1

        prev, distance = 0, 0
        for letter in "rvbgyo":
            appearances, curr = total_letters[letter], self.order[letter]
            if appearances == 0:
                continue

            distance += (appearances - 1) * total_length

            if curr == 0:
                distance += total_length
            elif curr > prev:
                distance += curr - prev
            else:
                distance += total_length - prev + curr

            prev = curr

        return str(distance)
