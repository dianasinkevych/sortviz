from dataclasses import dataclass


@dataclass
class Step:
    """
    Represents a single sorting event used for visualization.

    Stores the event type, affected indices, and an optional
    snapshot of the array state at that moment.

    kind: event type (compare, swap, write, done)\n
    i: first affected index\n
    j: second affected index\n
    array_state: array snapshot for visualization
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