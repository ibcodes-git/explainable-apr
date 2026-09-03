from pathlib import Path
from typing import Dict


class DatasetLoader:
    """Load buggy and reference programs from benchmark datasets."""

    def __init__(self, dataset_root: Path) -> None:
        self.dataset_root = Path(dataset_root)

        if not self.dataset_root.exists():
            raise FileNotFoundError(
                f"Dataset directory does not exist: {self.dataset_root}"
            )

    def load_quixbugs(self, bug_id: str) -> Dict[str, str]:
        """Load one Python QuixBugs program and its reference repair."""

        if not bug_id or not bug_id.strip():
            raise ValueError("bug_id must not be empty")

        bug_id = bug_id.strip()

        buggy_path = (
            self.dataset_root
            / "python_programs"
            / f"{bug_id}.py"
        )

        reference_path = (
            self.dataset_root
            / "correct_python_programs"
            / f"{bug_id}.py"
        )

        if not buggy_path.exists():
            raise FileNotFoundError(
                f"Buggy QuixBugs program not found: {buggy_path}"
            )

        if not reference_path.exists():
            raise FileNotFoundError(
                f"Reference QuixBugs program not found: {reference_path}"
            )

        buggy_code = buggy_path.read_text(encoding="utf-8").strip()
        reference_code = reference_path.read_text(
            encoding="utf-8"
        ).strip()

        return {
            "bug_id": bug_id,
            "buggy_code": buggy_code,
            "reference_code": reference_code,
            "language": "python",
            "dataset": "QuixBugs",
        }