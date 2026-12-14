
import argparse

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


ALGORITHMS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "selection": selection_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "heap": heap_sort,
    "shell": shell_sort,
    "counting": counting_sort,
}


def main():
    parser = argparse.ArgumentParser(
        description="SortViz — візуалізація алгоритмів сортування"
    )
    parser.add_argument(
        "--algorithm",
        choices=ALGORITHMS.keys(),
        default="bubble",
        help="Алгоритм сортування",
    )
    parser.add_argument(
        "--array",
        nargs="+",
        type=int,
        default=[5, 2, 4, 1, 3],
        help="Числа для сортування",
    )
    parser.add_argument(
        "--output",
        default="sort.gif",
        help="Назва вихідного GIF-файлу",
    )
    args = parser.parse_args()

    if any(value < 0 for value in args.array):
        parser.error("Масив повинен містити невід'ємні числа")

    if args.algorithm == "counting" and any(
        value != int(value) for value in args.array
    ):
        parser.error("Counting Sort підтримує лише цілі числа")

    events = ALGORITHMS[args.algorithm](args.array)
    animate_sort(events, save_path=args.output)

    print(f"Алгоритм: {args.algorithm}")
    print(f"Початковий масив: {args.array}")
    print(f"Анімацію збережено у файл: {args.output}")


if __name__ == "__main__":
    main()
