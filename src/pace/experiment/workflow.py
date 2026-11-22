from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import structlog
from structlog.stdlib import BoundLogger

from pace.config import ResolvedConfiguration, configuration_for_protocol_variant
from pace.datasets.cache import resolve_clients, validate_dataset_clients
from pace.datasets.registry import dataset_source_files, load_dataset, resolve_study_stratum
from pace.experiment.artifacts import (
    CampaignOutcome,
    campaign_artifact_path,
    campaign_provenance,
    execution_log_path,
    reuse_or_write_artifact,
    reused_campaign,
    workflow_result,
)
from pace.experiment.logging_setup import configure_logging, execute_with_failure_logging
from pace.experiment.preflight import (
    MatrixVariant,
    matrix_variants,
    persist_budget_plan,
    plan_stratum_budgets,
)
from pace.experiment.runner import MatrixTrainingCache, run_dataset_study
from pace.experiment.source_integrity import require_stable_manifest, require_unchanged_sources
from pace.experiment.sources import baseline_source_files, digest_source_files
from pace.types import (
    ArtifactPath,
    CampaignWorkflowResult,
    CommandName,
    DatasetClientData,
    DatasetName,
    ExecutionPhase,
    LogEvent,
    ReplacementPolicy,
    StudyStratum,
)

logger = structlog.get_logger()


def _logged_workflow(
    dataset: DatasetName,
    stratum: StudyStratum,
    configuration: ResolvedConfiguration,
    operation: Callable[[ArtifactPath, BoundLogger], CampaignWorkflowResult],
) -> CampaignWorkflowResult:
    destination = campaign_artifact_path(
        configuration.runtime.output_root, stratum, configuration.scientific_digest
    )
    configure_logging(
        execution_log_path(configuration.runtime.output_root, CommandName.RUN),
        configuration.runtime.log_level,
    )
    logger = structlog.get_logger().bind(
        command=CommandName.RUN,
        dataset=dataset.name,
        study_stratum=stratum.name,
        execution_device=configuration.runtime.execution_device.name,
        configuration_digest=configuration.scientific_digest,
        artifact_path=destination.path.as_posix(),
    )
    return execute_with_failure_logging(
        lambda: operation(destination, logger),
        logger,
        LogEvent.CAMPAIGN_FAILED,
        destination.path,
    )


def run_dataset_workflow(
    clients: tuple[DatasetClientData, ...],
    source_files: tuple[Path, ...],
    configuration: ResolvedConfiguration,
    replacement_policy: ReplacementPolicy = ReplacementPolicy.PRESERVE_VALID,
    matrix_cache: MatrixTrainingCache | None = None,
) -> CampaignWorkflowResult:
    dataset = validate_dataset_clients(clients)
    return _logged_workflow(
        dataset,
        clients[0].study_stratum,
        configuration,
        lambda destination, logger: _execute_dataset_workflow(
            _WorkflowRequest(
                clients,
                source_files,
                clients[0].study_stratum,
                replacement_policy,
                matrix_cache,
            ),
            configuration,
            destination,
            logger,
        ),
    )


@dataclass(frozen=True, slots=True)
class MatrixRunResult:
    variant: MatrixVariant
    result: CampaignWorkflowResult


def run_dataset_matrix_workflow(
    clients: tuple[DatasetClientData, ...],
    source_files: tuple[Path, ...],
    configuration: ResolvedConfiguration,
    replacement_policy: ReplacementPolicy = ReplacementPolicy.PRESERVE_VALID,
) -> tuple[MatrixRunResult, ...]:
    matrix_cache = MatrixTrainingCache(
        clients, configuration.scientific.peer_training, configuration.splitting
    )
    raw_data_root = configuration.runtime.raw_data_root
    baseline = baseline_source_files(
        source_files, raw_data_root, configuration.runtime.verification
    )
    matrix_cache.source_baseline = baseline
    plan = plan_stratum_budgets(clients, configuration)
    persist_budget_plan(
        configuration.runtime.output_root, plan, baseline.digest, configuration.runtime.verification
    )
    results: list[MatrixRunResult] = []
    for variant in matrix_variants(plan.analyses, configuration.protocol_matrix.alpha_levels):
        logger.info(
            LogEvent.MATRIX_VARIANT_STARTED,
            analysis=variant.kind.name,
            alpha=variant.alpha.name,
            local_training_rows=variant.local_training_rows,
            target_count=len(variant.targets),
        )
        results.append(
            MatrixRunResult(
                variant,
                run_dataset_workflow(
                    clients,
                    source_files,
                    configuration_for_protocol_variant(
                        configuration, variant.alpha, variant.local_training_rows, variant.targets
                    ),
                    replacement_policy,
                    matrix_cache,
                ),
            )
        )
        require_stable_manifest(source_files, raw_data_root, baseline, ExecutionPhase.MATRIX)
    require_unchanged_sources(source_files, raw_data_root, baseline, ExecutionPhase.MATRIX)
    return tuple(results)


