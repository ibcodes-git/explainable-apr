"""Aggregate patch-grounding metrics across experiment results."""

import csv
import json
import statistics
from pathlib import Path
from typing import Any, Dict, List

STRATEGIES = ("structured", "freeform", "cot")


def _load_results(results_dir: Path) -> List[Dict[str, Any]]:
    """Load all result JSON files that contain a faithfulness block."""

    loaded: List[Dict[str, Any]] = []

    for path in sorted(results_dir.glob("*.json")):
        try:
            with path.open("r", encoding="utf-8") as file:
                result = json.load(file)
        except (json.JSONDecodeError, OSError):
            continue

        if not result.get("faithfulness"):
            continue

        result["_source_file"] = path.name
        loaded.append(result)

    return loaded


def _aggregate(
    results: List[Dict[str, Any]],
) -> Dict[str, Dict[str, float]]:
    """Compute mean and stdev of each metric per strategy."""

    summary: Dict[str, Dict[str, float]] = {}

    for strategy in STRATEGIES:
        literal_scores: List[float] = []
        overlap_scores: List[float] = []

        for result in results:
            entry = result["faithfulness"].get(strategy)
            if not entry:
                continue

            if "patch_reference_score" not in entry:
                continue
            literal_scores.append(entry["patch_reference_score"])

            # Old result files may predate the code_token_overlap field.
            if "code_token_overlap" in entry:
                overlap_scores.append(entry["code_token_overlap"])

        def _stat(values: List[float]) -> tuple:
            if not values:
                return 0.0, 0.0
            if len(values) == 1:
                return values[0], 0.0
            return statistics.mean(values), statistics.stdev(values)

        lit_mean, lit_std = _stat(literal_scores)
        ovl_mean, ovl_std = _stat(overlap_scores)

        summary[strategy] = {
            "n": len(literal_scores),
            "patch_reference_mean": round(lit_mean, 4),
            "patch_reference_std": round(lit_std, 4),
            "code_token_overlap_mean": round(ovl_mean, 4),
            "code_token_overlap_std": round(ovl_std, 4),
        }

    return summary

def _print_per_bug(results: List[Dict[str, Any]]) -> None:
    print("Per-bug patch grounding")
    print("=" * 78)
    header = f"{'bug_id':38s}" + "".join(
        f"{s:>13s}" for s in STRATEGIES
    )
    print(header)
    print("-" * 78)

    for result in results:
        row = f"{result.get('bug_id', result['_source_file']):38s}"
        for strategy in STRATEGIES:
            entry = result["faithfulness"].get(strategy, {})
            lit = entry.get("patch_reference_score", float("nan"))
            ovl = entry.get("code_token_overlap", float("nan"))
            row += f"  {lit:.2f}/{ovl:.2f}".rjust(13)
        print(row)

    print()


def _print_summary(summary: Dict[str, Dict[str, float]]) -> None:
    print("Per-strategy aggregate (literal / token_overlap)")
    print("=" * 78)
    header = (
        f"{'strategy':12s}{'n':>5s}"
        f"{'literal_mean':>16s}{'literal_std':>13s}"
        f"{'overlap_mean':>16s}{'overlap_std':>13s}"
    )
    print(header)
    print("-" * 78)

    for strategy in STRATEGIES:
        s = summary[strategy]
        print(
            f"{strategy:12s}"
            f"{s['n']:>5d}"
            f"{s['patch_reference_mean']:>16.4f}"
            f"{s['patch_reference_std']:>13.4f}"
            f"{s['code_token_overlap_mean']:>16.4f}"
            f"{s['code_token_overlap_std']:>13.4f}"
        )

    print()


def _write_csv(
    summary: Dict[str, Dict[str, float]],
    out_path: Path,
) -> None:
    with out_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "strategy",
            "n",
            "patch_reference_mean",
            "patch_reference_std",
            "code_token_overlap_mean",
            "code_token_overlap_std",
        ])
        for strategy in STRATEGIES:
            s = summary[strategy]
            writer.writerow([
                strategy,
                s["n"],
                s["patch_reference_mean"],
                s["patch_reference_std"],
                s["code_token_overlap_mean"],
                s["code_token_overlap_std"],
            ])


def main() -> None:
    results_dir = Path("results")
    if not results_dir.is_dir():
        raise SystemExit(f"results directory not found: {results_dir}")

    results = _load_results(results_dir)

    if not results:
        raise SystemExit(
            "No result files with a faithfulness block were found in "
            f"{results_dir}. Run a real experiment first."
        )

    print(f"Loaded {len(results)} result file(s) from {results_dir}")
    print()

    _print_per_bug(results)

    summary = _aggregate(results)
    _print_summary(summary)

    csv_path = results_dir / "metrics_summary.csv"
    _write_csv(summary, csv_path)
    print(f"Summary written to: {csv_path}")


if __name__ == "__main__":
    main()