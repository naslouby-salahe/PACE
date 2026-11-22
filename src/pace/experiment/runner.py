from dataclasses import dataclass, field, replace
from math import isclose

import numpy as np
import structlog

from pace.config import (
    LocalBankSettings,
    LocalDetectorSettings,
    PeerTrainingSettings,
    ResolvedConfiguration,
    ScientificSettings,
    SplitSettings,
)
from pace.core.decision import ChannelBudgets
from pace.datasets.cache import validate_dataset_clients
from pace.experiment.arms import (
    ArmContext,
    bonferroni_decisions,
    evaluate_arms,
    max_fusion_decisions,
    protected_channel_decisions,
)
from pace.experiment.baselines.evaluate import BaselineCache, baseline_curves
from pace.experiment.curves import allocation_audit, standard_curves
from pace.experiment.inputs import (
    LocalEvidence,
    PeerEvidence,
    PeerExpert,
    PreparedDevice,
    TargetFrame,
    build_target_frame,
    compute_local_evidence,
    compute_peer_evidence,
    fit_peer_experts,
    prepare_device,
)
from pace.experiment.sources import (
    SourceBaseline,
)
from pace.experiment.splitting import (
    assess_target_eligibility,
    digest_split_plan,
    fit_pooled_standardizer,
    plan_client_split,
)
from pace.types import (
    AlphaLevel,
    AttackTypePerformance,
    BudgetMultiplier,
    BudgetSweepPerformance,
    ChannelDecisions,
    ClientName,
    DatasetClientData,
    DatasetClientId,
    DatasetValidationError,
    ExecutionDevice,
    LearningSeed,
    LogEvent,
    MaxFusionDecisions,
    ModelSeedProvenance,
    SeedDomain,
    TargetCohortRole,
    TargetPerformance,
)

logger = structlog.get_logger()


@dataclass(frozen=True, slots=True)
class _LocalKey:
    client: DatasetClientId
    detectors: LocalDetectorSettings
    bank: LocalBankSettings
    device: ExecutionDevice


@dataclass(frozen=True, slots=True)
class _PerformanceKey:
    local: _LocalKey
    alpha: AlphaLevel


@dataclass(slots=True)
class _SeedModels:
    experts: tuple[PeerExpert, ...]
    frames: dict[DatasetClientId, TargetFrame]
    prepared: tuple[PreparedDevice, ...]
    baselines: BaselineCache = field(default_factory=BaselineCache)
    peer_evidence: dict[DatasetClientId, PeerEvidence] = field(
        default_factory=dict[DatasetClientId, PeerEvidence]
    )
    local_evidence: dict[_LocalKey, LocalEvidence] = field(
        default_factory=dict[_LocalKey, LocalEvidence]
    )
    performances: dict[_PerformanceKey, TargetPerformance] = field(
        default_factory=dict[_PerformanceKey, TargetPerformance]
    )


@dataclass(slots=True)
class MatrixTrainingCache:
    clients: tuple[DatasetClientData, ...]
    peer_training: PeerTrainingSettings
    splitting: SplitSettings
    prepared: tuple[PreparedDevice, ...] | None = None
    source_baseline: SourceBaseline | None = None
    frames: dict[DatasetClientId, TargetFrame] = field(
        default_factory=dict[DatasetClientId, TargetFrame]
    )
    models_by_seed: dict[LearningSeed, _SeedModels] = field(
        default_factory=dict[LearningSeed, _SeedModels]
    )


def prepare_clients(
    devices: tuple[DatasetClientData, ...], configuration: ResolvedConfiguration
) -> tuple[PreparedDevice, ...]:
    validate_dataset_clients(devices)
    peer_pool = sorted(
        (
            device
            for device in devices
            if device.target_cohort_role is not TargetCohortRole.OUTSIDE_PEER_POOL
        ),
        key=lambda item: item.client.name,
    )
    if not peer_pool:
        raise DatasetValidationError("Dataset campaign has no clients in its frozen peer pool")
    ordered = tuple(
        replace(
            device,
            attack_captures=tuple(
                sorted(device.attack_captures, key=lambda capture: capture.attack_type.identifier)
            ),
        )
        for device in peer_pool
    )
    plans = tuple(
        plan_client_split(
            device.client,
            device.study_stratum,
            device.benign_source_order,
            device.attack_captures,
            configuration.splitting,
        )
        for device in ordered
    )
    standardizer = fit_pooled_standardizer(
        tuple(
            device.benign_features[plan.benign_roles.training]
            for device, plan in zip(ordered, plans, strict=True)
        )
    )
    return tuple(
        prepare_device(device, plan, standardizer)
        for device, plan in zip(ordered, plans, strict=True)
    )


def _sweep_performance(
    decisions: ChannelDecisions, frame: TargetFrame, multiplier: BudgetMultiplier
) -> BudgetSweepPerformance:
    return BudgetSweepPerformance(
        multiplier=multiplier,
        detection_rate=np.mean(frame.detection_rates(decisions.combined_alerts)).item(),
        false_alert_rate=frame.false_alert_rate(decisions.combined_alerts),
    )


