import difflib
import re
from typing import Any, Dict, List


class FaithfulnessEvaluator:
    """Evaluate explanation alignment with the observed code repair."""

    def evaluate(
        self,
        buggy_code: str,
        repaired_code: str,
        explanation: str,
    ) -> Dict[str, Any]:
        """Evaluate whether an explanation references the actual patch."""

        if not buggy_code or not buggy_code.strip():
            raise ValueError("buggy_code must not be empty")

        if not repaired_code or not repaired_code.strip():
            raise ValueError("repaired_code must not be empty")

        if not explanation or not explanation.strip():
            raise ValueError("explanation must not be empty")

        changed_lines = self._extract_changed_lines(
            buggy_code,
            repaired_code,
        )

        referenced_lines = []

        for changed_line in changed_lines:
            normalized_line = self._normalize_text(changed_line)

            if normalized_line and normalized_line in self._normalize_text(
                explanation
            ):
                referenced_lines.append(changed_line)

        if changed_lines:
            patch_reference_score = (
                len(referenced_lines) / len(changed_lines)
            )
        else:
            patch_reference_score = 1.0

        return {
            "changed_lines": changed_lines,
            "referenced_changed_lines": referenced_lines,
            "changed_line_count": len(changed_lines),
            "referenced_changed_line_count": len(referenced_lines),
            "patch_reference_score": round(patch_reference_score, 4),
        }

    @staticmethod
    def _extract_changed_lines(
        buggy_code: str,
        repaired_code: str,
    ) -> List[str]:
        """Extract non-empty lines that differ between the two versions."""

        buggy_lines = buggy_code.splitlines()
        repaired_lines = repaired_code.splitlines()

        matcher = difflib.SequenceMatcher(
            None,
            buggy_lines,
            repaired_lines,
        )

        changed_lines: List[str] = []

        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                continue

            changed_lines.extend(
                line.strip()
                for line in buggy_lines[i1:i2]
                if line.strip()
            )

            changed_lines.extend(
                line.strip()
                for line in repaired_lines[j1:j2]
                if line.strip()
            )

        return changed_lines

    @staticmethod
    def _normalize_text(text: str) -> str:
        """Normalize whitespace for robust text matching."""

        return re.sub(r"\s+", " ", text).strip().lower()