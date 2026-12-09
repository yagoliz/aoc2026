from ..io.read_input import read_as_str_list
from .base import BaseSolution


class Day4(BaseSolution):
    def __init__(self, input: str | None = None):
        if input is not None:
            self.input = read_as_str_list(input)

    def provide_input(self, input: list[str]):
        self.input = input

    def section1(self) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        sum_labels = 0
        for line in self.input:
            for p in range(1, len(line)+1):
                bucket = ['?'] * p
                conflict = False
                for i, char in enumerate(line):
                    if char != '?':
                        if bucket[i % p] == '?':
                            bucket[i % p] = char
                        elif bucket[i % p] == char:
                            continue
                        else:
                            conflict = True
                            break

                if not conflict:
                    sum_labels += p
                    break


        return str(sum_labels)

    def section2(self, **kwargs) -> str:
        if self.input is None:
            raise RuntimeError("No input selected")

        full_label = "".join(self.input)

        sum_labels = 0
        for p in range(1, len(full_label)+1):
            bucket = ['?'] * p
            conflict = False
            for i, char in enumerate(full_label):
                if char != '?':
                    if bucket[i % p] == '?':
                        bucket[i % p] = char
                    elif bucket[i % p] == char:
                        continue
                    else:
                        conflict = True
                        break

            if not conflict:
                sum_labels += p
                break


        return str(sum_labels)
