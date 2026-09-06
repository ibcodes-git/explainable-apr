import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Dict


class RepairValidator:
    """Validate generated repairs against benchmark test suites."""

    def __init__(self, dataset_root: Path) -> None:
        self.dataset_root = Path(dataset_root)

        if not self.dataset_root.exists():
            raise FileNotFoundError(
                f"Dataset directory does not exist: {self.dataset_root}"
            )

    def validate_quixbugs(
        self,
        bug_id: str,
        repaired_code: str,
    ) -> Dict[str, Any]:
        """Run QuixBugs pytest cases against a generated Python repair."""

        if not bug_id or not bug_id.strip():
            raise ValueError("bug_id must not be empty")

        if not repaired_code or not repaired_code.strip():
            raise ValueError("repaired_code must not be empty")

        bug_id = bug_id.strip()

        test_file = (
            self.dataset_root
            / "python_testcases"
            / f"test_{bug_id}.py"
        )

        if not test_file.exists():
            raise FileNotFoundError(
                f"QuixBugs test file not found: {test_file}"
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            temp_root = Path(temp_dir) / "QuixBugs"

            shutil.copytree(
                self.dataset_root,
                temp_root,
            )

            repaired_program = (
                temp_root
                / "python_programs"
                / f"{bug_id}.py"
            )

            repaired_program.write_text(
                repaired_code.strip() + "\n",
                encoding="utf-8",
            )

            command = [
                "python3",
                "-m",
                "pytest",
                f"python_testcases/test_{bug_id}.py",
                "-q",
            ]

            completed = subprocess.run(
                command,
                cwd=temp_root,
                capture_output=True,
                text=True,
                timeout=60,
            )

            stdout = completed.stdout
            stderr = completed.stderr

            passed = self._extract_count(stdout, "passed")
            failed = self._extract_count(stdout, "failed")
            errors = self._extract_count(stdout, "error")
            skipped = self._extract_count(stdout, "skipped")

            total = passed + failed + errors

            return {
                "bug_id": bug_id,
                "test_success": completed.returncode == 0,
                "tests_passed": passed,
                "tests_failed": failed,
                "tests_errors": errors,
                "tests_skipped": skipped,
                "total_tests": total,
                "return_code": completed.returncode,
                "stdout": stdout,
                "stderr": stderr,
            }

    @staticmethod
    def _extract_count(output: str, label: str) -> int:
        """Extract pytest result counts such as '6 passed'."""

        pattern = rf"(\d+)\s+{re.escape(label)}"

        match = re.search(
            pattern,
            output,
            flags=re.IGNORECASE,
        )

        if match:
            return int(match.group(1))

        return 0