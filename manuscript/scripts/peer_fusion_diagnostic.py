"""Replay two verified cohorts, changing only aggregation in the peer channel.

Run from the repository with its locked Python environment. Reads previously
verified campaign artifacts and the corresponding client cache, and writes a
separate JSON with the reconstructed curves and the capture 7-1 diagnostic.
"""

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np
import torch
from generate_figures import ROOT, curve_value, interval, percent, recordings
from scipy.stats import ks_2samp
from threadpoolctl import threadpool_limits

from pace.config import ResolvedConfiguration, load_configuration
from pace.core.decision import ChannelBudgets, evaluate_peer_union
from pace.datasets.cache import cache_key, load_cached_clients
from pace.experiment.arms import protected_channel_decisions, union_calibration
from pace.experiment.inputs import (
    LocalEvidence,
    PeerEvidence,
    PreparedDevice,
    TargetFrame,
    build_target_frame,
    compute_local_evidence,
    compute_peer_evidence,
    fit_peer_experts,
)
from pace.experiment.runner import prepare_clients
from pace.types import BooleanArray, ChannelDecisions, StudyStratum

STRATA = ("IOT_23", "TON_IOT")
METHODS = {"PEER_MEAN_FUSION": np.mean, "PEER_MAX_FUSION": np.max}
type Record = dict[str, Any]
type TargetKey = tuple[str, str, str]
type Campaign = dict[tuple[bool, float, int, TargetKey], dict[int, Record]]


def verified_clients(
    stratum: StudyStratum, config: ResolvedConfiguration
) -> tuple[PreparedDevice, ...]:
    paths = sorted((ROOT / "outputs/campaigns" / stratum.name.lower()).glob("*/results.json"))
    input_digests = set()
    for path in paths:
        artifact = json.loads(path.read_text())
        assert artifact["verification_state"] == "VERIFIED"
        assert artifact["source_verification"] == "STRICT"
        digest = artifact.pop("content_digest")
        serialized = json.dumps(artifact, sort_keys=True, separators=(",", ":"), allow_nan=False)
        assert hashlib.sha256(serialized.encode()).hexdigest() == digest, path
        input_digests.add(artifact["input_digest"])
    assert len(input_digests) == 1, (stratum, input_digests)
    key = cache_key(stratum.dataset, stratum, input_digests.pop(), config.runtime.lab_network)
    clients = load_cached_clients(config.runtime.output_root / "cache/clients", key)
    if clients is None:
        raise RuntimeError(f"Missing verified client cache for {stratum.name}: {key}")
    return prepare_clients(clients, config)


def point(frame: TargetFrame, budget: float, alerts: BooleanArray) -> Record:
    return {
        "nominal_budget": budget,
        "false_alert_rate": frame.false_alert_rate(alerts),
        "detection_rates": list(frame.detection_rates(alerts)),
    }


def assert_same(measured: Record, recorded: Record, label: tuple[object, ...]) -> None:
    columns = ("false_alert_rate", "detection_rates")
    for column in columns:
        np.testing.assert_allclose(
            measured[column], recorded[column], atol=2e-12, rtol=0, err_msg=f"{label}: {column}"
        )


def inspect_capture(
    target: PreparedDevice, peers: PeerEvidence, local: LocalEvidence, decisions: ChannelDecisions
) -> Record:
    n = len(target.test)
    bank = local.tiered()
    peer_test = decisions.peer_alerts[:n]
    anchor_test = bank.anchor_evaluation[:n] > decisions.local_threshold
    bank_test = np.any(
        bank.bank_evaluation[:, :n] > np.asarray(decisions.bank_thresholds)[:, None], axis=0
    )
    masks = {
        "peer": peer_test,
        "anchor": anchor_test,
        "bank": bank_test,
        "peer_only": peer_test & ~(anchor_test | bank_test),
    }
    maxima = peers.reference_margins.max(axis=1)[:, None]
    tests = {
        "calibration": peers.calibration_margins > maxima,
        "test": peers.query_margins[:, :n] > maxima,
    }
    ks = [
        float(ks_2samp(reference, test).statistic)
        for reference, test in zip(target.reference.T, target.test.T, strict=True)
    ]
    return {
        "test_rows": n,
        "channel_rates": {key: float(mask.mean()) for key, mask in masks.items()},
        "fpr_quarters": [
            float(values.mean()) for values in np.array_split(decisions.combined_alerts[:n], 4)
        ],
        "any_peer_above_reference": {
            key: float(values.any(axis=0).mean()) for key, values in tests.items()
        },
        "peer_alert_rates": (
            peers.query_evidence[:, :n] > np.asarray(decisions.expert_thresholds)[:, None]
        )
        .mean(axis=1)
        .tolist(),
        "per_feature_ks_median": float(np.median(ks)),
        "per_feature_ks_max": float(np.max(ks)),
    }