@dataclass(frozen=True, slots=True)
class _TargetInputs:
    frame: TargetFrame
    peers: PeerEvidence
    local: LocalEvidence


def _target_inputs(
    target: PreparedDevice,
    peer_experts: tuple[PeerExpert, ...],
    models: _SeedModels,
    configuration: ResolvedConfiguration,
    seed: LearningSeed,
) -> _TargetInputs:
    client = target.client
    frame = models.frames.get(client)
    if frame is None:
        frame = models.frames[client] = build_target_frame(
            target,
            configuration.scientific.evaluation_role,
            configuration.scientific.local_detectors.local_training_rows,
        )
    peers = models.peer_evidence.get(client)
    if peers is None:
        peers = models.peer_evidence[client] = compute_peer_evidence(peer_experts, frame)
    local_key = _LocalKey(
        client,
        configuration.scientific.local_detectors,
        configuration.scientific.local_bank,
        configuration.runtime.execution_device,
    )
    local = models.local_evidence.get(local_key)
    if local is None:
        local = models.local_evidence[local_key] = compute_local_evidence(
            target, frame, configuration, seed, peers
        )
    return _TargetInputs(frame, peers, local)


@dataclass(frozen=True, slots=True)
class _CampaignDecisions:
    protected: ChannelDecisions
    max_fusion: MaxFusionDecisions
    bonferroni: ChannelDecisions
    budget_sweep: tuple[BudgetSweepPerformance, ...]


def _campaign_decisions(
    frame: TargetFrame,
    peers: PeerEvidence,
    local: LocalEvidence,
    scientific: ScientificSettings,
) -> _CampaignDecisions:
    budgets = ChannelBudgets.split(scientific.alpha.fraction, scientific.reserve_fraction)

    def protected(multiplier: BudgetMultiplier) -> ChannelDecisions:
        return protected_channel_decisions(
            local, peers.window(), scientific, budgets.scaled(multiplier)
        )

    decisions = protected(1.0)
    budget_sweep = tuple(
        _sweep_performance(
            decisions if isclose(multiplier, 1.0) else protected(multiplier), frame, multiplier
        )
        for multiplier in scientific.budget_sweep_multipliers.for_alpha(scientific.alpha)
    )
    max_fusion = max_fusion_decisions(local, peers, scientific, budgets)
    bonferroni = bonferroni_decisions(local, peers, scientific, budgets)
    return _CampaignDecisions(decisions, max_fusion, bonferroni, budget_sweep)


def _attack_type_performances(
    frame: TargetFrame, decisions: _CampaignDecisions
) -> tuple[AttackTypePerformance, ...]:
    combined, local, max_fusion, peer_union, bonferroni = map(
        frame.detection_rates,
        (
            decisions.protected.combined_alerts,
            decisions.protected.local_alerts,
            decisions.max_fusion.combined_alerts,
            decisions.protected.peer_alerts,
            decisions.bonferroni.combined_alerts,
        ),
    )
    return tuple(
        AttackTypePerformance(
            attack_type=attack.attack_type,
            test_rows=attack.features.shape[0],
            detection_rate=combined[index],
            local_detection_rate=local[index],
            max_fusion_detection_rate=max_fusion[index],
            peer_union_detection_rate=peer_union[index],
            bonferroni_detection_rate=bonferroni[index],
        )
        for index, attack in enumerate(frame.held_out)
    )


def _peer_devices(
    models: _SeedModels, peer_experts: tuple[PeerExpert, ...]
) -> tuple[PreparedDevice, ...]:
    by_client = {device.client: device for device in models.prepared}
    return tuple(by_client[expert.client] for expert in peer_experts)


def _cached_performance(
    target: PreparedDevice,
    models: _SeedModels,
    configuration: ResolvedConfiguration,
    seed: LearningSeed,
) -> TargetPerformance:
    scientific = configuration.scientific
    key = _PerformanceKey(
        _LocalKey(
            target.client,
            scientific.local_detectors,
            scientific.local_bank,
            configuration.runtime.execution_device,
        ),
        scientific.alpha,
    )
    cached = models.performances.get(key)
    if cached is None:
        cached = models.performances[key] = _target_performance(target, models, configuration, seed)
    return cached


