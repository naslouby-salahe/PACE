from collections import defaultdict
from dataclasses import dataclass

import numpy as np
from matplotlib.figure import Figure

from pace.reporting.figure_canvas import (
    legend_outside,
    light_grid,
    new_figure,
    nominal_gain_label,
    panel_figure,
    panel_grid,
    primary_panels,
    stratum_color,
    stratum_legend,
    stratum_ticks,
    wrap_label,
    zero_horizontal,
    zero_vertical,
)
from pace.reporting.records import ReportInputs, TargetRecord, pooled_difference, sensitivity_rows
from pace.reporting.scaling import distinct_cohorts, scaling_points
from pace.reporting.text import bootstrap_interval_text
from pace.types import (
    BudgetAnalysisKind,
    DatasetName,
    DisplayText,
    FigureCount,
    FigureExtent,
    FigureLimit,
    FprLevel,
    LearningSeed,
    LeaveOneOutScope,
    MarkerSize,
    PanelShape,
    PlotFontSize,
    PlotInk,
    PlotLineStyle,
    PlotMarker,
    PlotOpacity,
    PlotPosition,
    PlotSpread,
    PlotStroke,
    PointArea,
    RateDifference,
    SeedPanel,
    StudyStratum,
    UnavailableReading,
)


def headline_gain(inputs: ReportInputs) -> Figure:
    cells = tuple(
        cell
        for cell in (() if inputs.acceptance is None else inputs.acceptance.cells)
        if cell.kind is BudgetAnalysisKind.UNIVERSAL_PRIMARY
    )
    figure = new_figure(
        FigureLimit.HEADLINE_WIDTH.size,
        FigureLimit.LISTING_BASE_HEIGHT.size + FigureLimit.HEADLINE_ROW_HEIGHT.size * len(cells),
    )
    axes = figure.add_subplot(1, 1, 1)
    light_grid(axes)
    position = 0.0
    labels: list[DisplayText] = []
    ticks: list[PlotPosition] = []
    for cell in cells:
        level = next(item for item in cell.levels if item.level is FprLevel.ALPHA)
        gain, interval = level.gain, level.interval
        if gain is not None and interval is not None:
            axes.errorbar(
                gain,
                position,
                xerr=[[gain - interval.lower_bound], [interval.upper_bound - gain]],
                fmt=PlotMarker.CIRCLE,
                color=PlotInk.CYCLE_0,
                capsize=PlotStroke.ERROR_CAP.width,
            )
        labels.append(
            DisplayText(
                f"α = {cell.alpha.fraction}, N = {cell.local_training_rows} "
                f"({level.matched_targets}/{cell.target_count} supported)"
                + (
                    f" — {UnavailableReading.NOT_AVAILABLE}"
                    if gain is None or interval is None
                    else ""
                )
            )
        )
        ticks.append(position)
        position -= 1.0
    zero_vertical(axes)
    axes.set_yticks(ticks, labels, fontsize=PlotFontSize.DENSE.points)
    axes.set_title("PACE vs same-calibration mean-ensemble local branch")
    interval_text = bootstrap_interval_text(inputs.configuration.reporting.confidence_level)
    axes.set_xlabel(f"Detection-rate gain at realised FPR = α ({interval_text})\nN = training rows")
    return figure


def target_gains(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.NARROW_SHORT, panels)
    for panel, axes in panel_grid(figure, panels):
        ordered = sorted(panel.records, key=lambda item: item.gain)
        axes.scatter(
            range(len(ordered)),
            [item.gain for item in ordered],
            c=[stratum_color(item) for item in ordered],
            s=PointArea.TARGET.size,
        )
        zero_horizontal(axes)
        axes.set_xlabel("Target (sorted by gain)")
        axes.set_ylabel(nominal_gain_label())
    stratum_legend(figure, panels)
    return figure


