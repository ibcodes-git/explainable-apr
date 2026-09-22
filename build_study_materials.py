"""Generate bugs.md and showcase.md for the developer study from results JSONs."""

import json
from pathlib import Path

RESULTS_DIR = Path("results")
OUT_DIR = Path("docs/study")

# Six bugs, in the order they will appear in the survey.
BUG_ORDER = ["gcd", "flatten", "hanoi", "to_base", "knapsack", "shortest_paths"]

# Latin square: which strategy each group sees for each bug position.
# G1: S F C S F C
# G2: F C S F C S
# G3: C S F C S F
GROUPS = {
    "G1": ["structured", "freeform", "cot", "structured", "freeform", "cot"],
    "G2": ["freeform", "cot", "structured", "freeform", "cot", "structured"],
    "G3": ["cot", "structured", "freeform", "cot", "structured", "freeform"],
}

SHOWCASE_BUG = "knapsack"
SHOWCASE_ORDER = {"A": "structured", "B": "freeform", "C": "cot"}


def load_bug(bug_id):
    path = RESULTS_DIR / f"quixbugs_{bug_id}_qwen_001.json"
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def render_bug_block(index, bug_id, data, strategy):
    explanation = data["explanations"][strategy]
    lines = []
    lines.append(f"## Example {index} of 6")
    lines.append("")
    lines.append("**Buggy code:**")
    lines.append("")
    lines.append("```python")
    lines.append(data["buggy_code"].rstrip())
    lines.append("```")
    lines.append("")
    lines.append("**Repaired code:**")
    lines.append("")
    lines.append("```python")
    lines.append(data["repaired_code"].rstrip())
    lines.append("```")
    lines.append("")
    lines.append("**Explanation:**")
    lines.append("")
    lines.append(explanation.strip())
    lines.append("")
    return "\n".join(lines)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    bugs = {bug_id: load_bug(bug_id) for bug_id in BUG_ORDER}

    # bugs.md — one section per group with all six blocks
    for group, strategies in GROUPS.items():
        parts = [f"# Survey content — {group}", ""]
        for i, (bug_id, strategy) in enumerate(zip(BUG_ORDER, strategies), start=1):
            parts.append(render_bug_block(i, bug_id, bugs[bug_id], strategy))
            parts.append("---")
            parts.append("")
        out = OUT_DIR / f"bugs_{group}.md"
        out.write_text("\n".join(parts), encoding="utf-8")
        print(f"Wrote {out}")

    # showcase.md — one bug with all three strategies labelled A/B/C
    data = bugs[SHOWCASE_BUG]
    parts = [
        f"# Showcase bug: {SHOWCASE_BUG}",
        "",
        "**Buggy code:**",
        "",
        "```python",
        data["buggy_code"].rstrip(),
        "```",
        "",
        "**Repaired code:**",
        "",
        "```python",
        data["repaired_code"].rstrip(),
        "```",
        "",
    ]
    for label, strategy in SHOWCASE_ORDER.items():
        parts.append(f"**Explanation {label}:**")
        parts.append("")
        parts.append(data["explanations"][strategy].strip())
        parts.append("")

    out = OUT_DIR / "showcase.md"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()