def _target_performance(
    target: PreparedDevice,
    models: _SeedModels,
    configuration: ResolvedConfiguration,
    seed: LearningSeed,
) -> TargetPerformance:
    client = target.client
    peer_experts = tuple(expert for expert in models.experts if expert.client != client)
    if len(peer_experts) < configuration.scientific.minimum_peer_count:
        raise DatasetValidationError("Target has fewer eligible peers than the configured minimum")
    if not target.split.attack_splits:
        raise DatasetValidationError("Target has no eligible held-out attack types")
    inputs = _target_inputs(target, peer_experts, models, configuration, seed)
    frame, peers, local = inputs.frame, inputs.peers, inputs.local
    decisions = _campaign_decisions(frame, peers, local, configuration.scientific)
    return TargetPerformance(
        target=client,
        seed=seed,
        split_digest=digest_split_plan(target.split),
        peer_model_seeds=tuple(
            ModelSeedProvenance(expert.client, expert.seed, SeedDomain.PEER_MODEL)
            for expert in peer_experts
        ),
        local_model_seed=ModelSeedProvenance(client, local.seed, SeedDomain.LOCAL_MODEL),
        benign_test_rows=frame.benign_count,
        realized_false_alert_rate=frame.false_alert_rate(decisions.protected.combined_alerts),
        attack_types=_attack_type_performances(frame, decisions),
        local_false_alert_rate=frame.false_alert_rate(decisions.protected.local_alerts),
        max_fusion_false_alert_rate=frame.false_alert_rate(decisions.max_fusion.combined_alerts),
        peer_union_false_alert_rate=frame.false_alert_rate(decisions.protected.peer_alerts),
        bonferroni_false_alert_rate=frame.false_alert_rate(decisions.bonferroni.combined_alerts),
        peer_count=len(peer_experts),
        budget_sweep=decisions.budget_sweep,
        study_stratum=target.study_stratum,
        arms=evaluate_arms(ArmContext(configuration, target, frame, peers, local)),
        curves=(
            *standard_curves(frame, peers, local, configuration.scientific),
            *baseline_curves(
                target,
                _peer_devices(models, peer_experts),
                frame,
                configuration.scientific,
                seed,
                models.baselines,
            ),
        ),
        allocation=allocation_audit(decisions.protected, frame, peers, configuration.scientific),
    )


def _cohort_targets(
    eligible: tuple[PreparedDevice, ...], cohort: tuple[ClientName, ...]
) -> tuple[PreparedDevice, ...]:
    if not cohort:
        return eligible
    unknown = set(cohort) - {target.client.name for target in eligible}
    if unknown:
        raise DatasetValidationError(
            f"Target cohort names clients outside the eligible study targets: {sorted(unknown)}"
        )
    return tuple(target for target in eligible if target.client.name in cohort)


def _run_seed(
    cache: MatrixTrainingCache, configuration: ResolvedConfiguration, seed: LearningSeed
) -> tuple[TargetPerformance, ...]:
    if cache.prepared is None:
        cache.prepared = prepare_clients(cache.clients, configuration)
        logger.info(LogEvent.CAMPAIGN_PREPARED, client_count=len(cache.prepared))
    prepared = cache.prepared
    models = cache.models_by_seed.get(seed)
    if models is None:
        models = cache.models_by_seed[seed] = _SeedModels(
            fit_peer_experts(prepared, configuration, seed), cache.frames, prepared
        )
    declared_targets = tuple(
        target
        for target in prepared
        if target.target_cohort_role is TargetCohortRole.REPORTED_TARGET
    )
    eligible_targets = tuple(
        target
        for target in prepared
        if target.target_cohort_role
        not in {TargetCohortRole.PEER_ONLY, TargetCohortRole.OUTSIDE_PEER_POOL}
        and assess_target_eligibility(
            len(target.split.attack_splits),
            len(target.split.benign_roles.calibration),
            sum(expert.client != target.client for expert in models.experts),
            configuration.splitting.minimum_calibration_rows,
            configuration.scientific.minimum_peer_count,
        ).is_eligible
    )
    if declared_targets and len(eligible_targets) != len(declared_targets):
        eligible_ids = {target.client for target in eligible_targets}
        excluded_ids = tuple(
            target.client.name for target in declared_targets if target.client not in eligible_ids
        )
        raise DatasetValidationError(
            f"Reported study targets fail configured eligibility: {excluded_ids}"
        )
    if not eligible_targets:
        raise DatasetValidationError("No target satisfies the frozen eligibility rules")
    selected_targets = _cohort_targets(eligible_targets, configuration.scientific.target_clients)
    performances = tuple(
        _cached_performance(target, models, configuration, seed) for target in selected_targets
    )
    logger.info(LogEvent.CAMPAIGN_SEED_COMPLETED, seed=seed, target_count=len(performances))
    return performances


def run_dataset_study(
    clients: tuple[DatasetClientData, ...],
    configuration: ResolvedConfiguration,
    matrix_cache: MatrixTrainingCache | None = None,
) -> tuple[TargetPerformance, ...]:
    if matrix_cache is None:
        matrix_cache = MatrixTrainingCache(
            clients, configuration.scientific.peer_training, configuration.splitting
        )
    elif matrix_cache.clients is not clients:
        raise DatasetValidationError("Matrix training cache belongs to different client data")
    elif (
        matrix_cache.peer_training != configuration.scientific.peer_training
        or matrix_cache.splitting != configuration.splitting
    ):
        raise DatasetValidationError("Matrix training cache has incompatible peer training inputs")
    return tuple(
        result
        for seed in configuration.scientific.learning_seeds
        for result in _run_seed(matrix_cache, configuration, seed)
    )
