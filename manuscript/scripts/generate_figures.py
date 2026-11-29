"""Generate the paper's empirical figures and tables without fitting any models.

Run with the project Python from any directory. The matched comparisons are
independently reconstructed from campaign curves and checked against the CSVs.
"""

import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.container import ErrorbarContainer
from matplotlib.figure import Figure
from matplotlib.legend_handler import HandlerErrorbar
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Rectangle
from numpy.typing import NDArray

ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT = ROOT / "manuscript"
DATASETS = ["IOT_23", "TON_IOT", "GOTHAM_2025", "CTU_13", "N_BAIOT", "UNSW_IOT_ATTACK_FLOWS"]
STRATA = DATASETS[:-1] + ["UNSW_IOT_ATTACK_FLOWS_G1", "UNSW_IOT_ATTACK_FLOWS_G2"]
SHORT = ["IoT-23", "TON_IoT", "Gotham", "CTU-13", "N-BaIoT", "UNSW G1", "UNSW G2"]
MATCH = "MEAN_ENSEMBLE_SAME_CALIBRATION"
METHODS = {
    MATCH: "Mean-ensemble local branch (same calibration as PACE)",
    "KITNET": "KitNET",
    "DIOT": "DIoT (flow-symbol adaptation)",
    "MCDE": "MCDE (primary-source adaptation)",
}
CELLS = [(a, n) for a in (0.01, 0.05) for n in (100, 400)]
COLORS = ["#126486", "#b94925"]


type TargetKey = tuple[str, str, str]
type CampaignKey = tuple[bool, float, int, TargetKey]
type Campaign = dict[CampaignKey, dict[int, dict[str, Any]]]
type TargetGains = dict[TargetKey, float]
type GainsByCell = dict[tuple[float, int], TargetGains]


def table(name: str, fresh: bool = False) -> list[dict[str, str]]:
    directory = ROOT / "results"
    if fresh:
        directory /= "confirmation"
    with (directory / "tables" / f"{name}.csv").open() as src:
        return list(csv.DictReader(src))


def recordings() -> Campaign:
    grouped: Campaign = defaultdict(dict)
    for file in sorted((ROOT / "outputs/campaigns").glob("*/*/results.json")):
        artifact = json.loads(file.read_text())
        assert artifact["verification_state"] == "VERIFIED"
        assert artifact["source_verification"] == "STRICT"
        settings = artifact["scientific_configuration"]
        n = settings["local_detectors"]["local_training_rows"]
        alpha = {"ALPHA_001": 0.01, "ALPHA_005": 0.05}[settings["alpha"]]
        if (alpha, n) not in CELLS:
            continue
        for target in artifact["outcome"]["targets"]:
            fresh = target["study_stratum"] == "IOT_23_FRESH"
            key = (target["study_stratum"], target["target"]["dataset"], target["target"]["name"])
            group = grouped[fresh, alpha, n, key]
            existing = group.setdefault(target["seed"], target)
            assert target == existing
    assert all(set(s) == {31, 32, 33} for s in grouped.values())
    return grouped


def curve_value(points: list[dict[str, Any]], rate: float, tolerance: float) -> float:
    best = {}
    for p in points:
        x = p["false_alert_rate"]
        best[x] = max(best.get(x, 0), np.mean(p["detection_rates"]))
    xs = np.array(sorted(best))
    ys = np.maximum.accumulate([best[x] for x in xs])
    near = np.argmin(abs(xs - rate))
    if abs(xs[near] - rate) <= tolerance:
        return ys[near]
    if xs[0] < rate < xs[-1]:
        return np.interp(rate, xs, ys)
    return np.nan


def target_statistics(
    seeds: dict[int, dict[str, Any]], method: str, rate: float, alpha: float
) -> NDArray[np.float64]:
    values = []
    for row in seeds.values():
        read = []
        for name in ["PACE", method]:
            points = next(c["points"] for c in row["curves"] if c["method"] == name)
            nominal = next(p for p in points if p["nominal_budget"] == alpha)
            read.extend(
                [
                    curve_value(points, rate, 0.5 / row["benign_test_rows"]),
                    np.mean(nominal["detection_rates"]),
                    nominal["false_alert_rate"],
                ]
            )
        values.append(read)
    return np.mean(values, axis=0)


