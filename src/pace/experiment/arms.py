from collections.abc import Callable
from dataclasses import dataclass

import numpy as np
import structlog

from pace.config import ResolvedConfiguration, ScientificSettings
from pace.core.decision import (
    ChannelBudgets,
    ChannelEvidence,
    PeerWindow,
    TieredLocalEvidence,
    apply_bonferroni_local_peer_rule,
    apply_local_union_peer_rule,
    apply_max_fusion_rule,
    apply_protected_local_peer_rule,
    apply_tiered_local_peer_rule,
    block_max_threshold,
    consecutive_blocks,
    evaluate_peer_union,
)
from pace.experiment.inputs import LocalEvidence, PeerEvidence, PreparedDevice, TargetFrame
from pace.experiment.models import (
    LocalBankEvidence,
    LocalBankResponses,
    margin_response_bank,
    select_local_training_rows,
)
from pace.types import (
    AnchorBudgetPolicy,
    ArmPerformance,
    BankDesign,
    BooleanArray,
    CalibrationMode,
    ChannelDecisions,
    FalseAlarmBudget,
    FloatMatrix,
    LocalDetectorSeed,
    LogEvent,
    MaxFusionDecisions,
    ReserveFraction,
    StudyArm,
    TieredCalibrationRule,
    UnionCalibration,
)

logger = structlog.get_logger()


def union_calibration(
    scientific: ScientificSettings, mode: CalibrationMode | None = None
) -> UnionCalibration:
    return UnionCalibration(
        scale_cap=scientific.joint_scale_cap,
        scale_iterations=scientific.joint_scale_iterations,
        mode=scientific.calibration_mode if mode is None else mode,
        folds=scientific.cross_fit_folds,
        resolution_rows=scientific.resolution_rows,
    )


def calibration_rule(
    scientific: ScientificSettings,
    policy: AnchorBudgetPolicy | None = None,
    mode: CalibrationMode | None = None,
    design: BankDesign | None = None,
) -> TieredCalibrationRule:
    bank = scientific.local_bank
    return TieredCalibrationRule(
        anchor_share=bank.anchor_share,
        anchor_policy=bank.anchor_budget_policy if policy is None else policy,
        union=union_calibration(scientific, mode),
        design=bank.design if design is None else design,
    )


def designed_decisions(
    local: TieredLocalEvidence,
    peers: PeerWindow,
    scientific: ScientificSettings,
    budgets: ChannelBudgets,
    rule: TieredCalibrationRule,
) -> ChannelDecisions:
    return apply_tiered_local_peer_rule(
        local, peers, scientific.calibration_block_size, budgets, rule
    )


def protected_channel_decisions(
    local: LocalEvidence,
    peers: PeerWindow,
    scientific: ScientificSettings,
    budgets: ChannelBudgets,
    rule: TieredCalibrationRule | None = None,
) -> ChannelDecisions:
    selected = calibration_rule(scientific) if rule is None else rule
    return designed_decisions(
        local.tiered(design=selected.design), peers, scientific, budgets, selected
    )


def max_fusion_decisions(
    local: LocalEvidence,
    peers: PeerEvidence,
    scientific: ScientificSettings,
    budgets: ChannelBudgets,
) -> MaxFusionDecisions:
    return apply_max_fusion_rule(
        ChannelEvidence(local.calibration, local.query, peers.max_fusion_window()),
        scientific.calibration_block_size,
        budgets,
    )


def bonferroni_decisions(
    local: LocalEvidence,
    peers: PeerEvidence,
    scientific: ScientificSettings,
    budgets: ChannelBudgets,
) -> ChannelDecisions:
    return apply_bonferroni_local_peer_rule(
        ChannelEvidence(local.calibration, local.query, peers.window()),
        scientific.calibration_block_size,
        budgets,
    )


@dataclass(frozen=True, slots=True)
class BankArmContext:
    scientific: ScientificSettings
    target: PreparedDevice
    peers: PeerEvidence
    local: LocalEvidence
    budgets: ChannelBudgets


def _tiered_arm_alerts(context: BankArmContext, bank: LocalBankEvidence) -> BooleanArray:
    scientific = context.scientific
    rule = calibration_rule(scientific)
    return designed_decisions(
        context.local.tiered(bank, rule.design),
        context.peers.window(),
        scientific,
        context.budgets,
        rule,
    ).combined_alerts


def _union_arm_alerts(
    context: BankArmContext,
    calibration: FloatMatrix,
    query: FloatMatrix,
    shares: tuple[FalseAlarmBudget, ...] | None,
) -> BooleanArray:
    scientific = context.scientific
    return apply_local_union_peer_rule(
        ChannelEvidence(calibration, query, context.peers.window()),
        scientific.calibration_block_size,
        context.budgets,
        union_calibration(scientific),
        shares,
    ).combined_alerts


def _single_union_alerts(context: BankArmContext, bank: LocalBankEvidence) -> BooleanArray:
    anchor_share = context.scientific.local_bank.anchor_share
    expert_count = bank.calibration.shape[0]
    return _union_arm_alerts(
        context,
        np.vstack((bank.calibration, bank.anchor_calibration[np.newaxis, :])),
        np.vstack((bank.query, bank.anchor_query[np.newaxis, :])),
        (*((1.0 - anchor_share) / expert_count,) * expert_count, anchor_share),
    )


