from sortviz.algorithms.bubble import bubble_sort
from sortviz.algorithms.counting import counting_sort
from sortviz.algorithms.heap import heap_sort
from sortviz.algorithms.insertion import insertion_sort
from sortviz.algorithms.merge import merge_sort
from sortviz.algorithms.quick import quick_sort
from sortviz.algorithms.selection import selection_sort
from sortviz.algorithms.shell import shell_sort
from sortviz.core import Tracer

ALGORITHMS = {
    "Bubble": bubble_sort,
    "Selection": selection_sort,
    "Insertion": insertion_sort,
    "Merge": merge_sort,
    "Quick": quick_sort,
    "Heap": heap_sort,
    "Shell": shell_sort,
    "Counting": counting_sort,
}

def sort(arr, algorithm="Quick", steps=False, stats=False, tracer=None):
    """
    Examples
    --------
    Sort and return the resulting array:

    >>> sort([5, 3, 1, 4, 2], "bubble")
    [1, 2, 3, 4, 5]

    Return the sorted array together with statistics:

    >>> sort([5, 3, 1], "insertion", stats=True)

    Return a step generator for visualization:

    >>> steps = sort([5, 3, 1], "quick", steps=True)
    """
    if isinstance(algorithm, str):
        by_name = {name.lower(): func for name, func in ALGORITHMS.items()}
        func = by_name.get(algorithm.lower())

        if func is None:
            raise ValueError(
                f"Unknown algorithm '{algorithm}'. "
                f"Available: {', '.join(ALGORITHMS)}"
            )
    else:
        func = algorithm

    if steps:
        return func(arr, tracer if tracer is not None else Tracer())

    if tracer is None:
        tracer = Tracer(record_states=False)

    result = []
    tracer.start()

    for step in func(arr, tracer):
        result = step.array_state

    tracer.stop()

    return (result, tracer.summary()) if stats else result

__all__ = [
    "ALGORITHMS",
    "bubble_sort",
    "insertion_sort",
    "selection_sort",
    "merge_sort",
    "quick_sort",
    "heap_sort",
    "shell_sort",
    "counting_sort",
    "sort"
]