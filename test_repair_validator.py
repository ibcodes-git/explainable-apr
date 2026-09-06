from pathlib import Path

from explainable_apr.evaluation.repair_validator import RepairValidator


def main():
    dataset_root = Path("data/raw/QuixBugs")

    repaired_code = """def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
"""

    validator = RepairValidator(dataset_root)

    result = validator.validate_quixbugs(
        bug_id="gcd",
        repaired_code=repaired_code,
    )

    assert result["test_success"] is True
    assert result["return_code"] == 0
    assert result["tests_failed"] == 0
    assert result["tests_errors"] == 0

    print("RepairValidator test passed.")
    print()
    print("Passed:", result["tests_passed"])
    print("Failed:", result["tests_failed"])
    print("Errors:", result["tests_errors"])
    print("Total:", result["total_tests"])
    print()
    print(result["stdout"])


if __name__ == "__main__":
    main()