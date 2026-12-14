from .bubble import bubble_sort
from .counting import counting_sort
from .heap import heap_sort
from .insertion import insertion_sort
from .merge import merge_sort
from .quick import quick_sort
from .selection import selection_sort
from .shell import shell_sort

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
]