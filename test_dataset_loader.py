from pathlib import Path

from explainable_apr.datasets.dataset_loader import DatasetLoader


def main():
    dataset_root = Path("data/raw/QuixBugs")

    loader = DatasetLoader(dataset_root)

    example = loader.load_quixbugs("gcd")

    assert example["bug_id"] == "gcd"
    assert example["dataset"] == "QuixBugs"
    assert example["language"] == "python"

    assert "def gcd" in example["buggy_code"]
    assert "def gcd" in example["reference_code"]

    assert "gcd(a % b, b)" in example["buggy_code"]
    assert "gcd(b, a % b)" in example["reference_code"]

    print("DatasetLoader test passed.")
    print()
    print("Bug ID:", example["bug_id"])
    print()
    print("=== BUGGY CODE ===")
    print(example["buggy_code"])
    print()
    print("=== REFERENCE CODE ===")
    print(example["reference_code"])


if __name__ == "__main__":
    main()