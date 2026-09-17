from pathlib import Path
from typing import Any, Dict

from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.evaluation.repair_validator import RepairValidator
from explainable_apr.utils.result_writer import ResultWriter
from explainable_apr.evaluation.faithfulness import FaithfulnessEvaluator


MAX_VALIDATION_FIELD_CHARS = 4000


class ExperimentRunner:
    """Run one complete explainable APR experiment."""

    def __init__(
        self,
        repair_engine: RepairEngine,
        explanation_engine: ExplanationEngine,
        result_writer: ResultWriter,
        validator: RepairValidator | None = None,
        faithfulness_evaluator: FaithfulnessEvaluator | None = None,
    ):
        self.repair_engine = repair_engine
        self.explanation_engine = explanation_engine
        self.result_writer = result_writer
        self.validator = validator
        self.faithfulness_evaluator = faithfulness_evaluator

    def run(
        self,
        bug_id: str,
        buggy_code: str,
        metadata: Dict[str, Any] | None = None,
        benchmark_bug_id: str | None = None,
    ) -> Path:
        """Run repair, validation, explanations, and persist the result."""

        if not bug_id or not bug_id.strip():
            raise ValueError("bug_id must not be empty")

        if not buggy_code or not buggy_code.strip():
            raise ValueError("buggy_code must not be empty")

        repaired_code = self.repair_engine.generate_repair(buggy_code)

        validation = None

        if self.validator is not None:
            if not benchmark_bug_id:
                raise ValueError(
                    "benchmark_bug_id is required when a validator is provided"
                )

            validation = self._truncate_validation(
                self.validator.validate_quixbugs(
                    bug_id=benchmark_bug_id,
                    repaired_code=repaired_code,
                )
            )

        explanations = self.explanation_engine.generate_all_explanations(
            buggy_code=buggy_code,
            repaired_code=repaired_code,
        )

        faithfulness = None

        if self.faithfulness_evaluator is not None:
            faithfulness = {
                method: self.faithfulness_evaluator.evaluate(
                    buggy_code=buggy_code,
                    repaired_code=repaired_code,
                    explanation=explanation,
                )
                for method, explanation in explanations.items()
            }

        experiment_metadata = dict(metadata or {})

        experiment_metadata["runtime_backend"] = (
            self.repair_engine._client._backend.__class__.__name__
        )

        return self.result_writer.save_experiment(
            bug_id=bug_id,
            buggy_code=buggy_code,
            repaired_code=repaired_code,
            explanations=explanations,
            validation=validation,
            metadata=experiment_metadata,
            faithfulness=faithfulness,
        )

    @staticmethod
    def _truncate_validation(
        validation: Dict[str, Any] | None,
    ) -> Dict[str, Any] | None:
        """Cap stdout/stderr length before persisting to JSON.

        pytest prints full assertion diffs on failure. For bugs with large
        inputs (e.g. mergesort), this produces multi-megabyte stdout that
        is not useful in the persisted result and bloats the results dir.
        """
        if not validation:
            return validation

        truncated = dict(validation)

        for field in ("stdout", "stderr"):
            value = truncated.get(field)

            if (
                isinstance(value, str)
                and len(value) > MAX_VALIDATION_FIELD_CHARS
            ):
                original_len = len(value)
                truncated[field] = (
                    value[:MAX_VALIDATION_FIELD_CHARS]
                    + f"\n...[truncated from {original_len} chars]"
                )

        return truncated