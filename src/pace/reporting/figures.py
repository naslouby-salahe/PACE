from collections.abc import Callable
from itertools import cycle
from pathlib import Path

import numpy as np
import structlog
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

from pace.reporting.calibration import calibration_sensitivity
from pace.reporting.figure_canvas import (
    axes_center,
    horizontal_guide,
    legend_beside,
    legend_outside,
    mean_rate,
    nominal_gain_label,
    note_overlapping_curves,
    panel_figure,
    panel_grid,
    primary_panels,
    stratum_color,
    stratum_legend,
    stratum_ticks,
    swarm,
    vertical_guide,
    zero_horizontal,
    zero_vertical,
)
from pace.reporting.figure_diagnostics import census, power, resolution_mechanism
from pace.reporting.figure_ranges import share_gain_abscissa, share_gain_ordinate
from pace.reporting.figure_titles import figure_title
from pace.reporting.figures_gain import (
    ablations,
    budget_scaling,
    headline_gain,
    seed_stability,
    sensitivity,
    stratum_gains,
    target_gains,
)
from pace.reporting.figures_operating import comparable_operating_curves, matching_coverage
from pace.reporting.records import (
    ReportInputs,
    TargetRecord,
    decomposition_of,
    method_rates,
)
from pace.types import (
    DetectionContribution,
    FalseAlertGuide,
    FigureCount,
    FigureLimit,
    FigureName,
    FigureResolution,
    FloatArray,
    ImageFormat,
    LogEvent,
    PanelShape,
    PdfMetadataField,
    PlotInk,
    PlotLayer,
    PlotLineStyle,
    PlotMarker,
    PlotOpacity,
    PlotSpread,
    PlotStepWhere,
    PointArea,
    ReferenceAnnotation,
    ReportedMethod,
    SeriesStyle,
    StudyStratum,
)

logger = structlog.get_logger()


def save_figure(figure: Figure, name: FigureName, directory: Path) -> tuple[Path, ...]:
    directory.mkdir(parents=True, exist_ok=True)
    pdf = directory / f"{name}.{ImageFormat.PDF}"
    png = directory / f"{name}.{ImageFormat.PNG}"
    figure.savefig(
        pdf,
        format=ImageFormat.PDF,
        metadata=dict.fromkeys(
            (
                PdfMetadataField.CREATOR,
                PdfMetadataField.PRODUCER,
                PdfMetadataField.CREATION_DATE,
            )
        ),
    )
    figure.savefig(
        png,
        format=ImageFormat.PNG,
        dpi=FigureResolution.PNG,
        metadata=dict.fromkeys((PdfMetadataField.SOFTWARE,)),
    )
    logger.info(LogEvent.FIGURE_WRITTEN, figure=name, directory=directory.as_posix())
    return pdf, png


def _scatter_methods(axes: Axes, records: tuple[TargetRecord, ...]) -> None:
    hollow = cycle((PlotMarker.CIRCLE, PlotMarker.SQUARE, PlotMarker.TRIANGLE))
    for method in ReportedMethod:
        rates = [method_rates(method, item) for item in records]
        highlighted = method is ReportedMethod.PACE
        axes.scatter(
            mean_rate(tuple(item.false_alert for item in rates)),
            mean_rate(tuple(item.detection for item in rates)),
            marker=PlotMarker.DIAMOND if highlighted else next(hollow),
            facecolors=method.color if highlighted else PlotInk.NONE,
            edgecolors=PlotInk.BLACK if highlighted else method.color,
            s=(PointArea.HIGHLIGHTED if highlighted else PointArea.REGULAR).size,
            zorder=PlotLayer.UNDER if highlighted else PlotLayer.OVER,
            label=method.display_label,
        )


def operating_curves(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_TALL, panels)
    for panel, axes in panel_grid(figure, panels):
        multipliers = [point.multiplier for point in panel.records[0].sweep]
        false_alert = [
            mean_rate(tuple(item.sweep[index].false_alert_rate for item in panel.records))
            for index in range(len(multipliers))
        ]
        detection = [
            mean_rate(tuple(item.sweep[index].detection_rate for item in panel.records))
            for index in range(len(multipliers))
        ]
        axes.plot(
            false_alert,
            detection,
            marker=SeriesStyle.THIN.marker,
            markersize=SeriesStyle.THIN.size,
            linewidth=SeriesStyle.THIN.width,
            color=ReportedMethod.PACE.color,
            label=ReferenceAnnotation.PACE_SWEEP.label,
        )
        _scatter_methods(axes, panel.records)
        vertical_guide(axes, panel.alpha.fraction, label=FalseAlertGuide.NOMINAL.label)
        axes.set_xlabel("Mean realised false-alert rate")
        axes.xaxis.set_major_locator(MaxNLocator(nbins=FigureCount.SPARSE_AXIS_TICKS.size))
        axes.set_ylim(0.0, FigureLimit.CDF_HEADROOM.size)
        axes.set_ylabel("Mean detection rate")
    legend_beside(figure)
    return figure