def interval(gains: TargetGains) -> NDArray[np.float64]:
    rng = np.random.default_rng(314159)
    samples = np.zeros(10000)
    for dataset in DATASETS:
        obs = [
            gain
            for (_, ds, _), gain in sorted(gains.items(), key=lambda item: item[0][2])
            if ds == dataset
        ]
        if obs:
            samples += rng.choice(obs, (10000, len(obs))).sum(axis=1) / len(gains)
    return np.quantile(samples, [0.025, 0.975])


def percent(value: float | str, digits: int = 2) -> str:
    rounded = f"{100 * float(value):.{digits}f}"
    return f"{0:.{digits}f}" if float(rounded) == 0 else rounded


def rows_file(name: str, rows: list[list[str | int]]) -> None:
    text = (
        "\n".join(" & ".join(map(str, row)) + r" \\" for row in rows) + "\n" + r"\bottomrule" + "\n"
    )
    (MANUSCRIPT / "tables" / f"{name}.tex").write_text(text)


def checked_tables(grouped: Campaign) -> GainsByCell:
    gains_by_cell: GainsByCell = {}
    external, nominal, primary = [], [], []
    for fresh in (False, True):
        official = table("fixed-fpr-comparison", fresh)
        for alpha, n in CELLS:
            cohort = {
                key: s
                for (conf, a, b, key), s in grouped.items()
                if (conf, a, b) == (fresh, alpha, n)
            }
            assert len(cohort) == (5 if fresh else 58)
            for method, name in METHODS.items():
                for rate_label, rate in [
                    ("0.5 alpha", alpha / 2),
                    ("alpha", alpha),
                    ("2 alpha", 2 * alpha),
                ]:
                    results = {
                        k: target_statistics(s, method, rate, alpha) for k, s in cohort.items()
                    }
                    gains = {k: v[0] - v[3] for k, v in results.items() if np.isfinite(v[0] + v[3])}
                    row = next(
                        r
                        for r in official
                        if (
                            float(r["alpha"]),
                            int(r["local_rows"]),
                            r["comparator"],
                            r["fpr_level"],
                        )
                        == (alpha, n, name, rate_label)
                    )
                    assert len(gains) == int(row["matched_targets"])
                    if not gains:
                        continue
                    lo, hi = interval(gains)
                    delta = np.mean(list(gains.values()))
                    observed = [np.mean([results[k][i] for k in gains]) for i in (0, 3)]
                    fields = (
                        "pace_detection_at_level",
                        "comparator_detection_at_level",
                        "detection_difference_matched",
                        "matched_lower",
                        "matched_upper",
                    )
                    for field, value in zip(fields, (*observed, delta, lo, hi), strict=True):
                        assert abs(value - float(row[field])) < 5.1e-7, (name, field, value, row)
                    if fresh or rate_label != "alpha":
                        continue
                    columns = [
                        f"{int(alpha * 100)}",
                        str(n),
                        len(gains),
                        *map(percent, observed),
                        percent(delta),
                        f"[{percent(lo)}, {percent(hi)}]",
                    ]
                    harm = sum(g < -0.01 for g in gains.values())
                    severe = sum(g < -0.05 for g in gains.values())
                    if method == MATCH:
                        primary.append(columns)
                        gains_by_cell[alpha, n] = gains
                    else:
                        external.append(
                            [
                                {"KITNET": "KitNET", "DIOT": r"D\"IoT", "MCDE": "MCDE"}[method],
                                *columns,
                                f"{harm}/{severe}",
                            ]
                        )
                    if method == MATCH:
                        means = np.mean(list(results.values()), axis=0)
                        nominal.append([int(alpha * 100), n, *map(percent, means[[1, 4, 2, 5]])])
    rows_file("primary", primary)
    rows_file("external", external)
    rows_file("nominal", nominal)
    return gains_by_cell


def finish(fig: Figure, name: str) -> None:
    fig.savefig(
        MANUSCRIPT / "figures" / f"{name}.pdf",
        bbox_inches="tight",
        metadata={"CreationDate": None, "ModDate": None},
    )
    plt.close(fig)


