import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sortviz.analysis.report import pivot_metric
from sortviz.visualization.styles import BG, PANEL, TEXT, MUTED


def plot_metric(results, metric="comparisons", dataset=None,
                save_path="plot.png", log=False, exclude=()):
    """Графік: по осі X - n, по осі Y - метрика, лінія на кожен алгоритм."""
    table = pivot_metric(results, metric=metric, dataset=dataset)
    table = table.drop(columns=list(exclude), errors="ignore")

    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor=BG)
    ax.set_facecolor(PANEL)

    for algorithm in table.columns:
        ax.plot(table.index, table[algorithm], marker="o", label=algorithm)

    if log:
        ax.set_xscale("log")
        ax.set_yscale("log")

    title = f"{metric} залежно від n"
    if dataset:
        title += f" ({dataset})"

    ax.set_title(title, color=TEXT)
    ax.set_xlabel("n (розмір масиву)", color=TEXT)
    ax.set_ylabel(metric, color=TEXT)
    ax.tick_params(colors=MUTED)
    ax.grid(alpha=0.2)
    ax.legend(facecolor=PANEL, labelcolor=TEXT)

    fig.savefig(save_path, dpi=150, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    return save_path