def false_alert_distribution(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_MEDIUM, panels)
    methods = (ReportedMethod.PACE, ReportedMethod.MEAN_ENSEMBLE, ReportedMethod.MAX_FUSION)
    for panel, axes in panel_grid(figure, panels):
        for method, style in zip(methods, cycle(SeriesStyle), strict=False):
            rates = np.sort([method_rates(method, item).false_alert for item in panel.records])
            axes.step(
                rates,
                np.arange(1, len(rates) + 1) / len(rates),
                where=PlotStepWhere.POST,
                color=method.color,
                linestyle=style.line,
                linewidth=style.width,
                label=method.display_label,
            )
        for guide in FalseAlertGuide:
            vertical_guide(
                axes,
                guide.factor * panel.alpha.fraction,
                style=PlotLineStyle.DASHED
                if guide is FalseAlertGuide.NOMINAL
                else PlotLineStyle.DOTTED,
                label=guide.label,
            )
        axes.set_xlabel("Realised false-alert rate per target")
        axes.xaxis.set_major_locator(MaxNLocator(nbins=FigureCount.SPARSE_AXIS_TICKS.size))
        axes.set_ylim(0.0, FigureLimit.CDF_HEADROOM.size)
        axes.set_ylabel("Cumulative share of targets")
    legend_beside(figure)
    return figure


def detection_decomposition(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_TALL, panels)
    for panel, axes in panel_grid(figure, panels):
        strata = sorted({item.stratum for item in panel.records}, key=lambda item: item.name)
        bottom = np.zeros(len(strata))
        for part in DetectionContribution.stack_order():
            heights = np.asarray(
                [
                    mean_rate(
                        tuple(
                            decomposition_of(item).share(part)
                            for item in panel.records
                            if item.stratum is stratum
                        )
                    )
                    for stratum in strata
                ]
            )
            axes.bar(range(len(strata)), heights, bottom=bottom, label=part.label)
            bottom = bottom + heights
        stratum_ticks(axes, range(len(strata)), strata)
        axes.set_ylabel("Detection rate by channel\n(mean of per-target\nattack-family means)")
    return figure


def family_gains(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_TALL, panels)
    for panel, axes in panel_grid(figure, panels):
        strata = sorted({item.stratum for item in panel.records}, key=lambda item: item.name)
        for index, stratum in enumerate(strata):
            gains = np.asarray(
                [
                    family.pace - family.mean_ensemble
                    for item in panel.records
                    if item.stratum is stratum
                    for family in item.families
                ]
            )
            axes.scatter(
                swarm(index, len(gains), PlotSpread.GROUP_JITTER),
                gains,
                s=PointArea.SWARM.size,
                color=stratum.color,
                alpha=PlotOpacity.SWARM.alpha,
            )
        stratum_ticks(axes, range(len(strata)), strata)
        zero_horizontal(axes)
        axes.set_ylabel(
            "Attack-family detection-rate\ngain vs same-calibration\nmean ensemble (nominal α)"
        )
    return figure


def peer_drowning(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_MEDIUM, panels)
    methods = (
        ReportedMethod.PACE,
        ReportedMethod.MAX_FUSION,
        ReportedMethod.PEER_UNION,
        ReportedMethod.BONFERRONI,
    )
    for panel, axes in panel_grid(figure, panels):
        for method, style in zip(methods, cycle(SeriesStyle), strict=False):
            differences = np.sort(
                [
                    method_rates(method, item).detection - item.local.detection
                    for item in panel.records
                ]
            )
            axes.step(
                differences,
                np.arange(1, len(differences) + 1) / len(differences),
                where=PlotStepWhere.POST,
                color=method.color,
                linestyle=style.line,
                linewidth=style.width,
                label=method.display_label,
            )
        zero_vertical(axes)
        axes.xaxis.set_major_locator(MaxNLocator(nbins=FigureCount.DENSE_AXIS_TICKS.size))
        axes.set_xlabel("Detection rate minus the PACE local branch alone")
        axes.set_ylim(0.0, FigureLimit.CDF_HEADROOM.size)
        axes.set_ylabel("Cumulative share of targets")
        legend_outside(axes)
    note_overlapping_curves(figure)
    return figure


