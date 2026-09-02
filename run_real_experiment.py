from explainable_apr.experiment_runner import ExperimentRunner
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.qwen_backend import QwenBackend
from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.utils.result_writer import ResultWriter


def main():
    buggy_code = """def add(a, b):
    return a - b
"""

    print("Loading Qwen backend...")
    backend = QwenBackend()

    print("Creating APR pipeline...")
    client = LLMClient(backend=backend)

    repair_engine = RepairEngine(client)
    explanation_engine = ExplanationEngine(client)
    result_writer = ResultWriter()

    runner = ExperimentRunner(
        repair_engine=repair_engine,
        explanation_engine=explanation_engine,
        result_writer=result_writer,
    )

    print("Running real Qwen APR experiment...")

    output_path = runner.run(
        bug_id="synthetic_add_qwen_001",
        buggy_code=buggy_code,
        metadata={
            "dataset": "synthetic",
            "language": "python",
            "experiment_type": "real_qwen_end_to_end",
        },
    )

    print()
    print("Experiment completed successfully.")
    print(f"Result saved to: {output_path}")


if __name__ == "__main__":
    main()