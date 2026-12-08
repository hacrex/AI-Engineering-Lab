"""Repeatable evaluation over the synthetic dataset.

Metric: per-category recall of ground-truth phrases in extracted items
(substring match, case-insensitive). Thresholds are intentionally modest;
they guard against extraction regressions, not quality claims.
"""

import json
from pathlib import Path

import pytest
from document_summarizer.core import summarize

DATA = (
    Path(__file__).resolve().parents[3] / "datasets" / "synthetic-data" / "meeting-transcripts.json"
)

pytestmark = pytest.mark.skipif(not DATA.exists(), reason="synthetic dataset not found")


def _records():
    return json.loads(DATA.read_text(encoding="utf-8"))["records"]


def _recall(extracted_texts: list[str], expected: list[str]) -> float:
    if not expected:
        return 1.0
    hits = sum(1 for e in expected if any(e.lower() in t.lower() for t in extracted_texts))
    return hits / len(expected)


@pytest.mark.parametrize("record", _records())
def test_record_extraction_recall(record):
    result = summarize(record["text"])
    by_kind = {
        "decision": [x.text for x in result.decisions],
        "action_item": [x.text for x in result.action_items],
        "risk": [x.text for x in result.risks],
    }
    checks = [
        (by_kind["decision"], record["expected_decisions"]),
        (by_kind["action_item"], record["expected_action_items"]),
        (by_kind["risk"], record["expected_risks"]),
    ]
    for extracted, expected in checks:
        assert _recall(extracted, expected) >= 0.5, (
            f"recall too low for {record['id']}: expected {expected}, got {extracted}"
        )


def test_dataset_summary_quality():
    for record in _records():
        result = summarize(record["text"])
        assert result.summary, f"empty summary for {record['id']}"
        for s in result.summary:
            assert s in record["text"], "summary sentence must be traceable to source"