def gain_against_peer_coverage(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_MEDIUM, panels)
    for panel, axes in panel_grid(figure, panels):
        axes.scatter(
            [item.peer_union.detection for item in panel.records],
            [item.gain for item in panel.records],
            c=[stratum_color(item) for item in panel.records],
            s=PointArea.COVERAGE.size,
        )
        zero_horizontal(axes)
        axes.set_xlabel("Peer-union detection rate")
        axes.set_xlim(0.0, FigureLimit.CDF_HEADROOM.size)
        axes.set_ylabel(nominal_gain_label())
    stratum_legend(figure, panels)
    return figure


def false_alert_decomposition(inputs: ReportInputs) -> Figure:
    panels = primary_panels(inputs)
    figure = panel_figure(PanelShape.WIDE_TALL, panels)
    series = (ReportedMethod.PEER_UNION, ReportedMethod.LOCAL_BRANCH, ReportedMethod.PACE)
    for panel, axes in panel_grid(figure, panels):
        strata: list[StudyStratum] = sorted(
            {item.stratum for item in panel.records}, key=lambda item: item.name
        )
        positions: FloatArray = np.arange(len(strata), dtype=np.float64)
        for offset, method in enumerate(series):
            values = [
                mean_rate(
                    tuple(
                        method_rates(method, item).false_alert
                        for item in panel.records
                        if item.stratum is stratum
                    )
                )
                for stratum in strata
            ]
            axes.bar(
                positions + PlotSpread.GROUPED_BAR.extent * (offset - 1),
                values,
                width=PlotSpread.GROUPED_BAR.extent,
                color=method.color,
                label=method.display_label,
            )
        horizontal_guide(axes, panel.alpha.fraction, label=FalseAlertGuide.NOMINAL.label)
        stratum_ticks(axes, positions.tolist(), strata)
        axes.set_ylabel("Mean realised false-alert rate")
    return figure


def _builders() -> dict[FigureName, Callable[[ReportInputs], Figure]]:
    return {
        FigureName.HEADLINE_GAIN: headline_gain,
        FigureName.TARGET_GAINS: target_gains,
        FigureName.STRATUM_GAINS: stratum_gains,
        FigureName.OPERATING_CURVES: operating_curves,
        FigureName.FALSE_ALERT_DISTRIBUTION: false_alert_distribution,
        FigureName.ABLATIONS: ablations,
        FigureName.DETECTION_DECOMPOSITION: detection_decomposition,
        FigureName.FAMILY_GAINS: family_gains,
        FigureName.BUDGET_SCALING: budget_scaling,
        FigureName.PEER_DROWNING: peer_drowning,
        FigureName.SEED_STABILITY: seed_stability,
        FigureName.SENSITIVITY: sensitivity,
        FigureName.POWER: power,
        FigureName.CENSUS: census,
        FigureName.RESOLUTION_MECHANISM: resolution_mechanism,
        FigureName.GAIN_AGAINST_PEER_COVERAGE: gain_against_peer_coverage,
        FigureName.FALSE_ALERT_DECOMPOSITION: false_alert_decomposition,
        FigureName.COMPARABLE_OPERATING_CURVES: comparable_operating_curves,
        FigureName.MATCHING_COVERAGE: matching_coverage,
        FigureName.CALIBRATION_SENSITIVITY: calibration_sensitivity,
    }


def draw(name: FigureName, inputs: ReportInputs) -> Figure:
    logger.info(LogEvent.FIGURE_DRAWN, figure=name)
    figure = _builders()[name](inputs)
    if name in (
        FigureName.DETECTION_DECOMPOSITION,
        FigureName.FALSE_ALERT_DECOMPOSITION,
        FigureName.BUDGET_SCALING,
    ):
        legend_beside(figure)
    if name.has_gain_ordinate:
        share_gain_ordinate(figure)
    if name.has_gain_abscissa:
        share_gain_abscissa(figure)
    if name not in (FigureName.RESOLUTION_MECHANISM, FigureName.CALIBRATION_SENSITIVITY):
        figure.suptitle(figure_title(name, inputs), x=axes_center(figure))
    return figure


def write_figures(
    inputs: ReportInputs, names: tuple[FigureName, ...], directory: Path
) -> tuple[Path, ...]:
    paths = tuple(
        path for name in names for path in save_figure(draw(name, inputs), name, directory)
    )
    logger.info(LogEvent.FIGURES_WRITTEN, figure_count=len(names), directory=directory.as_posix())
    return paths
