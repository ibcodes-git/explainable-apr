import ast
import difflib
import re
from typing import Any, Dict, List


class FaithfulnessEvaluator:
    """Evaluate explanation alignment with the observed functional repair."""

    def evaluate(
        self,
        buggy_code: str,
        repaired_code: str,
        explanation: str,
    ) -> Dict[str, Any]:
        """Evaluate whether an explanation references the functional patch.

        Returns two complementary grounding signals:

        - ``patch_reference_score``: fraction of changed lines whose full
          text or code fragment appears literally in the explanation.
        - ``code_token_overlap``: average fraction of code tokens from the
          changed lines that appear anywhere in the explanation,
          independent of order or surrounding prose.

        When there are no changed lines, both signals default to 1.0
        (an empty patch is vacuously grounded).
        """

        if not buggy_code or not buggy_code.strip():
            raise ValueError("buggy_code must not be empty")

        if not repaired_code or not repaired_code.strip():
            raise ValueError("repaired_code must not be empty")

        if not explanation or not explanation.strip():
            raise ValueError("explanation must not be empty")

        buggy_source = self._remove_documentation_strings(buggy_code)
        repaired_source = self._remove_documentation_strings(repaired_code)

        changed_lines = self._extract_changed_lines(
            buggy_source,
            repaired_source,
        )

        normalized_explanation = self._normalize_text(explanation)

        referenced_lines = []

        for line in changed_lines:
            normalized_line = self._normalize_text(line)

            if not normalized_line:
                continue

            if normalized_line in normalized_explanation:
                referenced_lines.append(line)
                continue

            code_fragment = self._extract_code_fragment(line)

            if code_fragment and code_fragment in normalized_explanation:
                referenced_lines.append(line)

        if changed_lines:
            patch_reference_score = (
                len(referenced_lines) / len(changed_lines)
            )
        else:
            patch_reference_score = 1.0

        code_token_overlap = self._code_token_overlap(
            changed_lines,
            explanation,
        )

        return {
            "changed_lines": changed_lines,
            "referenced_changed_lines": referenced_lines,
            "changed_line_count": len(changed_lines),
            "referenced_changed_line_count": len(referenced_lines),
            "patch_reference_score": round(patch_reference_score, 4),
            "code_token_overlap": code_token_overlap,
        }

    @staticmethod
    def _remove_documentation_strings(source_code: str) -> str:
        """Remove standalone string-expression documentation blocks."""

        try:
            tree = ast.parse(source_code)
        except SyntaxError:
            return source_code

        lines = source_code.splitlines()

        ranges_to_remove = []

        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Expr)
                and isinstance(node.value, ast.Constant)
                and isinstance(node.value.value, str)
            ):
                start = node.lineno - 1
                end = node.end_lineno
                ranges_to_remove.append((start, end))

        if not ranges_to_remove:
            return source_code

        lines_to_remove = set()

        for start, end in ranges_to_remove:
            lines_to_remove.update(range(start, end))

        remaining_lines = [
            line
            for index, line in enumerate(lines)
            if index not in lines_to_remove
        ]

        return "\n".join(remaining_lines)

    @staticmethod
    def _extract_code_fragment(line: str) -> str:
        """Extract the main code expression from a changed source line."""

        normalized_line = line.strip()

        prefixes = (
            "return ",
            "raise ",
            "yield ",
            "assert ",
        )

        for prefix in prefixes:
            if normalized_line.lower().startswith(prefix):
                return normalized_line[len(prefix):].strip().lower()

        return normalized_line.lower()

    @staticmethod
    def _extract_changed_lines(
        buggy_code: str,
        repaired_code: str,
    ) -> List[str]:
        """Extract non-empty lines that differ between two versions."""

        buggy_lines = buggy_code.splitlines()
        repaired_lines = repaired_code.splitlines()

        matcher = difflib.SequenceMatcher(
            None,
            buggy_lines,
            repaired_lines,
            autojunk=False,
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

    @staticmethod
    def _tokenize_code(text: str) -> set:
        """Extract code-relevant tokens: identifiers, numbers, operators."""

        return set(
            re.findall(
                r"[A-Za-z_][A-Za-z0-9_]*|[0-9]+|\S",
                text.lower(),
            )
        )

    def _code_token_overlap(
        self,
        changed_lines: List[str],
        explanation: str,
    ) -> float:
        """Average fraction of code tokens from changed lines that appear
        somewhere in the explanation, ignoring order and prose.

        Each changed line contributes one score; the result is their mean.
        Single-character punctuation tokens are discarded except for common
        arithmetic operators, which carry meaning in repair explanations.
        """

        if not changed_lines:
            return 1.0

        explanation_tokens = self._tokenize_code(explanation)

        per_line_scores = []

        for line in changed_lines:
            code_fragment = self._extract_code_fragment(line)
            code_tokens = self._tokenize_code(code_fragment)

            code_tokens = {
                token
                for token in code_tokens
                if len(token) > 1 or token in {"%", "+", "-", "*", "/"}
            }

            if not code_tokens:
                continue

            hits = sum(
                1 for token in code_tokens
                if token in explanation_tokens
            )

            per_line_scores.append(hits / len(code_tokens))

        if not per_line_scores:
            return 1.0

        return round(
            sum(per_line_scores) / len(per_line_scores),
            4,
        )