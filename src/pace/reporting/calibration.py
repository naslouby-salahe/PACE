from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from itertools import combinations, cycle

import numpy as np
from matplotlib.figure import Figure

from pace.reporting.figure_canvas import legend_beside, light_grid, shaped_figure
from pace.reporting.operating import (
    ResultCell,
    curve_of,
    point_at,
    point_detection,
    unique_results,
)
from pace.reporting.records import ReportInputs, ResultTable, count, number
from pace.types import (
    AlphaLevel,
    BudgetAnalysisKind,
    CalibrationMode,
    CalibrationReportThreshold,
    CalibrationScenario,
    ColumnHeading,
    DetectionRate,
    DetectorCount,
    DisplayText,
    FalseAlarmBudget,
    FalseAlertRate,
    FigureLimit,
    FigureShape,
    LocalTrainingRowCount,
    OperatingMethod,
    PlotFontSize,
    PlotInk,
    PlotLineStyle,
    PlotStroke,
    SensitivityRecord,
    SeriesStyle,
    TableName,
    TargetPerformance,
)


def calibration_sensitivity_table(records: tuple[SensitivityRecord, ...]) -> ResultTable:
    rows = tuple(
        (
            item.scenario.display_label,
            DisplayText(item.mode.name),
            count(item.rows),
            count(item.experts),
            DisplayText(f"{item.tier_budget}"),
            count(item.replicates),
            number(item.mean_false_alert),
            number(item.budget_ratio),
            number(item.mean_detection),
        )
        for item in records
    )
    return ResultTable(
        TableName.CALIBRATION_SENSITIVITY,
        (
            ColumnHeading.SCENARIO,
            ColumnHeading.METHOD,
            ColumnHeading.CALIBRATION_ROWS,
            ColumnHeading.EXPERT_COUNT,
            ColumnHeading.NOMINAL_BUDGET,
            ColumnHeading.REPLICATES,
            ColumnHeading.FALSE_ALERT_RATE,
            ColumnHeading.BUDGET_RATIO,
            ColumnHeading.DETECTION_RATE,
        ),
        rows,
    )


def calibration_sensitivity(inputs: ReportInputs) -> Figure:
    return calibration_sensitivity_figure(inputs.sensitivity)


def _sensitivity_series(
    records: tuple[SensitivityRecord, ...],
    scenario: CalibrationScenario,
    mode: CalibrationMode,
    budget: FalseAlarmBudget,
    experts: DetectorCount,
) -> list[SensitivityRecord]:
    return sorted(
        (
            item
            for item in records
            if item.scenario is scenario
            and item.mode is mode
            and item.tier_budget == budget
            and item.experts == experts
        ),
        key=lambda item: item.rows,
    )


def calibration_sensitivity_figure(records: tuple[SensitivityRecord, ...]) -> Figure:
    figure = shaped_figure(FigureShape.CALIBRATION)
    figure.suptitle("Synthetic calibration study")
    if not records:
        figure.add_subplot(1, 1, 1).set_title("No calibration study was recorded")
        return figure
    budget = min(item.tier_budget for item in records)
    experts = max(item.experts for item in records)
    for index, scenario in enumerate(CalibrationScenario, start=1):
        axes = figure.add_subplot(2, 2, index)
        axes.set_title(scenario.display_label)
        light_grid(axes)
        axes.set_xscale("log")
        axes.set_yscale("log")
        for mode, style in zip(CalibrationMode, cycle(SeriesStyle), strict=False):
            selected = _sensitivity_series(records, scenario, mode, budget, experts)
            if selected:
                axes.plot(
                    [item.rows for item in selected],
                    [max(item.budget_ratio, FigureLimit.RATIO_FLOOR.size) for item in selected],
                    marker=style.marker,
                    markersize=style.size,
                    linestyle=style.line,
                    linewidth=style.width,
                    label=mode.display_label,
                )
        vertical = PlotInk.BLACK
        axes.axhline(
            1.0,
            color=vertical,
            linewidth=PlotStroke.REFERENCE.width,
            linestyle=PlotLineStyle.DASHED,
            label="FPR equals budget",
        )
        axes.set_xlabel("Calibration rows")
        axes.set_ylabel(f"Realised FPR / budget\n({experts} experts, tier {budget}; floor 10⁻⁴)")
    coinciding = _coinciding_modes(records, budget, experts)
    if coinciding is not None:
        figure.supxlabel(
            "Coinciding series are drawn on top of one another: "
            + " = ".join(mode.display_label for mode in (coinciding.first, coinciding.second))
            + ".",
            fontsize=PlotFontSize.NOTE.points,
        )
    legend_beside(figure)
    return figure


