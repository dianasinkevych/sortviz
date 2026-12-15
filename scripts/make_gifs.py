from pathlib import Path

from sortviz.algorithms import (
    bubble_sort,
    insertion_sort,
    selection_sort,
    merge_sort,
    quick_sort,
    heap_sort,
    shell_sort,
    counting_sort,
)
from sortviz.visualization.animate import animate_sort


algorithms = [
    ("Bubble Sort", bubble_sort),
    ("Insertion Sort", insertion_sort),
    ("Selection Sort", selection_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort),
    ("Heap Sort", heap_sort),
    ("Shell Sort", shell_sort),
    ("Counting Sort", counting_sort),
]

OUT = Path("docs/gifs")
OUT.mkdir(parents=True, exist_ok=True)

for name, algorithm in algorithms:
    try:
        events = algorithm([5, 2, 4, 1, 3])
        filename = OUT / (name.lower().replace(" ", "_") + ".gif")

        animate_sort(events, str(filename))

        print(f"OK: {name}")

    except Exception as error:
        print(f"ERROR: {name}: {error}")