def primary_gains(gains: GainsByCell) -> None:
    fig, ax = plt.subplots(figsize=(3.55, 2.04))
    fig.subplots_adjust(left=0.23, right=0.84, bottom=0.22, top=0.86)
    eligible = len(table("census"))
    for row, cell in enumerate(CELLS):
        obs = gains[cell]
        estimate = 100 * np.mean(list(obs.values()))
        low, high = 100 * interval(obs)
        ax.errorbar(
            estimate,
            row,
            xerr=[[estimate - low], [high - estimate]],
            fmt="o",
            color=COLORS[0],
            ms=4.3,
            lw=1.4,
            capsize=2.1,
            zorder=3,
        )
        ax.text(
            1.13,
            row,
            f"{len(obs)}/{eligible}",
            transform=ax.get_yaxis_transform(),
            ha="center",
            va="center",
        )
    ax.axvline(0, color=".37", linestyle="--", lw=0.85)
    ax.set(
        xlim=(-0.25, 5.65),
        ylim=(3.48, -0.5),
        xticks=range(6),
        xlabel="Matched TPR gain (percentage points)",
    )
    ax.set_yticks(range(len(CELLS)), [f"{f:.0%}, {n}" for f, n in CELLS])
    ax.tick_params(axis="y", length=0, pad=6)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=".89", lw=0.55)
    ax.set_axisbelow(True)
    ax.text(-0.14, 1.06, r"FPR, $N$", transform=ax.transAxes, ha="center", weight="bold")
    ax.text(1.13, 1.06, "Targets", transform=ax.transAxes, ha="center", weight="bold")
    ax.text(0.07, 1.06, "Zero gain", transform=ax.transAxes, color=".33", fontsize=7.1)
    finish(fig, "primary-gains")


def target_gain_plot(gains: GainsByCell) -> None:
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.64), sharey=True, sharex=True)
    fig.subplots_adjust(left=0.115, right=0.985, bottom=0.23, top=0.88, wspace=0.16)
    all_gains = [100 * value for cell in gains.values() for value in cell.values()]
    x_min = min(-2, np.floor(min(all_gains)) - 1)
    x_max = max(42, np.ceil(max(all_gains)) + 2)
    for (f, n), ax in zip(CELLS, axes, strict=True):
        for i, stratum in enumerate(STRATA):
            values = np.sort([100 * v for (st, _, _), v in gains[f, n].items() if st == stratum])
            if i % 2 == 0:
                ax.axhspan(i - 0.5, i + 0.5, color=".965", lw=0, zorder=0)
            if not values.size:
                continue
            offsets = np.linspace(-0.28, 0.10, values.size) if values.size > 1 else [-0.06]
            color = COLORS[int(stratum == "TON_IOT")]
            ax.scatter(
                values,
                i + np.asarray(offsets),
                s=9.5,
                alpha=0.78,
                color=color,
                linewidths=0,
                zorder=3,
            )
            ax.scatter(
                values.mean(),
                i + 0.24,
                s=19,
                marker="D",
                facecolor="white",
                edgecolor=color,
                linewidth=0.8,
                zorder=4,
            )
        ax.axvline(0, color=".35", lw=0.75, linestyle="--", zorder=1)
        ax.set(xlim=(x_min, x_max), xticks=[0, 10, 20, 30, 40], title=f"{f:.0%} FPR, $N={n}$")
        ax.tick_params(axis="y", length=0, pad=4)
        ax.spines["left"].set_visible(False)
    axes[0].set_yticks(range(len(SHORT)), SHORT)
    axes[0].set_ylim(len(SHORT) - 0.55, -0.55)
    fig.supxlabel("Matched TPR gain (percentage points)", y=0.10, fontsize=8.7)
    fig.legend(
        handles=[
            Line2D([], [], marker="o", ls="none", ms=3.1, color=".29", label="Target"),
            Line2D(
                [],
                [],
                marker="D",
                ls="none",
                ms=3.6,
                mfc="white",
                color=".29",
                label="Stratum mean",
            ),
        ],
        loc="lower center",
        bbox_to_anchor=(0.55, -0.029),
        frameon=False,
        ncol=2,
    )
    finish(fig, "target-gains")


