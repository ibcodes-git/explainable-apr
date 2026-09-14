import json
import tempfile
from pathlib import Path

from explainable_apr.experiment_runner import ExperimentRunner
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.mock_backend import MockBackend
from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.utils.result_writer import ResultWriter
from explainable_apr.evaluation.faithfulness import FaithfulnessEvaluator


def main():
    buggy_code = """def add(a, b):
    return a - b
"""

    client = LLMClient(backend=MockBackend())

    repair_engine = RepairEngine(client)
    explanation_engine = ExplanationEngine(client)

    with tempfile.TemporaryDirectory() as temp_dir:
        result_writer = ResultWriter(output_dir=Path(temp_dir))

        runner = ExperimentRunner(
            repair_engine=repair_engine,
            explanation_engine=explanation_engine,
            result_writer=result_writer,
            faithfulness_evaluator=FaithfulnessEvaluator(),
        )

        output_path = runner.run(
            bug_id="synthetic_add_001",
            buggy_code=buggy_code,
            metadata={
                "dataset": "synthetic",
                "language": "python",
            },
        )

        assert output_path.exists()

        with output_path.open("r", encoding="utf-8") as file:
            result = json.load(file)

        assert result["bug_id"] == "synthetic_add_001"
        assert result["buggy_code"] == buggy_code
        assert result["repaired_code"]

        assert "structured" in result["explanations"]
        assert "freeform" in result["explanations"]
        assert "cot" in result["explanations"]

        assert "faithfulness" in result
        assert "structured" in result["faithfulness"]
        assert "freeform" in result["faithfulness"]
        assert "cot" in result["faithfulness"]

        assert "patch_reference_score" in result["faithfulness"]["structured"]
        assert "patch_reference_score" in result["faithfulness"]["freeform"]
        assert "patch_reference_score" in result["faithfulness"]["cot"]

        assert result["metadata"]["dataset"] == "synthetic"
        assert result["metadata"]["language"] == "python"
        assert result["metadata"]["runtime_backend"] == "MockBackend"

        print("ExperimentRunner integration test passed.")
        print()
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()