@dataclass(frozen=True, slots=True)
class _CoincidingModes:
    first: CalibrationMode
    second: CalibrationMode


def _coinciding_modes(
    records: tuple[SensitivityRecord, ...], budget: FalseAlarmBudget, experts: DetectorCount
) -> _CoincidingModes | None:
    series = {
        mode: tuple(
            (scenario, item.rows, item.budget_ratio)
            for scenario in CalibrationScenario
            for item in _sensitivity_series(records, scenario, mode, budget, experts)
        )
        for mode in CalibrationMode
    }
    for first, second in combinations(CalibrationMode, 2):
        if series[first] and series[first] == series[second]:
            return _CoincidingModes(first, second)
    return None


@dataclass(frozen=True, slots=True)
class _VariantKey:
    alpha: AlphaLevel
    rows: LocalTrainingRowCount
    method: OperatingMethod


@dataclass(frozen=True, slots=True)
class _VariantPoint:
    detection: DetectionRate
    false_alert: FalseAlertRate
    ensemble: DetectionRate


def _cohort_results(inputs: ReportInputs) -> Iterator[tuple[ResultCell, TargetPerformance]]:
    cohort = inputs.cohort(BudgetAnalysisKind.UNIVERSAL_PRIMARY)
    budgets = inputs.budgets(BudgetAnalysisKind.UNIVERSAL_PRIMARY)
    for cell, targets in unique_results(inputs.performances).items():
        if cell.rows not in budgets:
            continue
        for target, seeds in targets.items():
            if target in cohort:
                yield from ((cell, result) for result in seeds)


def _result_points(
    result: TargetPerformance, alpha: AlphaLevel
) -> list[tuple[OperatingMethod, _VariantPoint]]:
    reference = curve_of(result, OperatingMethod.MEAN_ENSEMBLE_BLOCK_MAXIMUM)
    if reference is None:
        return []
    ensemble = point_detection(point_at(reference, alpha.fraction))
    points = [(curve.method, point_at(curve, alpha.fraction)) for curve in result.curves]
    return [
        (method, _VariantPoint(point_detection(point), point.false_alert_rate, ensemble))
        for method, point in points
    ]


def _method_points(inputs: ReportInputs) -> dict[_VariantKey, list[_VariantPoint]]:
    gathered: dict[_VariantKey, list[_VariantPoint]] = defaultdict(list)
    for cell, result in _cohort_results(inputs):
        for method, point in _result_points(result, cell.alpha):
            gathered[_VariantKey(cell.alpha, cell.rows, method)].append(point)
    return gathered


def _variant_row(key: _VariantKey, values: list[_VariantPoint]) -> tuple[DisplayText, ...]:
    alpha = key.alpha
    detection = np.asarray([item.detection for item in values])
    false_alert = np.asarray([item.false_alert for item in values])
    ensemble = np.asarray([item.ensemble for item in values])
    conservative = CalibrationReportThreshold.OVER_CONSERVATIVE_FRACTION.fraction * alpha.fraction
    collapsed = (detection < CalibrationReportThreshold.COLLAPSED_DETECTION.fraction) & (
        ensemble >= CalibrationReportThreshold.COLLAPSE_REFERENCE_DETECTION.fraction
    )
    return (
        DisplayText(f"{alpha.fraction}"),
        count(key.rows),
        key.method.display_label,
        count(len(values)),
        number(detection.mean().item()),
        number(false_alert.mean().item()),
        number(np.abs(false_alert - alpha.fraction).mean().item()),
        number(np.mean(false_alert < conservative).item()),
        count(np.sum(collapsed).item()),
        number((detection - ensemble).mean().item()),
    )


def calibration_variants_table(inputs: ReportInputs) -> ResultTable:
    rows = tuple(
        _variant_row(key, values)
        for key, values in sorted(
            _method_points(inputs).items(),
            key=lambda item: (item[0].rows, item[0].alpha.fraction, item[0].method.name),
        )
    )
    return ResultTable(
        TableName.CALIBRATION_VARIANTS,
        (
            ColumnHeading.ALPHA,
            ColumnHeading.LOCAL_ROWS,
            ColumnHeading.VARIANT,
            ColumnHeading.TARGETS,
            ColumnHeading.DETECTION_RATE,
            ColumnHeading.FALSE_ALERT_RATE,
            ColumnHeading.CALIBRATION_ERROR,
            ColumnHeading.SHARE_OVER_CONSERVATIVE,
            ColumnHeading.COLLAPSED_TARGETS,
            ColumnHeading.GAIN,
        ),
        rows,
    )
