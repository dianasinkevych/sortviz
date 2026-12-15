import argparse

from sortviz.algorithms import ALGORITHMS
from sortviz.visualization.animate import animate_sort

CHOICES = {name.lower(): func for name, func in ALGORITHMS.items()}


def main(argv=None):
    """Command-line entry point: sort an array and save the animation as GIF.

    Args:
        argv: list of command-line arguments. If ``None``, ``sys.argv`` is used.

    Raises:
        SystemExit: if the arguments are invalid (e.g. negative numbers
            or an output file that is not a ``.gif``).

    Examples:
        >>> import os, tempfile
        >>> path = os.path.join(tempfile.mkdtemp(), "demo.gif")
        >>> main(["--algorithm", "bubble", "--array", "3", "1", "2", "--output", path])
        Algorithm: bubble
        Input array: [3, 1, 2]
        Animation saved to: ...
    """
    parser = argparse.ArgumentParser(
        prog="sortviz",
        description="SortViz - sorting algorithm visualizer (saves a GIF)",
    )
    parser.add_argument(
        "--algorithm",
        choices=CHOICES.keys(),
        default="bubble",
        help="sorting algorithm (default: bubble)",
    )
    parser.add_argument(
        "--array",
        nargs="+",
        type=int,
        default=[5, 2, 4, 1, 3],
        help="non-negative integers to sort",
    )
    parser.add_argument(
        "--output",
        default="sort.gif",
        help="output GIF file name (default: sort.gif)",
    )
    args = parser.parse_args(argv)

    if any(value < 0 for value in args.array):
        parser.error("the array must contain non-negative numbers")

    if not args.output.lower().endswith(".gif"):
        parser.error("the output file must have the .gif extension")

    events = CHOICES[args.algorithm](args.array)
    animate_sort(events, save_path=args.output)

    print(f"Algorithm: {args.algorithm}")
    print(f"Input array: {args.array}")
    print(f"Animation saved to: {args.output}")


if __name__ == "__main__":
    main()