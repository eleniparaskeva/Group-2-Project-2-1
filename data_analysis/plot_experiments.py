"""Export four transparent charts and two 16:9 experiment slides from completed CSV pairs."""
import json
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from model.smoothing import SmoothingComparison

RESULTS = HERE.parent / "results"
OUT = HERE / "plots"
METHODS = {
    "raw": "Raw",
    "exponential": "Exponential",
    "adaptive_exponential": "Adaptive exp.",
    "moving_average": "Moving avg.",
    "weighted_average": "Weighted avg.",
    "butterworth": "Butterworth",
    "savitzky_golay": "Savitzky–Golay",
}
COLORS = dict(zip(METHODS, ["#555869", "#028390", "#4579ba", "#ab6024", "#914790", "#568334", "#b94c59"]))
STAGES = {
    "camera_read_ms": "Camera read",
    "preprocess_ms": "Preprocessing",
    "landmarker_detection_ms": "Landmark detection",
    "position_calculation_ms": "3D position",
    "smoothing_ms": "All filters",
}


def step_response_ms(method, interval_ms, config):
    """First tracked sample reaching 90% of a 4 cm step, relative to its first raw sample."""

    filters = SmoothingComparison(config)
    filters.update((0., 0., 60.), 0.)
    for sample in range(1, 1001):
        filters.update((4., 0., 60.), sample * interval_ms)
        if filters.outputs[method][0] >= 3.6:
            return (sample - 1) * interval_ms
    raise ValueError(f"{method} never reached 90% of the test step")


def load_data():
    config = json.loads((HERE.parent / "config.json").read_text())
    stages, ages, smoothing = [], [], []
    for path in sorted(RESULTS.glob("*_run*_tracking.csv")):
        name, run = path.stem.removesuffix("_tracking").rsplit("_run", 1)
        render_path = path.with_name(path.name.replace("_tracking.csv", "_render.csv"))
        if not render_path.exists():
            continue
        if name != "E4_latency" and not name.startswith("smoothing_"):
            continue
        all_samples = pd.read_csv(path)
        tracking = all_samples.query("face_found == 1")
        if name == "E4_latency":
            stages.append(tracking[list(STAGES)])
            render = pd.read_csv(render_path).query("face_found == 1")
            ages.append(render.data_age_ms.quantile([0.5, 0.95]).rename(int(run)))
        else:
            method = name.removeprefix("smoothing_")
            columns = ["smooth_x", "smooth_y", "smooth_z"]
            jitter = 10 * tracking[columns].std(ddof=0).mean()
            interval_ms = 1000 * all_samples.time_s.diff().median()
            delay = step_response_ms(method, interval_ms, config)
            smoothing.append((method, int(run), jitter, delay))
    trials = pd.DataFrame(smoothing, columns=["method", "run", "jitter", "delay"])
    # Compare the same set of rounds for every method, even while acquisition continues.
    complete = trials.groupby("run").method.apply(lambda methods: set(methods) == set(METHODS))
    trials = trials[trials.run.isin(complete[complete].index)]
    if trials.empty:
        raise ValueError("A full round of seven methods is required.")
    return pd.concat(stages).quantile([0.5, 0.95]), pd.DataFrame(ages).sort_index(), trials


