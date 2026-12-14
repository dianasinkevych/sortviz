import numpy as np
import pytest

from algorithms import ALGORITHMS
from analysis.benchmark import benchmark, benchmark_many, run_experiment
from analysis.complexity import analyze, estimate_exponent, fit_complexity
from analysis.report import load_csv, pivot_metric, save_csv
from datasets import DATASETS, get_dataset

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


# ---------- complexity ----------

def test_fit_recognises_synthetic_models():
    ns = np.array(NS)

    assert fit_complexity(ns, 3 * ns)["best"] == "O(n)"
    assert fit_complexity(ns, 2 * ns * np.log2(ns))["best"] == "O(n log n)"
    assert fit_complexity(ns, 0.5 * ns ** 2)["best"] == "O(n^2)"


def test_exponent_estimate():
    ns = np.array(NS)

    assert estimate_exponent(ns, ns ** 2) == pytest.approx(2.0)
    assert estimate_exponent(ns, 5 * ns) == pytest.approx(1.0)


def test_fit_handles_missing_data():
    assert fit_complexity([100, 200], [10, 20])["best"] is None
    assert fit_complexity(NS, [0] * len(NS))["best"] is None


def test_analyze_real_algorithms():
    algorithms = {
        "Bubble": ALGORITHMS["Bubble"],
        "Merge": ALGORITHMS["Merge"],
        "Counting": ALGORITHMS["Counting"],
    }
    rows = run_experiment(
        algorithms, sizes=NS, datasets=["random"], repeats=1
    )

    fits = analyze(rows, "comparisons").set_index("algorithm")["best_fit"]

    assert fits["Bubble"] == "O(n^2)"
    assert fits["Merge"] == "O(n log n)"
    assert fits["Counting"] == "n/a"  # порівнянь немає

    writes = analyze(rows, "array_writes").set_index("algorithm")["best_fit"]

    assert writes["Counting"] == "O(n)"
