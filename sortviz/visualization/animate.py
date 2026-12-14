
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from pathlib import Path as FilePath

from sortviz.visualization.styles import (
    COLORS,
    BG,
    PANEL,
    TEXT,
    MUTED,
    ACCENT,
)


def rounded_bar(ax, x, height, width, color):
    bar = PathPatch(
        rounded_bar_path(ax, x, height, width),
        facecolor=color,
        edgecolor="none",
        transform=ax.transData,
    )
    ax.add_patch(bar)
    return bar


def rounded_bar_path(ax, x, height, width):
    radius_px = 40
    inv = ax.transData.inverted()

    right = x + width

    dx = abs(
        inv.transform(
            ax.transData.transform((x, 0)) + [radius_px, 0]
        )[0] - x
    )

    dy = abs(
        inv.transform(
            ax.transData.transform((x, height)) + [0, -radius_px]
        )[1] - height
    )

    rx = min(dx, width / 2)
    ry = min(dy, height)

    k = 0.55228475

    vertices = [
        (x, 0),
        (x, height - ry),
        (x, height - ry + k * ry),
        (x + rx - k * rx, height),
        (x + rx, height),
        (right - rx, height),
        (right - rx + k * rx, height),
        (right, height - ry + k * ry),
        (right, height - ry),
        (right, 0),
        (x, 0),
    ]

    codes = [
        Path.MOVETO,
        Path.LINETO,
        Path.CURVE4,
        Path.CURVE4,
        Path.CURVE4,
        Path.LINETO,
        Path.CURVE4,
        Path.CURVE4,
        Path.CURVE4,
        Path.LINETO,
        Path.CLOSEPOLY,
    ]

    return Path(vertices, codes)


def animate_sort(events, save_path="sort.gif", interval=350):
    events = list(events)

    if not events:
        raise ValueError("Список подій порожній")

    values = events[0].array_state

    if not values:
        raise ValueError("Масив не повинен бути порожнім")

    if any(
        value < 0
        for step in events
        for value in step.array_state
    ):
        raise ValueError("Ця візуалізація підтримує невід'ємні числа")

    max_value = max(max(step.array_state) for step in events)
    label_offset = max(max_value * 0.035, 0.15)

    fig = plt.figure(figsize=(10, 6), facecolor=BG)

    header = fig.add_axes([0.07, 0.73, 0.86, 0.19])
    chart = fig.add_axes([0.07, 0.15, 0.86, 0.52])
    footer = fig.add_axes([0.07, 0.04, 0.86, 0.07])

    for ax in (header, chart, footer):
        ax.set_facecolor(PANEL)
        ax.set_xticks([])
        ax.set_yticks([])

        for spine in ax.spines.values():
            spine.set_visible(False)

    header.text(
        0.04, 0.72, "SORTVIZ",
        color=TEXT, fontsize=22, fontweight="bold",
        transform=header.transAxes,
    )

    header.text(
        0.04, 0.32, "ALGORITHM VISUALIZER",
        color=MUTED, fontsize=9,
        transform=header.transAxes,
    )

    status = header.text(
        0.96, 0.68, "READY",
        color=ACCENT, fontsize=11, fontweight="bold",
        ha="right", transform=header.transAxes,
    )

    step_text = header.text(
        0.96, 0.30, "",
        color=MUTED, fontsize=10,
        ha="right", transform=header.transAxes,
    )

    n = len(values)
    chart.set_xlim(-0.5, n - 0.5)
    chart.set_ylim(0, max(max_value * 1.25, 1))
    chart.set_xticks([])
    chart.set_yticks([])

    width = 0.66
    bars = []
    labels = []

    for i, value in enumerate(values):
        bar = rounded_bar(
            chart, i - width / 2, value, width,
            COLORS["default"],
        )
        bars.append(bar)

        label = chart.text(
            i, value + label_offset,
            str(value),
            color=TEXT, fontsize=10, fontweight="bold",
            ha="center", va="bottom",
        )
        labels.append(label)

    footer.text(
        0.03, 0.5, "COMPARISONS",
        color=MUTED, fontsize=8,
        va="center", transform=footer.transAxes,
    )

    compare_text = footer.text(
        0.30, 0.5, "0",
        color=TEXT, fontsize=12, fontweight="bold",
        va="center", transform=footer.transAxes,
    )

    footer.text(
        0.58, 0.5, "SWAPS",
        color=MUTED, fontsize=8,
        va="center", transform=footer.transAxes,
    )

    swap_text = footer.text(
        0.78, 0.5, "0",
        color=TEXT, fontsize=12, fontweight="bold",
        va="center", transform=footer.transAxes,
    )

    comparison_counts = []
    swap_counts = []
    comparisons = 0
    swaps = 0

    for event in events:
        if event.kind == "compare":
            comparisons += 1
        elif event.kind == "swap":
            swaps += 1

        comparison_counts.append(comparisons)
        swap_counts.append(swaps)

    def update(frame):
        step = events[frame]

        for i, (bar, label) in enumerate(zip(bars, labels)):
            value = step.array_state[i]
            color = COLORS["default"]

            if step.kind == "done":
                color = COLORS["done"]
            elif i in (step.i, step.j):
                color = COLORS.get(step.kind, color)

            bar.set_path(
                rounded_bar_path(chart, i - width / 2, value, width)
            )
            bar.set_facecolor(color)

            label.set_position((i, value + label_offset))
            label.set_text(str(value))

        if step.kind == "done":
            status.set_text("✓ COMPLETED")
            status.set_color(COLORS["done"])
        elif step.kind == "swap":
            status.set_text("⇄ SWAPPING")
            status.set_color(COLORS.get("swap", ACCENT))
        elif step.kind == "write":
            status.set_text("✎ WRITING")
            status.set_color(COLORS.get("write", ACCENT))
        elif step.kind == "compare":
            status.set_text("↔ COMPARING")
            status.set_color(COLORS.get("compare", ACCENT))
        else:
            status.set_text(step.kind.upper())
            status.set_color(ACCENT)

        step_text.set_text(f"STEP {frame + 1} / {len(events)}")
        compare_text.set_text(str(comparison_counts[frame]))
        swap_text.set_text(str(swap_counts[frame]))

        return (
            *bars, *labels, status, step_text,
            compare_text, swap_text,
        )

    animation = FuncAnimation(
        fig,
        update,
        frames=len(events),
        interval=interval,
        blit=False,
        repeat=False,
    )

    if save_path:
        output_file = FilePath(save_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        if output_file.exists():
            output_file.unlink()

        animation.save(
            str(output_file),
            writer=PillowWriter(fps=max(1, round(1000 / interval))),
            dpi=120,
        )

        print(f"Збережено: {output_file}")

    plt.close(fig)
    return animation
