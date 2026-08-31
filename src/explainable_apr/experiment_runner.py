from pathlib import Path
from typing import Any, Dict

from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.utils.result_writer import ResultWriter


class ExperimentRunner:
    """Run one complete explainable APR experiment."""

    def __init__(
        self,
        repair_engine: RepairEngine,
        explanation_engine: ExplanationEngine,
        result_writer: ResultWriter,
    ):
        self.repair_engine = repair_engine
        self.explanation_engine = explanation_engine
        self.result_writer = result_writer

    def run(
        self,
        bug_id: str,
        buggy_code: str,
        metadata: Dict[str, Any] | None = None,
    ) -> Path:
        """Run repair, generate explanations, and persist the result."""

        if not bug_id or not bug_id.strip():
            raise ValueError("bug_id must not be empty")

        if not buggy_code or not buggy_code.strip():
            raise ValueError("buggy_code must not be empty")

        repaired_code = self.repair_engine.generate_repair(buggy_code)

        explanations = self.explanation_engine.generate_all_explanations(
            buggy_code=buggy_code,
            repaired_code=repaired_code,
        )

        experiment_metadata = dict(metadata or {})

        experiment_metadata["runtime_backend"] = (
            self.repair_engine._client._backend.__class__.__name__
            )
        return self.result_writer.save_experiment(
            bug_id=bug_id,
            buggy_code=buggy_code,
            repaired_code=repaired_code,
            explanations=explanations,
            metadata=experiment_metadata,
        )