def false_alert_plot() -> None:
    records = table("targets")
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.81), sharey=True)
    fig.subplots_adjust(left=0.103, right=0.985, bottom=0.245, top=0.90, wspace=0.10)
    for alpha, ax in zip((0.01, 0.05), axes, strict=True):
        inset = ax.inset_axes([0.48, 0.13, 0.50, 0.55])
        inset.set_facecolor("white")
        for margin in inset.spines.values():
            margin.set_visible(True)
            margin.set(color=".70", linewidth=0.55)
        for i, n in enumerate((100, 400)):
            values = sorted(
                100 * float(r["pace_nominal_false_alert"])
                for r in records
                if (float(r["alpha"]), int(r["local_rows"])) == (alpha, n)
            )
            step_x = [0, *values, 70]
            step_y = [0, *(np.arange(1, len(values) + 1) / len(values)), 1]
            for panel in (ax, inset):
                panel.step(
                    step_x,
                    step_y,
                    where="post",
                    label=f"$N={n}$",
                    color=COLORS[i],
                    linestyle=("-", "--")[i],
                    lw=1.3,
                )
        for panel in (ax, inset):
            panel.axvline(alpha * 100, color=".32", lw=1.15, ls=":", zorder=2, label="Nominal")
            panel.grid(axis="y", color=".9", linewidth=0.55)
            panel.set_axisbelow(True)
        inset.set(xlim=(0, 10), ylim=(0, 1.04), xticks=[0, 5, 10], yticks=[0, 0.5, 1])
        inset.tick_params(axis="both", labelsize=8, length=2, pad=2)
        inset.set_title("0-10% detail", fontsize=8, pad=3)
        ax.set(
            title=f"Nominal budget {alpha:.0%}",
            xlim=(0, 70),
            ylim=(0, 1.04),
            xticks=[0, 10, 20, 30, 40, 50, 60, 70],
            yticks=[0, 0.25, 0.5, 0.75, 1],
        )
    axes[0].set_ylabel("Fraction of targets")
    fig.supxlabel("Realized target FPR (%)", y=0.105, fontsize=8.7)
    fig.legend(
        *axes[0].get_legend_handles_labels(),
        loc="lower center",
        bbox_to_anchor=(0.55, -0.024),
        frameon=False,
        ncol=3,
    )
    finish(fig, "false-alert-distribution")


def budget_scaling_plot() -> None:
    records = table("scaling")
    fig, axes = plt.subplots(1, 3, figsize=(7.15, 2.8), sharey=True)
    fig.subplots_adjust(left=0.10, right=0.985, bottom=0.23, top=0.76, wspace=0.19)
    cohorts = ("universal_robustness", "broad_scaling", "high_resource")
    for kind, ax in zip(cohorts, axes, strict=True):
        support = []
        for i, f in enumerate((0.01, 0.05)):
            data = sorted(
                (
                    r
                    for r in records
                    if r["analysis"] == kind
                    and float(r["alpha"]) == f
                    and r["cohort"] == "targets supported at every budget"
                ),
                key=lambda r: int(r["local_rows"]),
            )
            support.append(data[0]["supported_targets"])
            x = np.arange(len(data)) + (i - 0.5) * 0.15
            gain = np.array([100 * float(r["gain"]) for r in data])
            low = np.array([100 * float(r["lower"]) for r in data])
            high = np.array([100 * float(r["upper"]) for r in data])
            ax.errorbar(
                x,
                gain,
                [gain - low, high - gain],
                capsize=2,
                color=COLORS[i],
                marker=("o", "s")[i],
                ls=("-", "--")[i],
                ms=3.5,
                lw=1.1,
                label=f"{f:.0%} realized FPR",
            )
        ax.axhline(0, color=".35", lw=0.8, linestyle=":", zorder=1)
        ax.set_xticks(range(len(data)), [f"{int(r['local_rows']):,}" for r in data])
        ax.set(xlim=(-0.29, len(data) - 0.71), ylim=(-0.42, 5.82), yticks=range(6))
        ax.text(
            0.5,
            1.24,
            f"{data[0]['targets']} eligible targets",
            transform=ax.transAxes,
            ha="center",
            weight="bold",
        )
        ax.text(
            0.5,
            1.04,
            f"Supported targets\n1% FPR = {support[0]}; 5% FPR = {support[1]}",
            transform=ax.transAxes,
            ha="center",
            color=".25",
            fontsize=8,
            linespacing=1.13,
        )
        ax.grid(axis="y", color=".9", linewidth=0.55)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Matched TPR gain (pp)")
    fig.supxlabel("Benign rows used for local fitting", y=0.095, fontsize=8.7)
    fig.legend(
        *axes[0].get_legend_handles_labels(),
        loc="lower center",
        bbox_to_anchor=(0.55, -0.04),
        frameon=False,
        ncol=2,
        handler_map={ErrorbarContainer: HandlerErrorbar(xerr_size=0.6, yerr_size=0.45)},
    )
    finish(fig, "budget-scaling")


