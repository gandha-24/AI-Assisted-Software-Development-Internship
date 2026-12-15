"""Tests for Task 18 review comparison scoring."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from compare import build_comparison_table, score_findings


def test_empty_findings_marked_pending() -> None:
    stats = score_findings([])
    assert stats["status"] == "PENDING"
    assert stats["real_found"] == 0


def test_score_findings_computes_precision_and_recall() -> None:
    sample = [
        {"pr": "PR1", "ground_truth_id": "GT-01"},
        {"pr": "PR1", "ground_truth_id": "GT-02"},
        {"pr": "PR1", "ground_truth_id": "GT-01"},  # duplicate GT id counted once
        {"pr": "PR2", "ground_truth_id": "false_positive"},
        {"pr": "PR3", "ground_truth_id": "nit"},
    ]
    stats = score_findings(sample, total_gt=4)
    assert stats["status"] == "COMPLETE"
    assert stats["real_found"] == 2
    assert stats["real_missed"] == 2
    assert stats["false_positives"] == 1
    assert stats["nits"] == 1
    assert round(stats["precision"], 4) == round(2 / 3, 4)
    assert stats["recall"] == 0.5


def test_build_comparison_table_shows_pending_for_empty_human_files(tmp_path: Path) -> None:
    (tmp_path / "findings_ai.json").write_text(
        json.dumps([{"pr": "PR1", "ground_truth_id": "GT-01"}]),
        encoding="utf-8",
    )
    (tmp_path / "findings_me.json").write_text("[]", encoding="utf-8")
    (tmp_path / "findings_classmate.json").write_text("[]", encoding="utf-8")
    table = build_comparison_table(tmp_path)
    assert "| AI Reviewer | 1 | 11 | 0 | 0 | 100.0% | 8.3% |" in table
    assert "| My Review (Human) | PENDING |" in table
    assert "| Classmate Review | PENDING |" in table
