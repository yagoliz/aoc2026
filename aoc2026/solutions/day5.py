from itertools import product

from ..io.read_input import read_as_str
from ..utils.op import *
from .base import BaseSolution


class Day5(BaseSolution):
    def __init__(self, input: str | None):
        if input is not None:
            commands = read_as_str(input)
            self.parse_commands(commands)

    def provide_input(self, input: str):
        return self.parse_commands(input)

    def parse_commands(self, commands: str):
        self.input: list[Op] = []
        for command in commands.split(" "):
            command = command.strip("[]")

            if command.find("*") >= 0:
                self.input.append(Multiply(command[1:]))
            elif command.find("/") >= 0:
                self.input.append(Divide(command[1:]))
            elif command.find("->") >= 0:
                idx = command.find("->")
                self.input.append(Replace(command[:idx], command[idx + 2 :]))
            elif command.find("oct") >= 0:
                self.input.append(Octal())
            elif command.find("bksp") >= 0:
                self.input.append(Shift())
            else:
                self.input.append(Append(command))

    def section1(self) -> str:
        nums = {0}
        for i in range(1,4):
            for combination in product(self.input, repeat=i):
                start = "0"
                for operation in combination:
                    start = operation.apply(start)

                nums.add(int(start))

        return str(sum(nums))

    def section2(self, **kwargs) -> str:
        nums = {0}
        queue = [0]
        while queue:
            value = queue.pop()

            for operation in self.input:
                new_value = int(operation.apply(str(value)))
                if new_value not in nums:
                    nums.add(new_value)
                    queue.append(new_value)

        return str(sum(nums))