def architecture() -> None:
    fig, ax = plt.subplots(figsize=(7.23, 3.60))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 7.23), ylim=(0, 3.60))
    ax.axis("off")
    text_color = "#17242b"
    edge = "#67757c"
    peer_fill, bank_fill, anchor_fill = "#e3eff5", "#f5e8dd", "#eaf0e7"
    neutral = "#f1f3f4"

    def box(
        x: float,
        y: float,
        width: float,
        height: float,
        title: str,
        details: str = "",
        fill: str = neutral,
    ) -> None:
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                width,
                height,
                boxstyle="round,pad=0,rounding_size=.045",
                facecolor=fill,
                edgecolor=edge,
                linewidth=0.75,
                zorder=2,
            )
        )
        ax.text(
            x + 0.08,
            y + height - 0.077 if details else y + height / 2,
            title,
            ha="left",
            va="top" if details else "center",
            color=text_color,
            weight="bold",
            fontsize=8.0,
            zorder=3,
        )
        if details:
            ax.text(
                x + 0.08,
                y + height - 0.23,
                details,
                ha="left",
                va="top",
                color=text_color,
                fontsize=7.15,
                linespacing=1.18,
                zorder=3,
            )

    def arrow(*points: tuple[float, float]) -> None:
        if len(points) > 2:
            ax.plot(*zip(*points[:-1], strict=True), color=edge, linewidth=0.72, zorder=1)
        ax.annotate(
            "",
            xy=points[-1],
            xytext=points[-2],
            zorder=4,
            arrowprops=dict(
                arrowstyle="-|>",
                lw=0.72,
                color=edge,
                shrinkA=0,
                shrinkB=0,
                mutation_scale=8,
            ),
        )

    for x, title in (
        (0.05, "Preparation"),
        (1.66, "Target evidence"),
        (5.50, "Channel calibration"),
    ):
        ax.text(
            x, 3.48, title, ha="left", va="center", weight="bold", fontsize=9.25, color=text_color
        )
    box(
        0.05,
        2.79,
        1.39,
        0.54,
        "Fixed peer models",
        "Shared standardization\nSeparate supervised fits",
    )
    box(
        0.05,
        1.86,
        1.39,
        0.72,
        "Benign target roles",
        "$T_N$  local model fitting\n$R$  score references\n$C$  threshold calibration",
    )
    box(
        1.66,
        2.79,
        1.91,
        0.54,
        "Peer evidence vector",
        r"Transform margins with $R$" "\n" r"$\mathbf{e}(x)=(e_1(x),\ldots,e_K(x))$",
        peer_fill,
    )
    box(
        2.13,
        2.04,
        1.44,
        0.57,
        "Local feature scores",
        r"Fit score models on $T_N$" "\n" r"Transform scores with $R$",
        anchor_fill,
    )
    branch_x, branch_width = 3.80, 1.54
    cutoff_x, cutoff_width = 5.50, 1.67
    branches = (
        (
            2.79,
            "Peer channel",
            r"$K$ distinct peer scores",
            "Peer thresholds",
            r"$K$ thresholds, budget $B_P$",
            peer_fill,
        ),
        (
            2.04,
            "Local anomaly anchor",
            "Mean of six scores",
            "Anchor threshold",
            r"One threshold, budget $B_A$",
            anchor_fill,
        ),
        (
            1.18,
            "Auxiliary expert bank",
            r"Three feature, two rarity,"
            "\n"
            r"one peer-response score"
            "\n"
            r"Map rarity/response with $R$",
            "Auxiliary thresholds",
            r"Six thresholds, budget $B_B$",
            bank_fill,
        ),
    )
    for y, title, details, cutoff, budget, fill in branches:
        height = 0.64 if fill == bank_fill else 0.54
        box(branch_x, y, branch_width, height, title, details, fill)
        box(cutoff_x, y, cutoff_width, height, cutoff, budget, fill)
        midpoint = y + height / 2
        arrow((branch_x + branch_width, midpoint), (cutoff_x, midpoint))

    arrow((1.44, 3.06), (1.66, 3.06))
    arrow((3.57, 3.06), (branch_x, 3.06))
    arrow((3.57, 2.38), (branch_x, 2.38))
    arrow((3.57, 2.18), (3.67, 2.18), (3.67, 1.59), (branch_x, 1.59))
    ax.text(
        3.56,
        1.89,
        "Three shared\nindividual scores",
        ha="right",
        va="top",
        fontsize=7.05,
        color=text_color,
        linespacing=1.12,
    )
    arrow((1.79, 2.79), (1.79, 1.33), (branch_x, 1.33))
    ax.text(
        1.91,
        1.41,
        r"Fit response forest on $\mathbf{e}(T_N)$",
        ha="left",
        va="bottom",
        fontsize=7.05,
        color=text_color,
    )
    ax.text(
        4.24,
        1.09,
        "Share each channel budget across its experts.\n"
        "Choose a separate multiplier using joint fold\n"
        "exceedances, then refit thresholds on all of $C$.",
        va="top",
        fontsize=7.15,
        linespacing=1.10,
        color=text_color,
    )

    ax.plot([0.05, 7.17], [0.721, 0.721], color=".72", lw=0.65)
    ax.text(
        0.05,
        0.608,
        "Inference with fixed models, references, and thresholds",
        va="center",
        weight="bold",
        fontsize=9.25,
        color=text_color,
    )
    items = [
        (0.05, 1.07, "Prepared input", "Feature record"),
        (1.28, 1.05, "Shared scaling", ""),
        (2.49, 1.55, "Fixed scoring", "Peer and local models\nStored references"),
        (4.20, 1.35, "Three decisions", "Strict exceedance"),
        (5.71, 1.46, "Logical OR", "Intrusion alert"),
    ]
    for index, (x, width, title, details) in enumerate(items):
        box(x, 0.04, width, 0.47, title, details)
        if index < len(items) - 1:
            arrow((x + width, 0.275), (items[index + 1][0], 0.275))
    finish(fig, "architecture")


