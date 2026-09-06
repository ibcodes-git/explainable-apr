import json
from pathlib import Path

from explainable_apr.datasets.dataset_loader import DatasetLoader
from explainable_apr.evaluation.repair_validator import RepairValidator
from explainable_apr.experiment_runner import ExperimentRunner
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.qwen_backend import QwenBackend
from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.utils.result_writer import ResultWriter


def main():
    dataset_root = Path("data/raw/QuixBugs")

    loader = DatasetLoader(dataset_root)
    example = loader.load_quixbugs("gcd")

    backend = QwenBackend()
    client = LLMClient(backend=backend)

    repair_engine = RepairEngine(client)
    explanation_engine = ExplanationEngine(client)
    result_writer = ResultWriter()

    runner = ExperimentRunner(
        repair_engine=repair_engine,
        explanation_engine=explanation_engine,
        result_writer=result_writer,
    )

    output_path = runner.run(
        bug_id=f"quixbugs_{example['bug_id']}_qwen_001",
        buggy_code=example["buggy_code"],
        metadata={
            "dataset": example["dataset"],
            "language": example["language"],
            "benchmark_bug_id": example["bug_id"],
            "experiment_type": "quixbugs_real_qwen",
        },
    )

    with output_path.open("r", encoding="utf-8") as file:
        result = json.load(file)

    validator = RepairValidator(dataset_root)

    validation = validator.validate_quixbugs(
        bug_id=example["bug_id"],
        repaired_code=result["repaired_code"],
    )

    result["validation"] = validation

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            indent=2,
            ensure_ascii=False,
        )

    print("Experiment completed successfully.")
    print(f"Result saved to: {output_path}")
    print()

    print("=== VALIDATION RESULT ===")
    print("Tests passed:", validation["tests_passed"])
    print("Tests failed:", validation["tests_failed"])
    print("Errors:", validation["tests_errors"])
    print("Repair correct:", validation["test_success"])

    print()
    print("Reference implementation:")
    print(example["reference_code"])


if __name__ == "__main__":
    main()