"""Time retained-state PACE replay for the frozen IoT-23 1-1 fixture.

Run from the repository with its locked environment:
    .venv/bin/python manuscript/scripts/benchmark_runtime.py --output /tmp/runtime.json

Requires the verified campaign JSON and its existing dataset cache. This script
reads those artifacts without regenerating campaigns or mutating cache entries.
"""

import argparse
import json
import pickle
import platform
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
from time import perf_counter

import numpy as np
import structlog
import torch
from sklearn.ensemble import IsolationForest
from threadpoolctl import threadpool_limits

from pace.config import ResolvedConfiguration, ScientificSettings, load_configuration
from pace.core.cross_fit import fit_cross_fitted_peer_union
from pace.core.decision import ChannelBudgets
from pace.core.evidence import (
    EcodSumModel,
    PairCooccurrenceModel,
    anchor_detector_rows,
    fit_ecod_sum,
    fit_pair_cooccurrence,
    local_detector_evidence,
    target_relative_evidence,
)
from pace.core.union import expert_union_alerts
from pace.datasets.cache import cache_key, load_cached_clients
from pace.experiment.arms import protected_channel_decisions
from pace.experiment.artifacts import CampaignOutcome, EvidenceArtifact, derive_learning_seed
from pace.experiment.inputs import (
    PeerExpert,
    PreparedDevice,
    build_target_frame,
    compute_local_evidence,
    compute_peer_evidence,
    fit_peer_experts,
)
from pace.experiment.models import LocalDetectorEnsemble, fit_local_ensemble
from pace.experiment.runner import prepare_clients
from pace.experiment.splitting import (
    PooledStandardizer,
    digest_split_plan,
    fit_pooled_standardizer,
)
from pace.types import (
    BooleanArray,
    DetectorScoreMatrix,
    FloatArray,
    FloatMatrix,
    LocalExpertKind,
    SeedDomain,
    SourceVerification,
    StudyStratum,
    TargetPerformance,
    Threshold,
    VerificationState,
)

ROOT = Path(__file__).resolve().parents[2]
STRATUM = StudyStratum.IOT_23
TARGET = "1-1"
SEED = 31
REPEATS = 5

type Timing = dict[str, float]
type References = tuple[FloatArray, ...]
type Channels = tuple[FloatMatrix, FloatMatrix, FloatMatrix]
type Cuts = tuple[tuple[Threshold, ...], ...]


def frozen_target(
    configuration: ResolvedConfiguration,
) -> tuple[EvidenceArtifact, TargetPerformance, Path]:
    directory = configuration.runtime.output_root / "campaigns" / STRATUM.name.lower()
    matches = []
    scientific = configuration.scientific
    for path in sorted(directory.glob("*/results.json")):
        raw = path.read_text()
        artifact = EvidenceArtifact.model_validate_json(raw)
        settings = artifact.scientific_configuration.model_copy(update={"target_clients": ()})
        if settings != scientific or artifact.splitting_configuration != configuration.splitting:
            continue
        assert isinstance(artifact.outcome, CampaignOutcome)
        record = next(
            (
                row
                for row in artifact.outcome.targets
                if row.seed == SEED and row.target.name == TARGET
            ),
            None,
        )
        if record is None:
            continue
        assert artifact.verification_state is VerificationState.VERIFIED
        assert artifact.source_verification is SourceVerification.STRICT
        payload = json.loads(raw)
        digest = payload.pop("content_digest")
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False)
        assert sha256(canonical.encode()).hexdigest() == digest
        matches.append((artifact.outcome.target_count, artifact, record, path))
    if not matches:
        raise ValueError("No verified campaign record for the benchmark fixture")
    assert all(row[2] == matches[0][2] for row in matches)
    _, artifact, record, path = max(matches, key=lambda row: row[0])
    return artifact, record, path


def measure[Result](operation: Callable[[], Result]) -> tuple[Result, Timing]:
    result = operation()
    durations = []
    for _ in range(REPEATS):
        start = perf_counter()
        result = operation()
        durations.append(perf_counter() - start)
    return result, summarize(durations)


def summarize(samples: Sequence[float]) -> Timing:
    return {"median_s": float(np.median(samples)), "min_s": min(samples), "max_s": max(samples)}


def peer_scores(
    models: tuple[PeerExpert, ...],
    references: References,
    features: FloatMatrix,
) -> FloatMatrix:
    return np.stack(
        [
            target_relative_evidence(reference, peer.model.margins(features))
            for peer, reference in zip(models, references, strict=True)
        ]
    )


@dataclass(frozen=True)
class LocalState:
    ensemble: LocalDetectorEnsemble
    marginal: EcodSumModel
    pairs: PairCooccurrenceModel
    response: IsolationForest
    feature_reference: DetectorScoreMatrix
    rarity_reference: tuple[FloatArray, ...]


