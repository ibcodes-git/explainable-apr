"""Run QuixBugs experiments across a list of bug IDs with Qwen."""

from pathlib import Path

from explainable_apr.datasets.dataset_loader import DatasetLoader
from explainable_apr.evaluation.faithfulness import FaithfulnessEvaluator
from explainable_apr.evaluation.repair_validator import RepairValidator
from explainable_apr.experiment_runner import ExperimentRunner
from explainable_apr.explanation.explanation_engine import ExplanationEngine
from explainable_apr.llm.client import LLMClient
from explainable_apr.llm.qwen_backend import QwenBackend
from explainable_apr.repair.repair_engine import RepairEngine
from explainable_apr.utils.result_writer import ResultWriter


# 40 QuixBugs Python bugs. 
BUG_IDS = [
    "bitcount",
    "breadth_first_search",
    "bucketsort",
    "depth_first_search",
    "detect_cycle",
    "find_first_in_sorted",
    "find_in_sorted",
    "flatten",
    "gcd",
    "get_factors",
    "hanoi",
    "is_valid_parenthesization",
    "kheapsort",
    "knapsack",
    "kth",
    "lcs_length",
    "levenshtein",
    "lis",
    "longest_common_subsequence",
    "max_sublist_sum",
    "mergesort",
    "minimum_spanning_tree",
    "next_palindrome",
    "next_permutation",
    "pascal",
    "possible_change",
    "powerset",
    "quicksort",
    "reverse_linked_list",
    "rpn_eval",
    "shortest_path_length",
    "shortest_path_lengths",
    "shortest_paths",
    "shunting_yard",
    "sieve",
    "sqrt",
    "subsequences",
    "to_base",
    "topological_ordering",
    "wrap",
]


def main() -> None:
    dataset_root = Path("data/raw/QuixBugs")

    loader = DatasetLoader(dataset_root)
    backend = QwenBackend()
    client = LLMClient(backend=backend)

    runner = ExperimentRunner(
        repair_engine=RepairEngine(client),
        explanation_engine=ExplanationEngine(client),
        result_writer=ResultWriter(),
        validator=RepairValidator(dataset_root),
        faithfulness_evaluator=FaithfulnessEvaluator(),
    )

    succeeded, failed = [], []

    for bug_id in BUG_IDS:
        try:
            example = loader.load_quixbugs(bug_id)

            output_path = runner.run(
                bug_id=f"quixbugs_{bug_id}_qwen_001",
                buggy_code=example["buggy_code"],
                benchmark_bug_id=example["bug_id"],
                metadata={
                    "dataset": example["dataset"],
                    "language": example["language"],
                    "benchmark_bug_id": example["bug_id"],
                    "experiment_type": "quixbugs_real_qwen",
                },
            )

            succeeded.append(bug_id)
            print(f"[OK]   {bug_id} -> {output_path}")

        except Exception as exc:
            failed.append((bug_id, repr(exc)))
            print(f"[FAIL] {bug_id}: {exc!r}")

    print()
    print("=" * 60)
    print(f"Completed: {len(succeeded)}/{len(BUG_IDS)}")
    if failed:
        print("Failures:")
        for bug_id, err in failed:
            print(f"  {bug_id}: {err}")


if __name__ == "__main__":
    main()