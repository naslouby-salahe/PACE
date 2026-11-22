import numpy as np
from matplotlib.figure import Figure

from pace.core.decision import (
    calibration_block_indices,
    sorted_block_max_threshold,
    sorted_blocks,
)
from pace.reporting.figure_canvas import (
    horizontal_guide,
    legend_outside,
    light_grid,
    primary_panels,
    shaped_figure,
    stratum_ticks,
    swarm,
    vertical_guide,
)
from pace.reporting.metrics import paired_minimum_detectable_effect
from pace.reporting.records import ReportInputs
from pace.types import (
    AlphaLevel,
    BudgetAnalysisKind,
    BudgetGuide,
    CalibrationBlockSize,
    DisplayText,
    FalseAlarmBudget,
    FigureShape,
    LearningSeed,
    PlotFontSize,
    PlotInk,
    PlotLineStyle,
    PlotMarker,
    PlotSpread,
    PlotStroke,
    PointArea,
    PowerCurve,
    ReferenceAnnotation,
    ResolutionIllustration,
    ResolutionSampling,
    Threshold,
)


def power(inputs: ReportInputs) -> Figure:
    protocol = inputs.configuration.protocol_matrix
    sizes = range(PowerCurve.FIRST_SIZE, PowerCurve.END_SIZE)
    figure = shaped_figure(FigureShape.POWER)
    axes = figure.add_subplot(1, 1, 1)
    light_grid(axes)
    for sd in protocol.power.difference_sds:
        axes.plot(
            sizes,
            [paired_minimum_detectable_effect(size, sd, protocol.power) for size in sizes],
            label=DisplayText(f"assumed paired SD {sd}"),
        )
    horizontal_guide(
        axes,
        protocol.power.minimum_meaningful_effect,
        width=PlotStroke.REFERENCE.width,
        label=DisplayText("meaningful effect"),
    )
    observed_gain = DisplayText("observed gain vs same-calibration mean ensemble (nominal α)")
    labeled_observed_gain = False
    for panel in primary_panels(inputs):
        gain = np.mean([item.gain for item in panel.records]).item()
        axes.scatter(
            [len(panel.records)],
            [gain],
            s=PointArea.OBSERVED.size,
            marker=PlotMarker.CROSS,
            color=PlotInk.BLACK,
            label=None if labeled_observed_gain else observed_gain,
        )
        labeled_observed_gain = True
    axes.set_title(
        DisplayText(
            "Observed gains are nominal-α gains, not matched-FPR gains\n"
            f"power {protocol.power.power:.2f}, "
            f"two-sided significance level {protocol.power.significance_level:.2f}"
        )
    )
    axes.set_xlabel("Number of targets")
    axes.set_ylabel("Detection-rate gain\n(minimum detectable / observed)")
    axes.legend(frameon=False, fontsize=PlotFontSize.DENSE.points)
    return figure


def census(inputs: ReportInputs) -> Figure:
    figure = shaped_figure(FigureShape.CENSUS)
    axes = figure.add_subplot(1, 1, 1)
    light_grid(axes)
    ordered = sorted(inputs.training, key=lambda entry: entry.stratum.name)
    for index, item in enumerate(ordered):
        rows = np.asarray([target.training_rows for target in item.targets])
        axes.scatter(
            swarm(index, len(rows), PlotSpread.DIAGNOSTIC_JITTER),
            rows,
            s=PointArea.TARGET.size,
            color=item.stratum.color,
        )
    axes.set_yscale("log")
    stratum_ticks(axes, range(len(inputs.training)), [item.stratum for item in ordered])
    for index, budget in enumerate(inputs.budgets(BudgetAnalysisKind.HIGH_RESOURCE)):
        axes.axhline(
            budget,
            color=PlotInk.BLACK,
            linewidth=PlotStroke.HAIRLINE.width,
            linestyle=PlotLineStyle.DOTTED,
            label="Training budgets" if index == 0 else None,
        )
    axes.set_ylabel("Training-role rows per target")
    legend_outside(axes)
    return figure


def _threshold_curve(
    seed: LearningSeed, block_size: CalibrationBlockSize, budgets: tuple[FalseAlarmBudget, ...]
) -> tuple[Threshold, ...]:
    evidence = np.random.default_rng(seed).pareto(
        ResolutionIllustration.PARETO_SHAPE.number, size=block_size * ResolutionSampling.BLOCKS
    )
    blocks = sorted_blocks(
        tuple(evidence[indices] for indices in calibration_block_indices(evidence.size, block_size))
    )
    return tuple(sorted_block_max_threshold(blocks, budget) for budget in budgets)


def resolution_mechanism(inputs: ReportInputs) -> Figure:
    reserve = inputs.configuration.scientific.reserve_fraction
    block = inputs.configuration.scientific.calibration_block_size
    budgets = tuple(
        np.linspace(
            ResolutionIllustration.BUDGET_MINIMUM.number,
            ResolutionIllustration.BUDGET_MAXIMUM.number,
            ResolutionSampling.BUDGET_POINTS,
        ).tolist()
    )
    figure = shaped_figure(FigureShape.RESOLUTION)
    axes = figure.add_subplot(1, 1, 1)
    light_grid(axes)
    axes.plot(
        budgets,
        _threshold_curve(inputs.configuration.scientific.seed, block, budgets),
        color=PlotInk.CYCLE_0,
        label=DisplayText("Pareto(2.5) illustration of the block-max map"),
    )
    vertical_guide(
        axes,
        1.0 / block,
        style=PlotLineStyle.DOTTED,
        width=PlotStroke.REFERENCE.width,
        label=ReferenceAnnotation.ONE_ALERT_PER_BLOCK.label,
    )
    for alpha, style in zip(AlphaLevel, (PlotLineStyle.DASHED, PlotLineStyle.DASHDOT), strict=True):
        vertical_guide(
            axes,
            BudgetGuide.HALF_LOCAL.budget(alpha, reserve),
            ink=PlotInk.CYCLE_3,
            style=style,
            width=PlotStroke.REFERENCE.width,
            label=BudgetGuide.HALF_LOCAL.text(alpha),
        )
        vertical_guide(
            axes,
            BudgetGuide.LOCAL.budget(alpha, reserve),
            ink=PlotInk.CYCLE_2,
            style=style,
            width=PlotStroke.REFERENCE.width,
            label=BudgetGuide.LOCAL.text(alpha),
        )
    axes.set_xlabel("Calibration budget")
    axes.set_ylabel("Block-max threshold")
    axes.set_title("Synthetic calibration illustration")
    axes.legend(frameon=True, framealpha=1.0, fontsize=PlotFontSize.DENSE.points)
    return figure
