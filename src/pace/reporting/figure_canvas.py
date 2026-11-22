from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from math import ceil
from textwrap import fill

import matplotlib
import numpy as np
from matplotlib.artist import Artist
from matplotlib.axes import Axes
from matplotlib.figure import Figure

from pace.reporting.records import ReportInputs, TargetRecord
from pace.types import (
    AlphaLevel,
    BudgetAnalysisKind,
    DisplayText,
    FigureCount,
    FigureExtent,
    FigureLayout,
    FigureShape,
    FloatArray,
    HexColor,
    LearningSeed,
    LocalTrainingRowCount,
    ObservationCount,
    PanelShape,
    PlotFontSize,
    PlotInk,
    PlotLegendAnchor,
    PlotLineStyle,
    PlotOpacity,
    PlotPosition,
    PlotSpread,
    PlotStroke,
    PointArea,
    RateDifference,
    StudyStratum,
    TickRotation,
    default_study_stratum,
)

matplotlib.rc("axes.formatter", useoffset=False)


@dataclass(frozen=True, slots=True)
class Panel:
    alpha: AlphaLevel
    rows: LocalTrainingRowCount
    records: tuple[TargetRecord, ...]

    @property
    def title(self) -> DisplayText:
        return DisplayText(f"α = {self.alpha.fraction}, {self.rows} local rows")


def primary_panels(inputs: ReportInputs) -> tuple[Panel, ...]:
    return tuple(
        Panel(alpha, rows, inputs.primary(alpha, rows))
        for alpha in inputs.alphas()
        for rows in inputs.budgets(BudgetAnalysisKind.UNIVERSAL_PRIMARY)
        if inputs.primary(alpha, rows)
    )


def axes_center(figure: Figure) -> FigureExtent:
    figure.draw_without_rendering()
    positions = [axes.get_position() for axes in figure.axes]
    return (min(item.x0 for item in positions) + max(item.x1 for item in positions)) / 2.0


def note_overlapping_curves(figure: Figure) -> None:
    figure.supxlabel(
        "Overlapping curves are drawn on top of one another; the legend lists every series.",
        fontsize=PlotFontSize.NOTE.points,
    )


def new_figure(width: FigureExtent, height: FigureExtent) -> Figure:
    return Figure(figsize=(width, height), layout=FigureLayout.CONSTRAINED)


def shaped_figure(shape: FigureShape) -> Figure:
    return new_figure(shape.width, shape.height)


def panel_figure(shape: PanelShape, panels: Sequence[Panel]) -> Figure:
    return new_figure(shape.width, shape.row_height * ((len(panels) + 1) // 2))


def light_grid(axes: Axes) -> None:
    axes.grid(alpha=PlotOpacity.GRID.alpha)


def zero_horizontal(axes: Axes) -> None:
    axes.axhline(0.0, color=PlotInk.BLACK, linewidth=PlotStroke.REFERENCE.width)


def zero_vertical(axes: Axes) -> None:
    axes.axvline(0.0, color=PlotInk.BLACK, linewidth=PlotStroke.REFERENCE.width)


def swarm(slot: LearningSeed, count: ObservationCount, spread: PlotSpread) -> FloatArray:
    return slot + np.random.default_rng(slot).uniform(-spread.extent, spread.extent, count)


def panel_grid(figure: Figure, panels: tuple[Panel, ...]) -> Iterator[tuple[Panel, Axes]]:
    columns = 2 if len(panels) > 1 else 1
    rows = ceil(len(panels) / columns)
    for index, panel in enumerate(panels, start=1):
        axes = figure.add_subplot(rows, columns, index)
        axes.set_title(panel.title)
        light_grid(axes)
        yield panel, axes


def legend_outside(axes: Axes) -> None:
    handles, labels = axes.get_legend_handles_labels()
    if handles:
        axes.legend(handles, labels, frameon=False, fontsize=PlotFontSize.LABEL.points)


def wrap_label(text: DisplayText, limit: FigureCount) -> DisplayText:
    return DisplayText(fill(text, width=limit.size, break_on_hyphens=False))


def side_legend(figure: Figure, handles: Sequence[Artist]) -> None:
    figure.legend(
        handles=handles,
        labels=[
            wrap_label(DisplayText(handle.get_label()), FigureCount.LEGEND_LABEL_CHARACTERS)
            for handle in handles
        ],
        loc=PlotLegendAnchor.OUTSIDE_RIGHT,
        frameon=False,
        fontsize=PlotFontSize.LABEL.points,
    )


def legend_beside(figure: Figure) -> None:
    if figure.axes:
        handles, _ = figure.axes[0].get_legend_handles_labels()
        if handles:
            side_legend(figure, handles)


def corpus_label(stratum: StudyStratum) -> DisplayText:
    return default_study_stratum(stratum.dataset).display_label


def stratum_label(stratum: StudyStratum) -> DisplayText:
    if stratum.is_confirmation:
        return DisplayText(f"{corpus_label(stratum)} (confirmation)")
    return stratum.display_label


def stratum_ticks(
    axes: Axes, positions: Sequence[PlotPosition], strata: Sequence[StudyStratum]
) -> None:
    labels = [stratum_label(stratum) for stratum in strata]
    if len(labels) == 1:
        axes.set_xticks(positions, labels, fontsize=PlotFontSize.LABEL.points)
        return
    axes.set_xticks(
        positions,
        labels,
        rotation=TickRotation.SLANTED,
        ha="right",
        rotation_mode="anchor",
        fontsize=PlotFontSize.LABEL.points,
    )


def vertical_guide(
    axes: Axes,
    value: PlotPosition,
    *,
    ink: PlotInk = PlotInk.BLACK,
    style: PlotLineStyle = PlotLineStyle.DASHED,
    width: FigureExtent = PlotStroke.GUIDE.width,
    label: DisplayText | None = None,
) -> None:
    axes.axvline(value, color=ink, linewidth=width, linestyle=style, label=label)


def horizontal_guide(
    axes: Axes,
    value: PlotPosition,
    *,
    ink: PlotInk = PlotInk.BLACK,
    style: PlotLineStyle = PlotLineStyle.DASHED,
    width: FigureExtent = PlotStroke.GUIDE.width,
    label: DisplayText | None = None,
) -> None:
    axes.axhline(value, color=ink, linewidth=width, linestyle=style, label=label)


def stratum_legend(figure: Figure, panels: tuple[Panel, ...]) -> None:
    strata = sorted(
        {record.stratum for panel in panels for record in panel.records}, key=lambda s: s.name
    )
    for stratum in strata:
        figure.axes[0].scatter(
            [], [], c=[stratum.color], s=PointArea.TARGET.size, label=stratum_label(stratum)
        )
    legend_beside(figure)


def stratum_color(record: TargetRecord) -> HexColor:
    return record.stratum.color


def nominal_gain_label() -> DisplayText:
    return DisplayText("Detection-rate gain vs\nsame-calibration\nmean ensemble (nominal α)")


def mean_rate(values: tuple[RateDifference, ...]) -> RateDifference:
    return np.mean(values).item()
