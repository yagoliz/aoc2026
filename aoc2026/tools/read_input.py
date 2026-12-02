def read_as_str(input: str) -> str:
    with open(input) as file:
        return file.read().strip()


def read_as_int_list(input: str) -> list[int]:
    """
    Simple utility function to read lines of a file as a list of str
    """
    with open(input) as file:
        return [int(x) for x in file]
