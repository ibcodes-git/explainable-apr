import json
import tempfile
from pathlib import Path

from explainable_apr.utils.result_writer import ResultWriter


def main():
    buggy_code = """def add(a, b):
    return a - b
"""

    repaired_code = """def add(a, b):
    return a + b
"""

    explanations = {
        "structured": "The function used subtraction instead of addition.",
        "freeform": "The repair changes the subtraction operator to addition.",
        "cot": "First, inspect the return expression. The wrong operator is used.",
    }

    with tempfile.TemporaryDirectory() as temp_dir:
        writer = ResultWriter(output_dir=Path(temp_dir))

        output_path = writer.save_experiment(
            bug_id="example_001",
            buggy_code=buggy_code,
            repaired_code=repaired_code,
            explanations=explanations,
            metadata={
                "dataset": "synthetic",
                "language": "python",
            },
        )

        assert output_path.exists()

        with output_path.open("r", encoding="utf-8") as file:
            result = json.load(file)

        assert result["bug_id"] == "example_001"
        assert result["buggy_code"] == buggy_code
        assert result["repaired_code"] == repaired_code

        assert "structured" in result["explanations"]
        assert "freeform" in result["explanations"]
        assert "cot" in result["explanations"]

        assert "model" in result
        assert "model_id" in result["model"]

        assert result["metadata"]["dataset"] == "synthetic"

        print("ResultWriter test passed.")
        print()
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()