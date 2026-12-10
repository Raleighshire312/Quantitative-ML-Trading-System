"""Figures derived entirely from the recorded synthetic result."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def charts(metrics, output, *, initial_cash=1000.0):
    plt.style.use("seaborn-v0_8-whitegrid")
    report = metrics["classification"]
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1], "--", color="gray", label="ideal")
    for key, label, marker in (
        ("raw_reliability", "raw", "o"),
        ("calibrated_reliability", "calibrated", "s"),
    ):
        rows = [row for row in report[key] if row["count"]]
        ax.scatter(
            [r["predicted"] for r in rows],
            [r["observed"] for r in rows],
            marker=marker,
            label=label,
        )
    ax.set(
        xlabel="Mean predicted probability",
        ylabel="Observed rate",
        title="Synthetic reliability; populated bins only",
    )
    ax.legend()
    fig.savefig(output / "reliability.png", dpi=140)
    plt.close(fig)
    fig, ax = plt.subplots()
    names = ["Raw", "Calibrated", "Training baseline"]
    values = [report["raw_brier"], report["calibrated_brier"], report["baseline_brier"]]
    ax.bar(names, values)
    ax.set(ylabel="Brier score (lower is better)", title="Synthetic model comparison")
    fig.savefig(output / "model_comparison.png", dpi=140)
    plt.close(fig)
    fig, axes = plt.subplots(2, 1, sharex=True)
    for key, label in (("strategy", "policy"), ("buy_and_hold", "buy and hold")):
        curve = np.asarray(metrics["simulation"][key]["equity"])
        peak = np.maximum.accumulate(np.r_[initial_cash, curve])[1:]
        axes[0].plot(curve, label=label)
        axes[1].plot(curve / peak - 1, label=label)
    axes[0].legend()
    axes[0].set(ylabel="Synthetic equity")
    axes[1].set(xlabel="Evaluation session", ylabel="Drawdown")
    fig.suptitle("Synthetic simulation; commission and slippage included")
    fig.savefig(output / "equity_drawdown.png", dpi=140)
    plt.close(fig)