def mean_ensemble_local_alerts(context: BankArmContext) -> BooleanArray:
    scientific = context.scientific
    return apply_protected_local_peer_rule(
        ChannelEvidence(context.local.calibration, context.local.query, context.peers.window()),
        scientific.calibration_block_size,
        context.budgets,
        union_calibration(scientific, CalibrationMode.IN_SAMPLE),
    ).combined_alerts


def _margin_response_alerts(context: BankArmContext, bank: LocalBankEvidence) -> BooleanArray:
    scientific = context.scientific
    peers = context.peers
    training = select_local_training_rows(
        context.target.training, scientific.local_detectors.local_training_rows
    )
    responses = LocalBankResponses(
        np.stack([expert.model.margins(training) for expert in peers.experts], axis=1),
        peers.reference_margins.T,
        peers.calibration_margins.T,
        peers.query_margins.T,
    )
    replaced = margin_response_bank(
        bank, responses, scientific.local_bank, LocalDetectorSeed(context.local.seed)
    )
    return _tiered_arm_alerts(context, replaced)


def bank_arm_alerts(
    context: BankArmContext, arm: StudyArm, bank: LocalBankEvidence
) -> BooleanArray:
    match arm:
        case StudyArm.BANK_WITHOUT_ANCHOR:
            return _union_arm_alerts(context, bank.calibration, bank.query, None)
        case StudyArm.BANK_SINGLE_UNION:
            return _single_union_alerts(context, bank)
        case StudyArm.RESPONSE_ON_MARGINS:
            return _margin_response_alerts(context, bank)
        case _:
            return _tiered_arm_alerts(context, bank.without_family(arm.removed_expert_family))


@dataclass(frozen=True, slots=True)
class ArmContext:
    configuration: ResolvedConfiguration
    target: PreparedDevice
    frame: TargetFrame
    peers: PeerEvidence
    local: LocalEvidence


def _alpha_budgets(context: ArmContext, reserve: ReserveFraction | None = None) -> ChannelBudgets:
    scientific = context.configuration.scientific
    return ChannelBudgets.split(
        scientific.alpha.fraction, scientific.reserve_fraction if reserve is None else reserve
    )


def _reserve_alerts(context: ArmContext, reserve: ReserveFraction) -> BooleanArray:
    return protected_channel_decisions(
        context.local,
        context.peers.window(),
        context.configuration.scientific,
        _alpha_budgets(context, reserve),
    ).combined_alerts


def _fused_peer_alerts(
    context: ArmContext, fuse: Callable[[FloatMatrix], FloatMatrix]
) -> BooleanArray:
    return protected_channel_decisions(
        context.local,
        PeerWindow(fuse(context.peers.calibration_evidence), fuse(context.peers.query_evidence)),
        context.configuration.scientific,
        _alpha_budgets(context),
    ).combined_alerts


def _mean_fusion(evidence: FloatMatrix) -> FloatMatrix:
    return np.mean(evidence, axis=0, keepdims=True)


def _max_fusion(evidence: FloatMatrix) -> FloatMatrix:
    return np.max(evidence, axis=0, keepdims=True)


def _local_only_alerts(context: ArmContext) -> BooleanArray:
    scientific = context.configuration.scientific
    threshold = block_max_threshold(
        consecutive_blocks(context.local.calibration, scientific.calibration_block_size),
        scientific.alpha.fraction,
    )
    return context.local.query > threshold


def _no_local_alerts(context: ArmContext) -> BooleanArray:
    scientific = context.configuration.scientific
    _, alerts = evaluate_peer_union(
        context.peers.calibration_evidence,
        context.peers.query_evidence,
        scientific.calibration_block_size,
        scientific.alpha.fraction,
        union_calibration(scientific, CalibrationMode.IN_SAMPLE),
    )
    return alerts


def _local_branch_alerts(context: ArmContext, arm: StudyArm) -> BooleanArray:
    bank_context = BankArmContext(
        context.configuration.scientific,
        context.target,
        context.peers,
        context.local,
        _alpha_budgets(context),
    )
    if arm is StudyArm.MEAN_ENSEMBLE_LOCAL_BRANCH:
        return mean_ensemble_local_alerts(bank_context)
    return bank_arm_alerts(bank_context, arm, context.local.bank)


def _arm_alerts(context: ArmContext, arm: StudyArm) -> BooleanArray:
    match arm:
        case StudyArm.NO_LOCAL_CHANNEL:
            return _no_local_alerts(context)
        case StudyArm.LOCAL_ONLY:
            return _local_only_alerts(context)
        case StudyArm.RESERVE_QUARTER:
            return _reserve_alerts(context, arm.reserve_variant)
        case StudyArm.PEER_MEAN_FUSION:
            return _fused_peer_alerts(context, _mean_fusion)
        case StudyArm.PEER_MAX_FUSION:
            return _fused_peer_alerts(context, _max_fusion)
        case _:
            return _local_branch_alerts(context, arm)


def _arm_performance(context: ArmContext, arm: StudyArm) -> ArmPerformance:
    alerts = _arm_alerts(context, arm)
    return ArmPerformance(
        arm=arm,
        false_alert_rate=context.frame.false_alert_rate(alerts),
        detection_rates=context.frame.detection_rates(alerts),
    )


def evaluate_arms(context: ArmContext) -> tuple[ArmPerformance, ...]:
    performances = tuple(
        _arm_performance(context, arm) for arm in context.configuration.scientific.study_arms
    )
    logger.debug(
        LogEvent.ARMS_EVALUATED, client=context.target.client.name, arm_count=len(performances)
    )
    return performances