def data_partitions() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 1.91))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    ax.set(xlim=(0, 7.2), ylim=(0, 1.91))
    ax.axis("off")
    edge = "#687782"
    ink = "#17242b"
    start, span = 1.38, 5.76

    def block(x: float, y: float, width: float, first: str, second: str, color: str) -> None:
        ax.add_patch(
            Rectangle((x, y), width, 0.46, facecolor=color, edgecolor=edge, lw=0.72, zorder=1)
        )
        if first:
            ax.text(
                x + width / 2,
                y + 0.30,
                first,
                ha="center",
                va="center",
                color=ink,
                fontsize=8.05,
                weight="bold",
            )
        if second:
            ax.text(
                x + width / 2, y + 0.125, second, ha="center", va="center", color=ink, fontsize=7.3
            )

    ax.text(
        0.05, 1.45, "Benign rows", ha="left", va="center", color=ink, weight="bold", fontsize=8.7
    )
    ax.text(
        0.05,
        0.54,
        "Eligible attack\ncapture",
        ha="left",
        va="center",
        color=ink,
        weight="bold",
        fontsize=8.7,
        linespacing=1.12,
    )
    training_width = 0.4 * span
    block(start, 1.22, training_width, r"Training $T$ (40%)", "", "#e3eff5")
    prefix_width = 1.00
    ax.add_patch(
        Rectangle(
            (start, 1.22),
            prefix_width,
            0.21,
            facecolor="#c4dfeb",
            edgecolor=edge,
            lw=0.72,
            zorder=1,
        )
    )
    ax.text(
        start + prefix_width / 2,
        1.325,
        r"Local fit on $T_N$",
        ha="center",
        va="center",
        fontsize=7.3,
        color=ink,
    )
    training_end = start + training_width
    ax.plot(
        [start, start, training_end, training_end],
        [1.185, 1.105, 1.105, 1.185],
        color=edge,
        lw=0.72,
    )
    ax.text(
        start + training_width / 2,
        1.065,
        r"All of $T$ contributes to shared scaling",
        ha="center",
        va="top",
        fontsize=7.3,
        color=ink,
    )
    for i, (label, meaning, fill) in enumerate(
        (
            (r"Reference $R$", "20%", "#eaf0e7"),
            (r"Calibration $C$", "20%", "#f5e8dd"),
            (r"Benign test $H$", "20%", "#f1f3f4"),
        )
    ):
        block(start + training_width + 0.2 * span * i, 1.22, 0.2 * span, label, meaning, fill)
    block(start, 0.30, 0.5 * span, "Earlier half", "Peer supervision", "#e3eff5")
    block(start + 0.5 * span, 0.30, 0.5 * span, "Later half", "Target evaluation", "#f1f3f4")
    ax.annotate(
        "",
        xy=(start + span, 1.80),
        xytext=(start, 1.80),
        arrowprops=dict(arrowstyle="-|>", color=edge, lw=0.65, shrinkA=0, shrinkB=0),
    )
    ax.text(
        start + span / 2,
        1.865,
        "Within-client timestamp order (or source order where unavailable)",
        ha="center",
        va="center",
        fontsize=7.45,
        color=ink,
        bbox=dict(facecolor="white", edgecolor="none", pad=1.0),
    )
    ax.text(
        start + span / 2,
        0.133,
        "Each half contributes its first 10,000 rows at most.",
        ha="center",
        va="center",
        fontsize=7.45,
        color=ink,
    )
    finish(fig, "data-partitions")