def smoothing_slide(trials):
    palette = ["#DEE5EF", "#FFB454", "#58DAD0", "#82A6FF", "#DA92FF", "#AED977", "#FF8696"]
    markers = ["o", "s", "^", "D", "v", "P", "X"]
    with plt.rc_context({"text.color": "white", "axes.labelcolor": "white",
                         "axes.edgecolor": "white", "xtick.color": "white",
                         "ytick.color": "white", "text.antialiased": False,
                         "axes.spines.top": False, "axes.spines.right": False}):
        fig, (left, right) = plt.subplots(1, 2, figsize=(16, 9))
        fig.subplots_adjust(left=.085, right=.95, top=.72, bottom=.32, wspace=.23)
        fig.text(.055, .89, "Eye-position smoothing", size=35, weight="bold")
        fig.text(.055, .818, f"{trials.run.nunique()} complete rounds  ·  {len(trials)} tracking trials  ·  Jitter by trial and mean response time ± 1 SD", size=16)
        for i, ((method, name), color, marker) in enumerate(zip(METHODS.items(), palette, markers)):
            group = trials[trials.method == method].sort_values("run")
            # Spread runs slightly within each category so similar values remain visible.
            offsets = np.linspace(-.20, .20, len(group)) if len(group) > 1 else [0]
            left.scatter(i + np.asarray(offsets), group.jitter, color=color, marker=marker, s=64, zorder=3)
            response = group.delay
            sd = response.std() if len(response) > 1 else None
            right.errorbar(i, response.mean(), yerr=sd, fmt=marker, color=color,
                           markersize=7, capsize=6, capthick=1.6, elinewidth=2,
                           label=name, zorder=3)
        left.set_title("Jitter by smoothing method", loc="left", size=20, weight="bold", pad=18)
        right.set_title("Response time by smoothing method", loc="left", size=20, weight="bold", pad=18)
        left.set_xticks(range(len(METHODS)), ["Raw", "Exp.", "Adaptive\nexp.", "Moving\navg.", "Weighted\navg.", "Butter-\nworth", "Savitzky–\nGolay"], fontsize=11)
        left.set_xlim(-.55, len(METHODS) - .45)
        left.set_ylabel("Average axis jitter (mm)", size=15)
        right.set_xticks(left.get_xticks(), [tick.get_text() for tick in left.get_xticklabels()], fontsize=11)
        right.set_xlim(left.get_xlim())
        right.set_ylabel("Estimated response time (ms)", size=14)
        right.set_ylim(bottom=-6)
        right.tick_params(labelleft=True)
        left.set_ylim(bottom=0)
        for ax in (left, right):
            ax.grid(axis="y", color="white", alpha=.18)
            ax.tick_params(length=0, pad=7)
        handles, labels = right.get_legend_handles_labels()
        fig.legend(handles, labels, loc="center", bbox_to_anchor=(.5, .188), ncol=7,
                   frameon=False, handletextpad=.3, columnspacing=1.15, fontsize=12)
        fig.savefig(OUT / "smoothing_slide.png", dpi=150, transparent=True)
        plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True)
    stats, ages, trials = load_data()
    teal, orange = "#007984", "#b85721"
    plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.labelcolor": "#253342", "text.color": "#172e41",
                         "axes.titleweight": "bold", "axes.titlelocation": "left"})

    def stage_chart(ax):
        y = np.arange(len(STAGES))
        for q, offset, color, label in [(0.5, -0.15, teal, "Median"), (0.95, 0.15, orange, "P95")]:
            vals = stats.loc[q].to_numpy()
            ax.barh(y + offset, vals, height=0.27, color=color, label=label)
            for yi, val in zip(y + offset, vals):
                ax.text(val + 0.25, yi, f"{val:.2f}", va="center", fontsize=9)
        ax.set_yticks(y, STAGES.values())
        ax.invert_yaxis()
        ax.set_xlim(0, stats.to_numpy().max() * 1.2)
        ax.set_xlabel("Stage duration (ms)")
        ax.legend(frameon=False, loc="lower right")

    def age_chart(ax):
        for q, color, marker, label in [(0.5, teal, "o", "Median"), (0.95, orange, "D", "P95")]:
            ax.plot(ages.index, ages[q], marker=marker, color=color, label=label)
        ax.set_xticks(ages.index)
        ax.set_ylim(0, ages.max().max() * 1.17)
        ax.set(xlabel="Latency run", ylabel="Eye-position age (ms)")
        ax.legend(frameon=False, loc="lower right")

    def jitter_chart(ax):
        for i, method in enumerate(METHODS):
            group = trials.loc[trials.method == method, "jitter"]
            ax.scatter(group, np.full(len(group), i), s=27, color=COLORS[method], alpha=.48)
            ax.scatter(group.median(), i, marker="D", s=59, color=COLORS[method], edgecolors="black", linewidths=.7)
        ax.set_yticks(range(len(METHODS)), METHODS.values())
        ax.invert_yaxis()
        ax.set_xlim(left=0)
        ax.set_xlabel("Average axis jitter (mm)")
        ax.plot([], [], "o", color="#777", label="Run")
        ax.plot([], [], "D", color="#444", label="Median")
        ax.legend(frameon=False, ncol=2, loc="lower right", bbox_to_anchor=(1, 1))

    def tradeoff_chart(ax):
        for method, name in METHODS.items():
            group = trials[trials.method == method]
            ax.scatter(group.delay, group.jitter, label=name, s=48, color=COLORS[method],
                       edgecolors="white", linewidths=.5)
        ax.set(xlabel="Estimated 90% step-response time (ms)", ylabel="Average axis jitter (mm)")
        ax.set_ylim(bottom=0)
        ax.legend(frameon=False, ncol=2, fontsize=9, loc="upper left", bbox_to_anchor=(0, -.19))

    charts = [(stage_chart, "Processing stages", "stage_delays"),
              (age_chart, "Eye-position age at view update", "eye_staleness"),
              (jitter_chart, "Jitter by smoothing method", "smoothing_jitter"),
              (tradeoff_chart, "Jitter vs. filter response time", "jitter_vs_delay")]
    for draw, title, filename in charts:
        fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
        draw(ax)
        ax.set_title(title, pad=30 if draw == jitter_chart else 13)
        fig.savefig(OUT / f"{filename}.png", dpi=200, transparent=True)
        plt.close(fig)

    smoothing_slide(trials)
    slides = [
        ("Tracking latency and eye-position age", charts[:2], "latency_slide",
         f"{len(ages)} latency runs · Stage percentiles pool valid samples. Age spans webcam receipt to the pre-draw view update."),
    ]
    for title, pair, filename, note in slides:
        fig, axes = plt.subplots(1, 2, figsize=(16, 9))
        fig.subplots_adjust(left=.117, right=.965, bottom=.32, top=.74, wspace=.43)
        fig.text(.055, .89, title, fontsize=29, weight="bold")
        for ax, (draw, heading, _) in zip(axes, pair):
            draw(ax)
            ax.set_title(heading, pad=33 if draw == jitter_chart else 18, fontsize=16)
        fig.text(.055, .07, note, fontsize=13)
        fig.savefig(OUT / f"{filename}.png", dpi=120, transparent=True)
        plt.close(fig)
    print(f"Exported plots for {len(ages)} latency runs and {len(trials)} smoothing runs in {OUT}")


if __name__ == "__main__":
    main()
