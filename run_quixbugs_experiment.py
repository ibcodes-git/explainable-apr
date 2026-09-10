from pathlib import Path

from explainable_apr.datasets.dataset_loader import DatasetLoader
from explainable_apr.experiment_runner import ExperimentRunner
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.qwen_backend import QwenBackend
from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.utils.result_writer import ResultWriter
from explainable_apr.evaluation.repair_validator import RepairValidator


def main():
    dataset_root = Path("data/raw/QuixBugs")

    loader = DatasetLoader(dataset_root)
    example = loader.load_quixbugs("gcd")

    backend = QwenBackend()
    client = LLMClient(backend=backend)

    repair_engine = RepairEngine(client)
    explanation_engine = ExplanationEngine(client)
    result_writer = ResultWriter()
    validator = RepairValidator(dataset_root)

    runner = ExperimentRunner(
        repair_engine=repair_engine,
        explanation_engine=explanation_engine,
        result_writer=result_writer,
        validator=validator,
    )

    output_path = runner.run(
        bug_id=f"quixbugs_{example['bug_id']}_qwen_001",
        buggy_code=example["buggy_code"],
        benchmark_bug_id=example["bug_id"],
        metadata={
            "dataset": example["dataset"],
            "language": example["language"],
            "benchmark_bug_id": example["bug_id"],
            "experiment_type": "quixbugs_real_qwen",
        },
    )

    print("Experiment completed successfully.")
    print(f"Result saved to: {output_path}")
    print()
    print("Reference implementation:")
    print(example["reference_code"])


if __name__ == "__main__":
    main()