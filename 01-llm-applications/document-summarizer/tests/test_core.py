import pytest
from document_summarizer.core import EmptyInputError, summarize

TRANSCRIPT = """
Sprint planning for the payments migration.

Priya opened with the timeline: the migration must finish by March 15 or we lose the window.
The team decided to use the dual-write strategy for the cutover.
Marco raised a risk: the legacy schema lacks audit columns, which could block compliance sign-off.
Action item: Priya will draft the cutover runbook by Friday.
Marco will own the schema audit checklist.
We agreed to freeze feature work during the migration window.
A follow-up is needed with the security team about token rotation.
Overall the migration plan is solid but the compliance risk remains the main concern.
"""


def test_empty_input_raises():
    with pytest.raises(EmptyInputError):
        summarize("")
    with pytest.raises(EmptyInputError):
        summarize("   \n\t  ")


def test_summary_respects_max_sentences():
    result = summarize(TRANSCRIPT, max_sentences=2)
    assert 1 <= len(result.summary) <= 2


def test_decisions_detected():
    result = summarize(TRANSCRIPT)
    texts = [d.text for d in result.decisions]
    assert any("dual-write" in t for t in texts)
    assert any("freeze feature work" in t for t in texts)


def test_action_items_detected():
    result = summarize(TRANSCRIPT)
    texts = [a.text for a in result.action_items]
    assert any("runbook" in t for t in texts)
    assert any("schema audit checklist" in t for t in texts)


def test_risks_detected():
    result = summarize(TRANSCRIPT)
    assert any("audit columns" in r.text for r in result.risks)


def test_spans_are_traceable():
    result = summarize(TRANSCRIPT)
    for item in result.action_items + result.decisions + result.risks:
        assert 0 <= item.start < item.end <= result.input_chars
        assert TRANSCRIPT[item.start : item.end] == item.text


def test_summary_nonempty_and_deterministic():
    r1 = summarize(TRANSCRIPT)
    r2 = summarize(TRANSCRIPT)
    assert r1.summary
    assert r1.to_dict() == r2.to_dict()
