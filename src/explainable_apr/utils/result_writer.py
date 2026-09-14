import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from explainable_apr.config.settings import (
    RESULTS_DIR,
    MODEL_ID,
    MODEL_BACKEND,
    TEMPERATURE,
    MAX_NEW_TOKENS,
    TOP_P,
    RANDOM_SEED,
)


class ResultWriter:
    """Persist APR experiment results as structured JSON files."""

    def __init__(self, output_dir: Path | None = None):
        self.output_dir = Path(output_dir or RESULTS_DIR)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build_result(
        self,
        bug_id: str,
        buggy_code: str,
        repaired_code: str,
        explanations: Dict[str, str],
        validation: Dict[str, Any] | None = None,
        metadata: Dict[str, Any] | None = None,
        faithfulness: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        """Build a structured APR experiment result."""

        if not bug_id or not bug_id.strip():
            raise ValueError("bug_id must not be empty")

        if not buggy_code or not buggy_code.strip():
            raise ValueError("buggy_code must not be empty")

        if not repaired_code or not repaired_code.strip():
            raise ValueError("repaired_code must not be empty")

        result = {
            "bug_id": bug_id,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "buggy_code": buggy_code,
            "repaired_code": repaired_code,
            "explanations": {
                "structured": explanations.get("structured", ""),
                "freeform": explanations.get("freeform", ""),
                "cot": explanations.get("cot", ""),
            },
            "model": {
                "model_id": MODEL_ID,
                "backend": MODEL_BACKEND,
                "temperature": TEMPERATURE,
                "max_new_tokens": MAX_NEW_TOKENS,
                "top_p": TOP_P,
                "random_seed": RANDOM_SEED,
            },
        }

        if validation is not None:
            result["validation"] = validation

        if metadata:
            result["metadata"] = metadata

        if faithfulness is not None:
            result["faithfulness"] = faithfulness

        return result

    def save_result(
        self,
        result: Dict[str, Any],
        filename: str | None = None,
    ) -> Path:
        """Save a result dictionary as a JSON file."""

        bug_id = result.get("bug_id")

        if not bug_id:
            raise ValueError("Result must contain a bug_id")

        safe_bug_id = str(bug_id).replace("/", "_").replace("\\", "_")

        if filename is None:
            filename = f"{safe_bug_id}.json"

        output_path = self.output_dir / filename

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(
                result,
                file,
                indent=2,
                ensure_ascii=False,
            )

        return output_path

    def save_experiment(
        self,
        bug_id: str,
        buggy_code: str,
        repaired_code: str,
        explanations: Dict[str, str],
        validation: Dict[str, Any] | None = None,
        metadata: Dict[str, Any] | None = None,
        faithfulness: Dict[str, Any] | None = None,
    ) -> Path:
        """Build and persist an APR experiment result."""

        result = self.build_result(
            bug_id=bug_id,
            buggy_code=buggy_code,
            repaired_code=repaired_code,
            explanations=explanations,
            validation=validation,
            metadata=metadata,
            faithfulness=faithfulness,
        )

        return self.save_result(result)