def evidence_transform() -> None:
    fig, ax = plt.subplots(figsize=(3.58, 2.38))
    fig.subplots_adjust(left=0.14, right=0.965, bottom=0.19, top=0.85)
    reference = np.array([1, 2, 3, 4])
    color = COLORS[0]
    ax.axvspan(4, 5.47, color=".94", zorder=0)
    for i, (left, right) in enumerate(zip([0.55, *reference[:-1]], reference, strict=True)):
        height = -np.log((5 - i) / 5)
        ax.plot([left, right], [height, height], color=color, linewidth=1.45)
        ax.plot(right, height, "o", color=color, ms=4.2, zorder=4)
        if i:
            ax.plot(left, height, "o", mfc="white", mec=color, ms=4.2, zorder=4)
    z = np.linspace(4, 5.47, 120)
    evidence = np.log(5) + np.log1p((z - 4) / 1.5)
    ax.plot(z, evidence, color=COLORS[1], linewidth=1.45)
    ax.plot(4, np.log(5), "o", mfc="white", mec=COLORS[1], ms=4.2, zorder=4)
    ax.vlines(4, np.log(5 / 2), np.log(5), color=".37", lw=0.85, linestyle="--")
    ax.annotate(
        r"Right limit $\log 5$",
        xy=(4, np.log(5)),
        xytext=(1.73, 1.78),
        fontsize=7.3,
        va="center",
        arrowprops=dict(arrowstyle="-", lw=0.65, color=".35"),
    )
    ax.annotate(
        r"Value at 4, $\log(5/2)$",
        xy=(4, np.log(5 / 2)),
        xytext=(1.43, 1.26),
        fontsize=7.3,
        va="center",
        arrowprops=dict(arrowstyle="-", lw=0.65, color=".35"),
    )
    ax.set(
        xlim=(0.55, 5.47),
        ylim=(-0.10, 2.42),
        xticks=[1, 2, 3, 4, 5],
        yticks=[0, 0.5, 1, 1.5, 2],
        xlabel=r"Raw score $z$",
        ylabel=r"Evidence $E_R(z)$",
    )
    ax.text(
        0.025,
        1.045,
        "Empirical rank",
        transform=ax.transAxes,
        fontsize=7.5,
        color=color,
        weight="bold",
    )
    ax.text(
        0.71,
        1.045,
        "Extension",
        transform=ax.transAxes,
        fontsize=7.5,
        color=COLORS[1],
        weight="bold",
    )
    finish(fig, "evidence-transform")


def operating_points() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.20, 2.96), sharey=True)
    fig.subplots_adjust(left=0.09, right=0.984, bottom=0.245, top=0.90, wspace=0.10)
    records = table("operating-points")
    styles = [
        ("PACE", "PACE", COLORS[0], "-", "o"),
        (METHODS[MATCH], "Mean-local", "#343b40", "--", "s"),
        (METHODS["MCDE"], "MCDE", COLORS[1], "-.", "D"),
        (METHODS["KITNET"], "KitNET", "#885493", ":", "^"),
        (METHODS["DIOT"], "DÏoT", "#457353", (0, (4, 2, 1, 2, 1, 2)), "v"),
    ]
    for n, ax in zip((100, 400), axes, strict=True):
        for method, _, color, line, marker in styles:
            rows = sorted(
                (r for r in records if r["method"] == method and int(r["local_rows"]) == n),
                key=lambda r: float(r["nominal_budget"]),
            )
            x = np.asarray([100 * float(r["false_alert_rate"]) for r in rows])
            y = np.asarray([100 * float(r["detection_rate"]) for r in rows])
            nominal = [
                i for i, row in enumerate(rows) if float(row["nominal_budget"]) in (0.01, 0.05)
            ]
            ax.plot(x, y, linestyle=line, color=color, linewidth=1.25)
            ax.plot(
                x[nominal],
                y[nominal],
                marker=marker,
                ls="none",
                mfc="white",
                mec=color,
                mew=0.85,
                ms=4,
            )
        ax.set(title=f"$N={n}$ local fitting rows", xlim=(0, 12), ylim=(22, 97))
        ax.set_xticks([0, 2, 4, 6, 8, 10, 12])
        for f in (1, 5):
            ax.axvline(f, color=".36", linestyle=":", lw=1.05, zorder=1.8)
        ax.grid(axis="y", color=".90", linewidth=0.55)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Macro TPR (%)")
    fig.supxlabel("Mean realized FPR (%)", y=0.105, fontsize=8.7)
    legend = [
        Line2D(
            [],
            [],
            color=color,
            ls=ls,
            marker=marker,
            ms=3.6,
            linewidth=1.25,
            mfc="white",
            label=label,
        )
        for _, label, color, ls, marker in styles
    ]
    fig.legend(
        handles=legend, loc="lower center", bbox_to_anchor=(0.54, -0.024), frameon=False, ncol=5
    )
    finish(fig, "operating-points")


