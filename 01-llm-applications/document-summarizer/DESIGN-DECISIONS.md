# Design Decisions — AI Meeting and Document Summarizer

## DD-001: MVP boundaries
- **Status:** Accepted (implemented)
- **Context:** Summarize long documents and meeting transcripts into structured summaries, decisions, risks, and action items with traceable source spans.
- **Decision:** One end-to-end workflow: deterministic core → FastAPI → JSON, plus a protocol-based optional model adapter.
- **Alternatives:** Broad provider support and advanced orchestration from day one.
- **Consequences:** Smaller initial scope; easier testing and clearer failure analysis. MVP shipped with 16 passing tests.

## DD-002: Model output is untrusted
- **Status:** Accepted
- **Context:** Model responses can be incomplete, incorrect, or adversarially influenced.
- **Decision:** Validate structured outputs and enforce permissions outside the model.
- **Consequences:** More deterministic application code and safer integrations. Current core requires no model at all.

## DD-003: Reproducibility
- **Status:** Accepted (implemented)
- **Context:** Model behavior changes across versions and configurations.
- **Decision:** Deterministic engine tags every result with `engine: deterministic-extractive-v1`; the evaluation suite pins a synthetic dataset with fixed ground truth and recall thresholds.
- **Consequences:** Same input always yields the same output; regressions are caught by `tests/test_evaluation.py`.

## DD-004: Deterministic-first, model-optional
- **Status:** Accepted
- **Context:** An LLM is not needed to produce a useful, traceable, testable summary; every added model dependency adds cost, latency, and non-determinism.
- **Decision:** The default path is a frequency-scored extractive summary plus rule-based extraction of decisions/action items/risks, each with source spans. Models enter only through `LLMProvider` (Null or Ollama) and only for future enhancement layers.
- **Alternatives:** LLM-generated abstractive summaries as the primary path.
- **Consequences:** Zero-cost local run, instant tests, perfect reproducibility. Trade-off: summaries are extractive, not paraphrased.

## DD-005: No authentication in the MVP
- **Status:** Accepted (temporary)
- **Context:** The service is a local-first developer tool.
- **Decision:** No auth; bind to 127.0.0.1. Any networked deployment must add an auth/gateway layer first.
- **Consequences:** Safe local use; documented limitation for deployment.

## DD-006: Recall thresholds as regression guards, not quality claims
- **Status:** Accepted
- **Context:** Rule-based extraction cannot be measured against subjective "good summary" judgments.
- **Decision:** The evaluation suite measures substring recall of labeled ground truth on 3 synthetic transcripts, with a modest 0.5 per-record threshold.
- **Consequences:** The suite catches extraction regressions cheaply; it does not certify summarization quality.
