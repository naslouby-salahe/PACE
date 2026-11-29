"""Compare alternative readings on the original PACE/control support.

Reads only verified operating curves. The two alternatives are retrospective:
raw interpolation drops the running envelope; the grid alternative reports the
best observed TPR at or below the requested realized FPR.
"""

from collections.abc import Sequence
from typing import TypedDict

import numpy as np
from generate_figures import CELLS, MATCH, curve_value, interval, percent, recordings


class CurvePoint(TypedDict):
    false_alert_rate: float
    detection_rates: list[float]


def alternative_values(
    points: Sequence[CurvePoint], rate: float, tolerance: float
) -> tuple[float, float]:
    best = {}
    for point in points:
        x = point["false_alert_rate"]
        best[x] = max(best.get(x, 0.0), np.mean(point["detection_rates"]))
    x = np.array(sorted(best))
    y = np.array([best[value] for value in x])
    nearest = np.argmin(np.abs(x - rate))
    if abs(x[nearest] - rate) <= tolerance:
        raw = y[nearest]
    else:
        assert x[0] < rate < x[-1]
        raw = np.interp(rate, x, y)
    eligible = y[x <= rate]
    feasible = np.max(eligible) if eligible.size else np.nan
    return float(raw), float(feasible)


def main() -> None:
    records = recordings()
    for rate, n in CELLS:
        summaries = {"primary": {}, "raw": {}, "observed": {}}
        exact_pairs = 0
        detection = {}
        for (fresh, alpha, size, target), seeds in records.items():
            if (fresh, alpha, size) != (False, rate, n):
                continue
            pairs = []
            for row in seeds.values():
                methods = {curve["method"]: curve["points"] for curve in row["curves"]}
                tolerance = 0.5 / row["benign_test_rows"]
                curves = [methods["PACE"], methods[MATCH]]
                primary = [curve_value(c, rate, tolerance) for c in curves]
                if not np.isfinite(primary).all():
                    break
                readings = np.array([alternative_values(c, rate, tolerance) for c in curves])
                exact = [
                    min(abs(p["false_alert_rate"] - rate) for p in c) <= tolerance for c in curves
                ]
                pairs.append((primary, readings, exact))
            if len(pairs) != 3:
                continue
            exact_pairs += sum(all(pair[2]) for pair in pairs)
            means = np.mean([pair[0] for pair in pairs], axis=0)
            summaries["primary"][target] = means[0] - means[1]
            detection[target] = means[1]
            changes = np.mean([pair[1][0] - pair[1][1] for pair in pairs], axis=0)
            for mode, value in zip(("raw", "observed"), changes, strict=True):
                if np.isfinite(value):
                    summaries[mode][target] = value
        print(f"{rate=:.2f} {n=} simultaneously exact seed pairs: {exact_pairs}")
        for mode, effects in summaries.items():
            gain = percent(np.mean(list(effects.values())))
            lo, hi = (percent(x) for x in interval(effects))
            losses = sum(x < -0.01 for x in effects.values())
            print(f"{mode}: n={len(effects)}, gain {gain} [{lo}, {hi}], losses < -1 pp: {losses}")
        if (rate, n) == (0.01, 100):
            for name, keep in (
                ("TON_IOT", lambda target: target[0] == "TON_IOT"),
                ("Other corpora", lambda target: target[0] != "TON_IOT"),
            ):
                control = [value for target, value in detection.items() if keep(target)]
                gain = [value for target, value in summaries["primary"].items() if keep(target)]
                print(
                    f"{name}: n={len(gain)}, control TPR {percent(np.mean(control))}, "
                    f"gain {percent(np.mean(gain))}"
                )


if __name__ == "__main__":
    main()
