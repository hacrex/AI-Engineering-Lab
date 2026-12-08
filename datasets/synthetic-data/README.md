# Synthetic Data

Placeholder for documented, reusable assets. Add implementation only when there is a concrete consumer and tested interface.

## Current assets

- [`meeting-transcripts.json`](meeting-transcripts.json) — 3 fully fictional meeting transcripts with ground-truth labels (decisions, action items, risks), consumed by the document-summarizer evaluation suite (`01-llm-applications/document-summarizer/tests/test_evaluation.py`). Metric: per-category substring recall, threshold 0.5 per record.
