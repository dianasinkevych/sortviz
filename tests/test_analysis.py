import numpy as np
import pytest

from sortviz.algorithms import ALGORITHMS
from sortviz.analysis.benchmark import benchmark, benchmark_many, run_experiment
from sortviz.analysis.report import load_csv, pivot_metric, save_csv
from sortviz.datasets import DATASETS, get_dataset

NS = [100, 200, 400, 800, 1600]


# ---------- datasets ----------

@pytest.mark.parametrize("name", list(DATASETS))
@pytest.mark.parametrize("n", [0, 1, 2, 50])
def test_dataset_sizes(name, n):
    assert len(get_dataset(name, n)) == n


@pytest.mark.parametrize("name", list(DATASETS))
def test_dataset_seed_is_reproducible(name):
    assert get_dataset(name, 100, seed=7) == get_dataset(name, 100, seed=7)


def test_unknown_dataset():
    with pytest.raises(ValueError):
        get_dataset("nope", 10)


# ---------- benchmark ----------

def test_benchmark_summary_fields():
    result = benchmark(ALGORITHMS["Bubble"], [3, 2, 1])

    assert set(result) == {
        "comparisons", "swaps", "writes", "array_writes", "time"
    }
    assert result["comparisons"] == 3
    assert result["swaps"] == 3


def test_benchmark_many_names():
    results = benchmark_many(ALGORITHMS, [3, 1, 2])

    assert [r["algorithm"] for r in results] == list(ALGORITHMS)


def test_run_experiment_long_table():
    rows = run_experiment(
        ALGORITHMS, sizes=(10, 20), datasets=["random", "sorted"], repeats=2
    )

    assert len(rows) == len(ALGORITHMS) * 2 * 2
    assert {"algorithm", "dataset", "n", "comparisons", "swaps",
            "writes", "array_writes", "time"} <= set(rows[0])


def test_run_experiment_is_reproducible():
    kwargs = dict(sizes=(30,), datasets=["random"], repeats=2, seed=5)
    a = run_experiment(ALGORITHMS, **kwargs)
    b = run_experiment(ALGORITHMS, **kwargs)

    assert [r["comparisons"] for r in a] == [r["comparisons"] for r in b]


def test_report_csv_roundtrip(tmp_path):
    rows = run_experiment(
        {"Bubble": ALGORITHMS["Bubble"]}, sizes=(10, 20),
        datasets=["random"], repeats=1
    )
    path = tmp_path / "results.csv"

    save_csv(rows, path)
    df = load_csv(path)

    assert list(df["n"]) == [10, 20]
    assert "array_writes" in df.columns
    assert list(pivot_metric(df, "comparisons").columns) == ["Bubble"]
