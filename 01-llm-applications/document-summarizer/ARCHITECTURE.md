# AI Meeting and Document Summarizer — Architecture

## Context
Summarize long documents and meeting transcripts into structured summaries, decisions, risks, and action items with traceable source spans.

## Implemented logical flow
```mermaid
flowchart LR
    USER[Client] --> API[FastAPI /v1/summarize]
    API --> VALIDATE[Pydantic request validation<br/>size and bounds capped]
    VALIDATE --> CORE[Deterministic core<br/>sentence scoring + rule extraction]
    CORE --> SPANS[Span-annotated result]
    SPANS --> RESPONSE[JSON response]
    API -.optional.-> ADAPTER[LLMProvider adapter<br/>Null or Ollama]
    API --> HEALTH[GET /healthz]
```

Key point: the request path is fully deterministic. The model adapter is not on the critical path; it exists for future enhancement layers and defaults to `NullProvider`.

## Components

| Component | File | Responsibility |
|---|---|---|
| HTTP layer | `src/document_summarizer/api.py` | Request/response schemas, validation, error mapping (422) |
| Core engine | `src/document_summarizer/core.py` | Sentence segmentation, frequency scoring, rule-based extraction, span tracking |
| Adapter | `src/document_summarizer/adapters.py` | `LLMProvider` protocol, `NullProvider`, `OllamaProvider`, env-driven factory |
| Tests | `tests/` | Unit, API-contract, and evaluation tests over the synthetic dataset |
| Data | `datasets/synthetic-data/meeting-transcripts.json` | Ground-truth labeled transcripts for the recall evaluation |

## Trust boundaries
- **Client → API**: untrusted. Input size capped (200k chars); all fields validated by Pydantic before the core runs.
- **API → Core**: trusted in-process call.
- **Core → Model**: none by default. If `MODEL_PROVIDER=ollama`, calls go only to the configured local URL with a 30s timeout; model output would still be treated as untrusted and validated.
- No persistence in the MVP: no database, no storage of request content.

## Failure paths
- Empty/oversized/malformed input → 422, no partial processing.
- Unconfigured model provider → `NullProvider` raises immediately; nothing hangs.
- Ollama unavailable (future layers) → timeout surfaces to the caller; deterministic path unaffected.

## Observability (current: minimal)
- `/healthz` for liveness plus provider name.
- Structured logging, metrics, and traces are pending (tracked in README acceptance criteria).

## Open design questions
- Streaming for very large documents (chunked ingestion) — not needed at current input cap.
- Persistence for batch/async processing — deferred until a real workload demands it.