def local_scores(
    state: LocalState,
    features: FloatMatrix,
    peer_evidence: FloatMatrix,
) -> tuple[FloatMatrix, FloatMatrix]:
    evidence = local_detector_evidence(state.feature_reference, state.ensemble.scores(features))
    anchor = np.mean(evidence[anchor_detector_rows()], axis=0, keepdims=True)
    raw = (
        -state.response.score_samples(peer_evidence.T),
        state.pairs.scores(features),
        state.marginal.scores(features),
    )
    novelty = iter(
        target_relative_evidence(reference, query)
        for reference, query in zip(state.rarity_reference, raw, strict=True)
    )
    bank = np.stack(
        [
            next(novelty) if kind.detector is None else evidence[kind.detector.row]
            for kind in LocalExpertKind
        ]
    )
    return anchor, bank


def fit_target(
    models: tuple[PeerExpert, ...],
    target: PreparedDevice,
    configuration: ResolvedConfiguration,
) -> tuple[References, LocalState, Channels]:
    scientific = configuration.scientific
    training = target.training[: scientific.local_detectors.local_training_rows]
    seed = derive_learning_seed(SEED, target.client, SeedDomain.LOCAL_MODEL)
    ensemble = fit_local_ensemble(
        training, scientific.local_detectors, seed, configuration.runtime.execution_device
    )
    references = tuple(peer.model.margins(target.reference) for peer in models)
    peer_reference = peer_scores(models, references, target.reference)
    peer_training = peer_scores(models, references, training)
    settings = scientific.local_bank
    marginal = fit_ecod_sum(training)
    pairs = fit_pair_cooccurrence(
        training, settings.pair_count, settings.pair_bins, settings.pair_smoothing, seed
    )
    response = IsolationForest(
        n_estimators=settings.response_forest_trees, random_state=seed, n_jobs=1
    ).fit(peer_training.T)
    local = LocalState(
        ensemble,
        marginal,
        pairs,
        response,
        ensemble.scores(target.reference),
        (
            -response.score_samples(peer_reference.T),
            pairs.scores(target.reference),
            marginal.scores(target.reference),
        ),
    )
    peer_cal = peer_scores(models, references, target.calibration)
    channels = (peer_cal, *local_scores(local, target.calibration, peer_cal))
    return references, local, channels


def calibrate(channels: Channels, scientific: ScientificSettings) -> Cuts:
    budgets = ChannelBudgets.split(scientific.alpha.fraction, scientific.reserve_fraction)
    share = scientific.local_bank.anchor_share
    return tuple(
        fit_cross_fitted_peer_union(
            evidence,
            scientific.cross_fit_folds,
            allocation,
            scientific.joint_scale_cap,
            scientific.joint_scale_iterations,
        ).thresholds
        for evidence, allocation in zip(
            channels,
            (budgets.peer, budgets.local * share, budgets.local * (1 - share)),
            strict=True,
        )
    )


def predict(
    models: tuple[PeerExpert, ...],
    standardizer: PooledStandardizer,
    references: References,
    local: LocalState,
    thresholds: Cuts,
    raw: FloatMatrix,
) -> BooleanArray:
    features = standardizer.transform(raw)
    peer = peer_scores(models, references, features)
    channels = (peer, *local_scores(local, features, peer))
    return np.logical_or.reduce(
        [
            expert_union_alerts(scores, cuts)
            for scores, cuts in zip(channels, thresholds, strict=True)
        ]
    )


