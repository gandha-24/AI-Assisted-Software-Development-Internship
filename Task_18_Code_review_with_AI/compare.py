"""Compare AI and human PR review findings against seeded ground truth."""

import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
REVIEWS_DIR = BASE_DIR / "reviews"
TOTAL_GROUND_TRUTH = 12


def score_findings(findings: list[dict[str, Any]], total_gt: int = TOTAL_GROUND_TRUTH) -> dict[str, Any]:
    """Compute real found, missed, false positives, nits, precision, and recall."""
    if not findings:
        return {
            "status": "PENDING",
            "real_found": 0,
            "real_missed": total_gt,
            "false_positives": 0,
            "nits": 0,
            "precision": 0.0,
            "recall": 0.0,
        }

    found_ids: set[str] = set()
    false_positives = 0
    nits = 0

    for item in findings:
        gid = item.get("ground_truth_id", "")
        if gid == "false_positive":
            false_positives += 1
        elif gid == "nit":
            nits += 1
        elif isinstance(gid, str) and gid.startswith("GT-"):
            found_ids.add(gid)

    real_found = len(found_ids)
    real_missed = max(0, total_gt - real_found)
    denom_prec = real_found + false_positives
    precision = (real_found / denom_prec) if denom_prec > 0 else 0.0
    recall = (real_found / total_gt) if total_gt > 0 else 0.0

    return {
        "status": "COMPLETE",
        "real_found": real_found,
        "real_missed": real_missed,
        "false_positives": false_positives,
        "nits": nits,
        "precision": precision,
        "recall": recall,
    }


def build_comparison_table(reviews_dir: Path = REVIEWS_DIR) -> str:
    """Load reviewer JSON files and format a Markdown comparison table."""
    reviewers = [
        ("AI Reviewer", reviews_dir / "findings_ai.json"),
        ("My Review (Human)", reviews_dir / "findings_me.json"),
        ("Classmate Review", reviews_dir / "findings_classmate.json"),
    ]
    lines = [
        "| Reviewer | Real Found | Real Missed | False Positives | Nits | Precision | Recall |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for label, path in reviewers:
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
        stats = score_findings(data)
        if stats["status"] == "PENDING":
            lines.append(f"| {label} | PENDING | PENDING | PENDING | PENDING | PENDING | PENDING |")
        else:
            lines.append(
                f"| {label} | {stats['real_found']} | {stats['real_missed']} | "
                f"{stats['false_positives']} | {stats['nits']} | "
                f"{stats['precision']:.1%} | {stats['recall']:.1%} |"
            )
    return "\n".join(lines)


if __name__ == "__main__":
    print(build_comparison_table())
