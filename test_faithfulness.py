from explainable_apr.evaluation.faithfulness import FaithfulnessEvaluator


def main():
    buggy_code = """def add(a, b):
    return a - b
"""

    repaired_code = """def add(a, b):
    return a + b
"""

    faithful_explanation = (
        "The repair changes the line "
        "`return a - b` to `return a + b`."
    )

    evaluator = FaithfulnessEvaluator()

    result = evaluator.evaluate(
        buggy_code=buggy_code,
        repaired_code=repaired_code,
        explanation=faithful_explanation,
    )

    assert result["changed_line_count"] == 2
    assert result["referenced_changed_line_count"] == 2
    assert result["patch_reference_score"] == 1.0

    print("Faithfulness evaluator test passed.")
    print(result)


if __name__ == "__main__":
    main()