def run() -> dict[str, object]:
    configuration = load_configuration(ROOT / "configs/default.yaml", ROOT)
    scientific = configuration.scientific
    artifact, expected, path = frozen_target(configuration)
    key = cache_key(
        STRATUM.dataset, STRATUM, artifact.input_digest, configuration.runtime.lab_network
    )
    clients = load_cached_clients(configuration.runtime.output_root / "cache/clients", key)
    if clients is None:
        raise ValueError(f"Verified fixture cache {key} is unavailable")
    raw_by_client = {row.client: row for row in clients}
    prepared = prepare_clients(clients, configuration)
    target = next(row for row in prepared if row.client.name == TARGET)
    assert digest_split_plan(target.split) == expected.split_digest
    donors = tuple(row for row in prepared if row.client != target.client and row.development)
    frame = build_target_frame(target)

    standardizer, scaling_times = measure(
        lambda: fit_pooled_standardizer(
            tuple(
                raw_by_client[row.client].benign_features[row.split.benign_roles.training]
                for row in prepared
            )
        )
    )

    def train_library() -> tuple[tuple[PeerExpert, ...], list[float], float]:
        started = perf_counter()
        models, individual = [], []
        for donor in donors:
            start = perf_counter()
            models.extend(fit_peer_experts((donor,), configuration, SEED))
            individual.append(perf_counter() - start)
        return tuple(models), individual, perf_counter() - started

    train_library()
    library_trials = [train_library() for _ in range(REPEATS)]
    models = library_trials[-1][0]
    assert len(models) == expected.peer_count
    assert {p.client.name: p.seed for p in models} == {
        row.owner.name: row.seed for row in expected.peer_model_seeds
    }
    (references, local, channels), fit_times = measure(
        lambda: fit_target(models, target, configuration)
    )
    thresholds, cal_times = measure(lambda: calibrate(channels, scientific))

    def onboard() -> tuple[References, LocalState, Cuts]:
        target_references, target_local, cal_evidence = fit_target(models, target, configuration)
        return target_references, target_local, calibrate(cal_evidence, scientific)

    _, onboard_times = measure(onboard)
    raw_target = raw_by_client[target.client]
    raw_attacks = {c.attack_type: c.features for c in raw_target.attack_captures}
    raw_query = np.concatenate(
        (
            raw_target.benign_features[target.split.benign_roles.test],
            *(
                raw_attacks[attack.attack_type][attack.indices.held_out]
                for attack in target.split.attack_splits
            ),
        )
    )
    np.testing.assert_array_equal(frame.query, standardizer.transform(raw_query))

    def inference(raw: FloatMatrix) -> BooleanArray:
        return predict(models, standardizer, references, local, thresholds, raw)

    full_mask, full_times = measure(lambda: inference(raw_query))
    peers = compute_peer_evidence(models, frame)
    production_local = compute_local_evidence(target, frame, configuration, SEED, peers)
    production = protected_channel_decisions(
        production_local,
        peers.window(),
        scientific,
        ChannelBudgets.split(scientific.alpha.fraction, scientific.reserve_fraction),
    )
    np.testing.assert_array_equal(full_mask, production.combined_alerts)
    assert frame.false_alert_rate(full_mask) == expected.realized_false_alert_rate
    assert frame.detection_rates(full_mask) == tuple(
        x.detection_rate for x in expected.attack_types
    )
    assert thresholds == (
        production.expert_thresholds,
        (production.local_threshold,),
        production.bank_thresholds,
    )
    batch = {}
    for n in (1, 256, 4096, len(raw_query)):
        if n == len(raw_query):
            timings = full_times
        else:
            indices = np.linspace(0, len(raw_query) - 1, n, dtype=int)
            selection = raw_query[indices]
            subset_mask, timings = measure(lambda selection=selection: inference(selection))
            np.testing.assert_array_equal(subset_mask, full_mask[indices])
        batch[n] = timings | {"rows_per_second": n / timings["median_s"]}

    def serialized(value: object) -> int:
        return len(pickle.dumps(value, protocol=5))

    cpu_model = next(
        row.split(":", 1)[1].strip()
        for row in Path("/proc/cpuinfo").read_text().splitlines()
        if row.startswith("model name")
    )
    mem_kib = int(Path("/proc/meminfo").read_text().splitlines()[0].split()[1])
    return {
        "fixture": {
            "stratum": STRATUM.name,
            "target": TARGET,
            "seed": SEED,
            "local_fit_rows": scientific.local_detectors.local_training_rows,
            "reference_rows": len(target.reference),
            "calibration_rows": len(target.calibration),
            "query_rows": len(raw_query),
            "features": raw_query.shape[1],
            "peers": len(models),
            "nominal_fpr": scientific.alpha.fraction,
            "campaign": str(path.relative_to(ROOT)),
            "content_digest": artifact.content_digest,
            "split_digest": expected.split_digest,
        },
        "environment": {
            "cpu_model": cpu_model,
            "available_ram_kib": mem_kib,
            "system": platform.platform(),
            "python": platform.python_version(),
            "packages": {p: version(p) for p in ("numpy", "scipy", "scikit-learn", "torch")},
            "threads": 1,
            "warmups_per_operation": 1,
            "repetitions": REPEATS,
        },
        "offline": {
            "shared_scaler": scaling_times,
            "peer_library": summarize([row[2] for row in library_trials]),
            "each_peer": {
                p.client.name: summarize([row[1][i] for row in library_trials])
                for i, p in enumerate(models)
            },
        },
        "onboarding": {
            "fit_and_evidence": fit_times,
            "calibration": cal_times,
            "full": onboard_times,
        },
        "inference": batch,
        "state_bytes_pickle_protocol_5": {
            "scaler": serialized(standardizer),
            "per_peer": [serialized(p.model) for p in models],
            "peers": serialized(models),
            "references": serialized((references, local.feature_reference, local.rarity_reference)),
            "target_total": serialized((references, local, thresholds)),
        },
        "validation": "Exact thresholds and full replay mask versus production; exact attack-type "
        "TPRs and FPR versus verified artifact; exact batch masks versus full replay.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    structlog.configure(wrapper_class=structlog.make_filtering_bound_logger(50))
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    with threadpool_limits(limits=1):
        result = run()
    with arguments.output.open("x") as handle:
        json.dump(result, handle, indent=2)
        handle.write("\n")


if __name__ == "__main__":
    main()
