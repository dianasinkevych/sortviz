from dataclasses import dataclass


@dataclass
class Step:
    """
    Подія під час сортування.
    """

    kind: str           # compare, swap, write, done
    i: int
    j: int
    array_state: list[int]

    def __str__(self):
        return (
            f"Step(kind='{self.kind}', "
            f"i={self.i}, "
            f"j={self.j}, "
            f"array={self.array_state})"
        )