def stratum_gains(inputs: ReportInputs) -> Figure:
    settings = inputs.configuration.reporting
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.NARROW_TALL, panels)
    for panel, axes in panel_grid(figure, panels):
        grouped: dict[StudyStratum, list[TargetRecord]] = defaultdict(list)
        for record in panel.records:
            grouped[record.stratum].append(record)
        strata = sorted(grouped, key=lambda item: item.name)
        for index, stratum in enumerate(strata):
            gain, interval = pooled_difference(tuple(grouped[stratum]), lambda r: r.gain, settings)
            axes.bar(index, gain, color=stratum.color)
            axes.errorbar(
                index,
                gain,
                yerr=[[gain - interval.lower_bound], [interval.upper_bound - gain]],
                color=PlotInk.BLACK,
                capsize=PlotStroke.ERROR_CAP.width,
            )
        stratum_ticks(axes, range(len(strata)), strata)
        axes.set_ylabel(
            "Detection-rate gain vs\nsame-calibration mean ensemble\n"
            f"(nominal α; {bootstrap_interval_text(settings.confidence_level)})"
        )
        zero_horizontal(axes)
    return figure


def ablations(inputs: ReportInputs) -> Figure:
    settings = inputs.configuration.reporting
    arms = inputs.ablation_arms()
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_TALL, panels)
    for panel, axes in panel_grid(figure, panels):
        for index, arm in enumerate(arms):
            gain, interval = pooled_difference(
                panel.records, lambda r, arm=arm: r.pace.detection - r.arm(arm).detection, settings
            )
            axes.barh(index, gain, color=PlotInk.CYCLE_0)
            axes.errorbar(
                gain,
                index,
                xerr=[[gain - interval.lower_bound], [interval.upper_bound - gain]],
                color=PlotInk.BLACK,
                capsize=PlotStroke.ERROR_CAP.width,
            )
        axes.set_yticks(
            range(len(arms)),
            [wrap_label(arm.display_label, FigureCount.ARM_LABEL_CHARACTERS) for arm in arms],
            fontsize=PlotFontSize.DENSE.points,
        )
        zero_vertical(axes)
        axes.set_xlabel(
            "PACE detection rate minus arm (nominal α)\n"
            f"({bootstrap_interval_text(settings.confidence_level)})"
        )
    return figure


@dataclass(frozen=True, slots=True)
class _ScalingStyle:
    ink: PlotInk
    marker: PlotMarker
    line: PlotLineStyle
    size: FigureExtent


def _scaling_style(kind: BudgetAnalysisKind) -> _ScalingStyle:
    match kind:
        case BudgetAnalysisKind.UNIVERSAL_PRIMARY:
            return _ScalingStyle(
                PlotInk.CYCLE_0, PlotMarker.CIRCLE, PlotLineStyle.SOLID, MarkerSize.PRIMARY.points
            )
        case BudgetAnalysisKind.UNIVERSAL_ROBUSTNESS:
            return _ScalingStyle(
                PlotInk.CYCLE_1,
                PlotMarker.SQUARE,
                PlotLineStyle.DASHED,
                MarkerSize.ROBUSTNESS.points,
            )
        case BudgetAnalysisKind.BROAD_SCALING:
            return _ScalingStyle(
                PlotInk.CYCLE_2,
                PlotMarker.TRIANGLE,
                PlotLineStyle.DASHDOT,
                MarkerSize.BROAD.points,
            )
        case BudgetAnalysisKind.HIGH_RESOURCE:
            return _ScalingStyle(
                PlotInk.CYCLE_3,
                PlotMarker.DIAMOND,
                PlotLineStyle.DOTTED,
                MarkerSize.HIGH_RESOURCE.points,
            )