def replay(
    stratum: StudyStratum, config: ResolvedConfiguration, original: Campaign
) -> list[Record]:
    prepared = verified_clients(stratum, config)
    targets = {target.client.name: target for target in prepared}
    cohort = sorted(
        key
        for fresh, rate, rows, key in original
        if not fresh and rate == 0.01 and rows == 100 and key[0] == stratum.name
    )
    assert cohort
    all_rows = []
    for seed in config.scientific.learning_seeds:
        library = fit_peer_experts(prepared, config, seed)
        for key in cohort:
            target = targets[key[2]]
            frame = build_target_frame(target)
            peers = compute_peer_evidence(
                tuple(peer for peer in library if peer.client != target.client), frame
            )
            for n in (100, 400):
                settings = config.scientific.local_detectors.model_copy(
                    update={"local_training_rows": n}
                )
                scientific = config.scientific.model_copy(update={"local_detectors": settings})
                configured = config.model_copy(update={"scientific": scientific})
                local = compute_local_evidence(target, frame, configured, seed, peers)
                prior = original[False, 0.01, n, key][seed]
                recorded = next(
                    curve["points"] for curve in prior["curves"] if curve["method"] == "PACE"
                )
                assert prior["benign_test_rows"] == frame.benign_count
                curves = {"PACE": [], **{method: [] for method in METHODS}}
                fused = {
                    method: (
                        fuse(peers.calibration_evidence, axis=0, keepdims=True),
                        fuse(peers.query_evidence, axis=0, keepdims=True),
                    )
                    for method, fuse in METHODS.items()
                }
                capture = None
                for budget, published in zip(scientific.operating_grid, recorded, strict=True):
                    budgets = ChannelBudgets.split(budget, scientific.reserve_fraction)
                    baseline = protected_channel_decisions(
                        local, peers.window(), scientific, budgets
                    )
                    measured = point(frame, budget, baseline.combined_alerts)
                    assert_same(measured, published, (key, n, seed, budget))
                    curves["PACE"].append(measured)
                    for method, (calibration, query) in fused.items():
                        _, peer_alerts = evaluate_peer_union(
                            calibration,
                            query,
                            scientific.calibration_block_size,
                            budgets.peer,
                            union_calibration(scientific),
                        )
                        candidate = point(frame, budget, peer_alerts | baseline.local_alerts)
                        curves[method].append(candidate)
                        if budget in (0.01, 0.05):
                            nominal = next(
                                arm
                                for arm in original[False, budget, n, key][seed]["arms"]
                                if arm["arm"] == method
                            )
                            assert_same(candidate, nominal, (key, n, seed, budget, method))
                    if key[2] == "7-1" and n == 100 and budget == 0.01:
                        capture = inspect_capture(target, peers, local, baseline)
                all_rows.append(
                    {
                        "target": key,
                        "seed": seed,
                        "N": n,
                        "benign_rows": frame.benign_count,
                        "curves": curves,
                        "capture_diagnostic": capture,
                    }
                )
            print(f"Replayed {stratum.name} {key[2]} seed {seed}", flush=True)
    return all_rows


def summarize(rows: list[Record]) -> None:
    for stratum in (*STRATA, "BOTH"):
        for rate in (0.01, 0.05):
            for n in (100, 400):
                subset = [
                    row
                    for row in rows
                    if row["N"] == n and (stratum == "BOTH" or row["target"][0] == stratum)
                ]
                for method in METHODS:
                    values = {}
                    for row in subset:
                        curve = row["curves"]
                        tol = 0.5 / row["benign_rows"]
                        delta = curve_value(curve["PACE"], rate, tol) - curve_value(
                            curve[method], rate, tol
                        )
                        values.setdefault(tuple(row["target"]), []).append(delta)
                    supported = {
                        target: float(np.mean(vals))
                        for target, vals in values.items()
                        if len(vals) == 3 and np.isfinite(vals).all()
                    }
                    if supported:
                        gain = percent(np.mean(list(supported.values())))
                        bounds = [percent(v) for v in interval(supported)]
                        losses = sum(gain < -0.01 for gain in supported.values())
                        print(stratum, rate, n, method, len(supported), gain, bounds, losses)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--strata", choices=STRATA, nargs="+", default=STRATA)
    args = parser.parse_args()
    config = load_configuration(ROOT / "configs/default.yaml", ROOT)
    original = recordings()
    torch.set_num_threads(1)
    if args.output.exists():
        raise FileExistsError(args.output)
    rows = []
    with threadpool_limits(limits=1):
        for name in args.strata:
            rows.extend(replay(StudyStratum[name], config, original))
            args.output.write_text(json.dumps(rows, indent=2))
    summarize(rows)


if __name__ == "__main__":
    main()
