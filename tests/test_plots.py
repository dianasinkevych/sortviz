from sortviz.algorithms import ALGORITHMS
from sortviz.analysis.benchmark import run_experiment
from sortviz.visualization.plots import plot_metric


def test_plot_metric_saves_png(tmp_path):
    rows = run_experiment(ALGORITHMS, sizes=(10, 20), datasets=["random"], repeats=1)
    path = tmp_path / "plot.png"
    plot_metric(rows, "comparisons", dataset="random", save_path=str(path))
    assert path.exists() and path.stat().st_size > 0