def read_as_int_list(input: str) -> list[int]:
    """
    Simple utility function to read lines of a file as a list of ints
    """
    with open(input) as file:
        return [int(x) for x in file]


def read_as_str(input: str) -> str:
    """
    Simple utility function to read lines of a file as an str
    """
    with open(input) as file:
        return file.read().strip()


def read_as_str_list(input: str) -> list[str]:
    """
    Simple utility function to read lines of a file as a list of str
    """
    with open(input) as file:
        return file.read().strip().split("\n")

def read_as_grid(input: str) -> list[list[str]]:
    """
    Simple utility function to read lines of a file as a grid
    """
    with open(input) as file:
        lines = file.readlines()
        return [list(line.strip()) for line in lines]

def read_as_blocks(input: str) -> dict[int, list[str]]:
    """
    Simple utility function to read lines of a file as multiple components
    They must be separated by \n\n
    """
    with open(input) as file:
        puzzles = file.read().strip().split("\n\n")

        return {
            i: puzzle.split("\n") for i, puzzle in enumerate(puzzles)
        }
