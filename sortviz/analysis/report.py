import pandas as pd

def save_csv(results,
             filename="results.csv"):
    """
    Export benchmark results to a CSV file.

    results: list of result dictionaries
    filename: destination CSV file name
    """

    df = pd.DataFrame(results)

    df.to_csv(
        filename,
        index=False
    )

def load_csv(filename="results.csv"):
    """Reads a table saved by save_csv back into a DataFrame."""
    return pd.read_csv(filename)


def pivot_metric(results, metric="comparisons", dataset=None):
    """
    Pivot table for the report: rows - n, columns - algorithms.

    results: list of dicts or DataFrame (long table from run_experiment)\n
    metric: comparisons, swaps, writes, array_writes or time\n
    dataset: keep only this dataset type (default: all, values are averaged)
    """

    df = pd.DataFrame(results)

    if dataset is not None:
        df = df[df["dataset"] == dataset]

    return df.pivot_table(
        index="n",
        columns="algorithm",
        values=metric,
        aggfunc="mean"
    )