def budget_scaling(inputs: ReportInputs) -> Figure:
    settings = inputs.configuration.reporting
    points = scaling_points(inputs)
    alphas = inputs.alphas()
    cohorts = distinct_cohorts(points)
    figure = new_figure(
        FigureLimit.SCALING_PANEL_WIDTH.size * len(alphas) + FigureLimit.SCALING_MARGIN.size,
        FigureLimit.SCALING_PANEL_HEIGHT.size * len(cohorts),
    )
    for row, cohort in enumerate(cohorts):
        for column, alpha in enumerate(alphas):
            axes = figure.add_subplot(len(cohorts), len(alphas), row * len(alphas) + column + 1)
            axes.set_title(DisplayText(f"α = {alpha.fraction}\n{cohort.label}"))
            light_grid(axes)
            for kind in BudgetAnalysisKind:
                style = _scaling_style(kind)
                chosen = sorted(
                    (
                        point
                        for point in points
                        if point.kind is kind
                        and point.alpha is alpha
                        and point.cohort is cohort
                        and point.gain is not None
                        and point.interval is not None
                    ),
                    key=lambda point: point.rows,
                )
                if not chosen:
                    continue
                rows = [point.rows for point in chosen]
                gains = [point.gain for point in chosen if point.gain is not None]
                bounds = [point.interval for point in chosen if point.interval is not None]
                axes.plot(
                    rows,
                    gains,
                    color=style.ink,
                    marker=style.marker,
                    linestyle=style.line,
                    markersize=style.size,
                    markerfacecolor=PlotInk.NONE,
                    label=DisplayText(
                        f"{kind.title} ({chosen[0].target_count} "
                        f"{'target' if chosen[0].target_count == 1 else 'targets'})"
                    ),
                )
                axes.fill_between(
                    rows,
                    [item.lower_bound for item in bounds],
                    [item.upper_bound for item in bounds],
                    color=style.ink,
                    alpha=PlotOpacity.BAND.alpha,
                )
            axes.set_xscale("log")
            zero_horizontal(axes)
            axes.set_xlabel("Local training rows")
            axes.set_ylabel(
                "Matched-FPR detection-rate gain\n"
                "PACE − same-calibration comparator\n"
                f"({bootstrap_interval_text(settings.confidence_level)} bands)"
            )
    return figure


def _seed_gain(
    records: tuple[TargetRecord, ...], seed: LearningSeed, excluded: DatasetName | None
) -> RateDifference:
    return np.mean(
        [
            item.difference
            for record in records
            if record.target.dataset is not excluded
            for item in record.seed_gains
            if item.seed == seed
        ]
    ).item()


def seed_stability(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.NARROW_SHORT, panels)
    seeds = inputs.store.seeds()
    for panel, axes in panel_grid(figure, panels):
        for panel_series in SeedPanel:
            excluded = panel_series.excluded_dataset
            if excluded is not None and all(
                record.target.dataset is not excluded for record in panel.records
            ):
                continue
            values = [
                _seed_gain(panel.records, seed, panel_series.excluded_dataset) for seed in seeds
            ]
            axes.plot(
                range(len(seeds)),
                values,
                marker=PlotMarker.CIRCLE,
                color=panel_series.ink,
                label=panel_series.label,
            )
        axes.set_xticks(range(len(seeds)), [f"{seed}" for seed in seeds])
        zero_horizontal(axes)
        axes.set_xlabel("Learning seed")
        axes.set_ylabel(nominal_gain_label())
        legend_outside(axes)
    return figure


def sensitivity(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_MEDIUM, panels)
    for panel, axes in panel_grid(figure, panels):
        grouped = {
            LeaveOneOutScope.STRATUM: sensitivity_rows(
                panel.records, lambda record: DisplayText(record.stratum.name)
            ),
            LeaveOneOutScope.TARGET: sensitivity_rows(
                panel.records, lambda record: DisplayText(record.target.name)
            ),
        }
        scopes = tuple(scope for scope in LeaveOneOutScope if grouped[scope])
        for scope in scopes:
            points = grouped[scope]
            axes.scatter(
                [scope.position] * len(points),
                [gain for _, gain in points],
                s=scope.marker_area,
                color=scope.ink,
                alpha=scope.opacity,
            )
        positions = [scope.position for scope in scopes]
        axes.set_xticks(positions, [scope.axis_label for scope in scopes])
        if positions:
            axes.set_xlim(
                min(positions) - PlotSpread.AXIS_MARGIN.extent,
                max(positions) + PlotSpread.AXIS_MARGIN.extent,
            )
        if len(scopes) < len(LeaveOneOutScope):
            axes.set_title(f"{panel.title}\nLeave-one-stratum-out not available\n(single corpus)")
        zero_horizontal(axes)
        axes.set_ylabel(nominal_gain_label())
    return figure
