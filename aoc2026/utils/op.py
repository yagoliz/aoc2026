from abc import ABC, abstractmethod


class Op(ABC):
    @abstractmethod
    def __init__(self, input: str | None):
        pass

    @abstractmethod
    def apply(self, input: str) -> str:
        pass

class Append(Op):
    def __init__(self, num: str):
        self.num = num

    def apply(self, input: str) -> str:
        output = input + self.num
        return output if len(output) < 5 else input


class Multiply(Op):
    def __init__(self, num: str):
        self.num = num

    def apply(self, input: str) -> str:
        output = str(int(input) * int(self.num))
        return output if len(output) < 5 else input


class Divide(Op):
    def __init__(self, num: str):
        self.num = num

    def apply(self, input: str) -> str:
        return str(int(input) // int(self.num))


class Replace(Op):
    def __init__(self, num1: str, num2: str):
        self.num1 = num1
        self.num2 = num2

    def apply(self, input: str) -> str:
        return input.replace(self.num1, self.num2)


class Octal(Op):
    def __init__(self):
        pass

    def apply(self, input: str) -> str:
        output = oct(int(input))[2:]
        return output if len(output) < 5 else input


class Shift(Op):
    def __init__(self):
        pass

    def apply(self, input: str) -> str:
        output = input[:-1]
        return output if output != "" else "0"