def run_registered_dataset_matrix_workflow(
    dataset: DatasetName,
    configuration: ResolvedConfiguration,
    stratum: StudyStratum | None = None,
    replacement_policy: ReplacementPolicy = ReplacementPolicy.PRESERVE_VALID,
) -> tuple[MatrixRunResult, ...]:
    selected_stratum = resolve_study_stratum(dataset, stratum)
    raw_data_root = configuration.runtime.raw_data_root
    source_files = dataset_source_files(raw_data_root, dataset, selected_stratum)
    clients = resolve_clients(
        lambda: (
            load_dataset(
                raw_data_root, configuration.runtime.lab_network, dataset, selected_stratum
            ).clients
        ),
        configuration,
        selected_stratum,
        digest_source_files(source_files, raw_data_root),
        logger,
    )
    return run_dataset_matrix_workflow(clients, source_files, configuration, replacement_policy)


@dataclass(frozen=True, slots=True)
class _WorkflowRequest:
    clients: tuple[DatasetClientData, ...] | Callable[[], tuple[DatasetClientData, ...]]
    source_files: tuple[Path, ...]
    stratum: StudyStratum
    replacement_policy: ReplacementPolicy
    matrix_cache: MatrixTrainingCache | None


def _execute_dataset_workflow(
    request: _WorkflowRequest,
    configuration: ResolvedConfiguration,
    destination: ArtifactPath,
    initial_logger: BoundLogger,
) -> CampaignWorkflowResult:
    clients, source_files = request.clients, request.source_files
    stratum, matrix_cache = request.stratum, request.matrix_cache
    replacement_policy = request.replacement_policy
    dataset = stratum.dataset
    shared_baseline = None if matrix_cache is None else matrix_cache.source_baseline
    baseline = shared_baseline or baseline_source_files(
        source_files, configuration.runtime.raw_data_root, configuration.runtime.verification
    )
    input_digest = baseline.digest
    provenance = campaign_provenance(configuration, baseline, stratum, clients)
    logger = initial_logger.bind(
        input_digest=input_digest,
        implementation_digest=provenance.implementation_digest,
        preprocessing_digest=provenance.preprocessing_digest,
    )
    if destination.path.exists() and replacement_policy is ReplacementPolicy.PRESERVE_VALID:
        return reused_campaign(destination, provenance, logger)
    logger.info(
        LogEvent.CAMPAIGN_STARTED, dataset=dataset.name, source_file_count=len(source_files)
    )
    resolved_clients = resolve_clients(clients, configuration, stratum, input_digest, logger)
    targets = (
        run_dataset_study(resolved_clients, configuration)
        if matrix_cache is None
        else run_dataset_study(resolved_clients, configuration, matrix_cache)
    )
    verify_sources = (
        require_unchanged_sources if shared_baseline is None else require_stable_manifest
    )
    verify_sources(source_files, configuration.runtime.raw_data_root, baseline)
    outcome = CampaignOutcome.from_targets(targets)
    artifact, reuse_state = reuse_or_write_artifact(
        destination.path, outcome, provenance, replacement_policy
    )
    logger.info(
        LogEvent.CAMPAIGN_COMPLETED,
        target_count=outcome.target_count,
        artifact_path=destination.path.as_posix(),
        content_digest=artifact.content_digest,
        state=reuse_state.name,
    )
    return workflow_result(destination, artifact.content_digest, reuse_state, outcome)