def additional_tables() -> None:
    variant_rows = []
    fixed = table("fixed-fpr-comparison")
    variants = [
        ("Resolution-triggered anchor collapse", "anchor collapse"),
        ("In-sample block maxima", "with in-sample block-maximum"),
        ("Pooled conformal rank", "pooled conformal-rank"),
        ("Forward-chained calibration", "forward-chaining"),
        ("Without Gaussian bank expert", "without the Gaussian"),
    ]
    for label, fragment in variants:
        cells, supported = [], []
        for alpha, n in CELLS:
            (r,) = [
                row
                for row in fixed
                if row["fpr_level"] == "alpha"
                and float(row["alpha"]) == alpha
                and int(row["local_rows"]) == n
                and fragment.lower() in row["comparator"].lower()
            ]
            estimate = percent(r["detection_difference_matched"])
            lo, hi = float(r["matched_lower"]), float(r["matched_upper"])
            # Preserve the sign of an interval endpoint close to zero.
            digits = 3 if any(0 < abs(bound) < 0.00005 for bound in (lo, hi)) else 2
            cells.append(rf"\({estimate}\ [{percent(lo, digits)},\,{percent(hi, digits)}]\)")
            supported.append(r["matched_targets"])
        if variant_rows:
            label = f"\\addlinespace[3pt]\n{label}"
        variant_rows.extend(([label, *cells], [r"\quad Supported targets", *supported]))
    rows_file("ablation-matched", variant_rows)

    nominal = table("operating-points")
    external_rows = []
    for alpha, n in CELLS:
        values = []
        for method in ("KITNET", "DIOT", "MCDE"):
            (r,) = [
                row
                for row in nominal
                if float(row["nominal_budget"]) == alpha
                and int(row["local_rows"]) == n
                and row["method"] == METHODS[method]
            ]
            values.append(f"{percent(r['detection_rate'])} / {percent(r['false_alert_rate'])}")
        external_rows.append([f"{100 * alpha:.0f}", n, *values])
    rows_file("external-nominal", external_rows)

    neighborhood = []
    for alpha, n in CELLS:
        estimates = []
        for level in ("0.5 alpha", "2 alpha"):
            (r,) = [
                row
                for row in fixed
                if float(row["alpha"]) == alpha
                and int(row["local_rows"]) == n
                and row["fpr_level"] == level
                and row["comparator"] == METHODS[MATCH]
            ]
            gain = percent(r["detection_difference_matched"])
            lo, hi = percent(r["matched_lower"]), percent(r["matched_upper"])
            estimates.append(rf"\({gain}\ [{lo},{hi}]\ ({r['matched_targets']})\)")
        neighborhood.append([f"{100 * alpha:.0f}", n, *estimates])
    rows_file("support-neighborhood", neighborhood)


if __name__ == "__main__":
    plt.rcParams.update(
        {
            "font.size": 8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "pdf.fonttype": 42,
            "axes.titlesize": 9,
        }
    )
    gains = checked_tables(recordings())
    primary_gains(gains)
    target_gain_plot(gains)
    false_alert_plot()
    budget_scaling_plot()
    architecture()
    data_partitions()
    evidence_transform()
    operating_points()
    additional_tables()
