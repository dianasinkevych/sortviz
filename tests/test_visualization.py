import pytest

from sortviz.algorithms import bubble_sort, merge_sort
from sortviz.core import Tracer
from sortviz.visualization import animate_sort, plot_metric

ROWS = [
    {"algorithm": "Bubble", "dataset": "random", "n": 10, "comparisons": 45},
    {"algorithm": "Bubble", "dataset": "random", "n": 20, "comparisons": 190},
    {"algorithm": "Merge", "dataset": "random", "n": 10, "comparisons": 25},
    {"algorithm": "Merge", "dataset": "random", "n": 20, "comparisons": 60},
]


def test_animate_sort_saves_gif(tmp_path):
    path = tmp_path / "out.gif"
    animate_sort(bubble_sort([3, 1, 2]), save_path=str(path))
    assert path.exists() and path.stat().st_size > 0


def test_animate_sort_merge_sort_saves_gif(tmp_path):
    path = tmp_path / "merge.gif"
    animate_sort(merge_sort([4, 1, 3, 2]), save_path=str(path))
    assert path.exists()


@pytest.mark.parametrize("interval", [0, -5])
def test_animate_sort_rejects_bad_interval(interval):
    with pytest.raises(ValueError):
        animate_sort(bubble_sort([2, 1]), save_path=None, interval=interval)


@pytest.mark.parametrize("interval", ["fast", None, True])
def test_animate_sort_rejects_non_numeric_interval(interval):
    with pytest.raises(TypeError):
        animate_sort(bubble_sort([2, 1]), save_path=None, interval=interval)


def test_animate_sort_rejects_empty_events():
    with pytest.raises(ValueError):
        animate_sort([], save_path=None)


def test_animate_sort_rejects_empty_array():
    with pytest.raises(ValueError):
        animate_sort(bubble_sort([]), save_path=None)


def test_animate_sort_rejects_negative_numbers():
    with pytest.raises(ValueError):
        animate_sort(bubble_sort([3, -1, 2]), save_path=None)


def test_animate_sort_rejects_events_without_states():
    events = bubble_sort([2, 1], Tracer(record_states=False))
    with pytest.raises(ValueError):
        animate_sort(events, save_path=None)


def test_plot_metric_log_and_exclude(tmp_path):
    path = tmp_path / "log.png"
    plot_metric(ROWS, "comparisons", dataset="random", save_path=str(path),
                log=True, exclude=["Merge"])
    assert path.exists()


def test_plot_metric_rejects_empty_results(tmp_path):
    with pytest.raises(ValueError):
        plot_metric([], "comparisons", save_path=str(tmp_path / "x.png"))


def test_plot_metric_rejects_unknown_metric(tmp_path):
    with pytest.raises(ValueError):
        plot_metric(ROWS, "nope", save_path=str(tmp_path / "x.png"))


def test_plot_metric_rejects_unknown_dataset(tmp_path):
    with pytest.raises(ValueError):
        plot_metric(ROWS, "comparisons", dataset="zzz",
                    save_path=str(tmp_path / "x.png"))


def test_plot_metric_rejects_everything_excluded(tmp_path):
    with pytest.raises(ValueError):
        plot_metric(ROWS, "comparisons", exclude=["Bubble", "Merge"],
                    save_path=str(tmp_path / "x.png"))


def test_plot_metric_rejects_bad_save_path():
    with pytest.raises(TypeError):
        plot_metric(ROWS, "comparisons", save_path=123)