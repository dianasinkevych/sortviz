import pandas as pd
from matplotlib.figure import Figure

from sortviz.analysis.report import pivot_metric
from sortviz.visualization.styles import BG, PANEL, TEXT, MUTED


def plot_metric(results, metric="comparisons", dataset=None,
                save_path="plot.png", log=False, exclude=()):
    """Plot a benchmark metric against the input size and save it as an image.

    Draws one line per algorithm: the x axis is ``n`` (array size), the
    y axis is the chosen metric.

    Args:
        results: list of dicts or DataFrame, the long table produced by
            ``run_experiment`` (columns ``algorithm``, ``dataset``, ``n``
            and the metric columns).
        metric: column to plot, e.g. ``"comparisons"``, ``"swaps"``,
            ``"writes"``, ``"array_writes"`` or ``"time"``.
        dataset: keep only this dataset type (default: all, averaged).
        save_path: path of the output image (for example ``"plot.png"``).
        log: use logarithmic scales on both axes.
        exclude: algorithm names to leave out (e.g. ``["Counting"]``).

    Returns:
        str: the path where the image was saved.

    Raises:
        ValueError: if ``results`` is empty, ``metric`` is not a column,
            ``dataset`` is not present or nothing is left to plot.
        TypeError: if ``save_path`` is not a string or path.

    Examples:
        >>> import os, tempfile
        >>> rows = [
        ...     {"algorithm": "Bubble", "dataset": "random", "n": 10, "comparisons": 45},
        ...     {"algorithm": "Bubble", "dataset": "random", "n": 20, "comparisons": 190},
        ... ]
        >>> path = os.path.join(tempfile.mkdtemp(), "plot.png")
        >>> os.path.exists(plot_metric(rows, "comparisons", save_path=path))
        True
    """
    df = pd.DataFrame(results)

    if df.empty:
        raise ValueError("results must not be empty")

    if metric not in df.columns:
        raise ValueError(
            f"Unknown metric '{metric}'. Available: "
            f"{', '.join(map(str, df.columns))}"
        )

    if dataset is not None and dataset not in set(df["dataset"]):
        raise ValueError(
            f"Dataset '{dataset}' not found. "
            f"Available: {', '.join(sorted(set(df['dataset'])))}"
        )

    if not isinstance(save_path, (str, bytes)) and not hasattr(save_path, "__fspath__"):
        raise TypeError("save_path must be a string or a path")

    table = pivot_metric(df, metric=metric, dataset=dataset)
    table = table.drop(columns=list(exclude), errors="ignore")

    if table.empty or len(table.columns) == 0:
        raise ValueError("Nothing to plot after applying 'exclude'")

    fig = Figure(figsize=(9, 5.5), facecolor=BG)
    ax = fig.subplots()
    ax.set_facecolor(PANEL)

    for algorithm in table.columns:
        ax.plot(table.index, table[algorithm], marker="o", label=algorithm)

    if log:
        ax.set_xscale("log")
        ax.set_yscale("log")

    title = f"{metric} vs n"
    if dataset:
        title += f" ({dataset})"

    ax.set_title(title, color=TEXT)
    ax.set_xlabel("n (array size)", color=TEXT)
    ax.set_ylabel(metric, color=TEXT)
    ax.tick_params(colors=MUTED)
    ax.grid(alpha=0.2)
    ax.legend(facecolor=PANEL, labelcolor=TEXT)

    fig.savefig(save_path, dpi=150, facecolor=BG, bbox_inches="tight")
    return str(save_path)