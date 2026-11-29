"""Recompute family-exclusion intervals with whole-target bootstrap clusters.

Pass the directory of the archived development results. This reads nominal
rates only and holds the original pair weights across strata fixed.
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    archive = parser.parse_args().archive
    records = {}
    for path in sorted(archive.glob("*.json")):
        for row in json.loads(path.read_text())["records"]:
            if "skipped" in row:
                continue
            key = tuple(
                row[field] for field in ("alpha", "n", "stratum", "target", "family", "seed")
            )
            assert key not in records, key
            records[key] = row

    pairs = defaultdict(list)
    for (alpha, size, stratum, target, family, seed), row in records.items():
        if family == "familiar":
            continue
        familiar = records[alpha, size, stratum, target, "familiar", seed]["tpr"]["pace"][family]
        excluded = row["tpr"]["pace"][family]
        control = row["tpr"]["comparator"][family]
        pairs[alpha, size, stratum, target, family].append(
            (excluded - familiar, excluded - control)
        )

    by_cell = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for (alpha, size, stratum, target, _), values in pairs.items():
        assert len(values) == 3
        by_cell[alpha, size][stratum][target].append(np.mean(values, axis=0))
    assert set(by_cell) == {(a, n) for a in (0.01, 0.05) for n in (100, 400)}

    for (alpha, size), strata in sorted(by_cell.items()):
        rng = np.random.default_rng(314159)
        estimates = np.zeros((10_000, 2))
        pair_count = sum(len(v) for units in strata.values() for v in units.values())
        target_count = sum(map(len, strata.values()))
        assert (pair_count, target_count) == (226, 51)
        for _, units in sorted(strata.items()):
            counts = np.array([len(values) for values in units.values()])
            sums = np.array([np.sum(values, axis=0) for values in units.values()])
            draws = rng.integers(len(units), size=(len(estimates), len(units)))
            weight = counts.sum() / pair_count
            estimates += weight * sums[draws].sum(axis=1) / counts[draws].sum(axis=1, keepdims=True)
        print(alpha, size, np.quantile(100 * estimates, [0.025, 0.975], axis=0).T)


if __name__ == "__main__":
    main()
