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

    buggy_gcd = '''def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(a % b, b)


"""
Input:
    a: A nonnegative int
    b: A nonnegative int

Greatest Common Divisor
"""
'''

    repaired_gcd = """def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
"""

    gcd_explanation = (
        "The repair changes the recursive call from "
        "`gcd(a % b, b)` to `gcd(b, a % b)`."
    )

    gcd_result = evaluator.evaluate(
        buggy_code=buggy_gcd,
        repaired_code=repaired_gcd,
        explanation=gcd_explanation,
    )

    assert gcd_result["changed_line_count"] == 2
    assert gcd_result["referenced_changed_line_count"] == 2
    assert gcd_result["patch_reference_score"] == 1.0

    print("Faithfulness evaluator test passed.")
    print(result)


if __name__ == "__main__":
    main()
