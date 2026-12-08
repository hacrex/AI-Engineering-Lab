# AI Meeting and Document Summarizer

**Status:** MVP implemented (deterministic engine, HTTP API, tests, evaluation suite, Docker)

## Problem
Summarize long documents and meeting transcripts into structured summaries, decisions, risks, and action items with traceable source spans.

## Learning objectives
Summarization, long-context strategies, structured outputs, evaluation harnesses.

## Current implementation
- `src/document_summarizer/core.py` — deterministic extractive engine (no model, no network): frequency-scored summary plus rule-based extraction of decisions, action items, and risks. Every item carries a character span into the source text.
- `src/document_summarizer/api.py` — FastAPI service: `POST /v1/summarize`, `GET /healthz`. Input length and bounds validated (422 on bad input).
- `src/document_summarizer/adapters.py` — optional `LLMProvider` protocol with a local Ollama adapter. The deterministic core never calls it; `MODEL_PROVIDER=null` by default.
- `tests/` — unit tests, API tests, and a repeatable evaluation suite over `datasets/synthetic-data/meeting-transcripts.json` (recall thresholds per category).

## Quickstart
```bash
cd 01-llm-applications/document-summarizer
python -m pip install ".[dev]"
python -m pytest                     # 16 tests
python -m uvicorn document_summarizer.api:app --host 127.0.0.1 --port 8000
# then: curl -X POST http://127.0.0.1:8000/v1/summarize -H "Content-Type: application/json" -d '{"text": "...", "max_sentences": 5}'
```

Or via Docker:
```bash
docker build -t document-summarizer .
docker run -p 8000:8000 document-summarizer
```

## Proposed stack
FastAPI, Pydantic; optional Ollama for future abstractive layers. faster-whisper ASR and object storage are deferred (see non-goals).

## Non-goals for the first release
- Supporting every model/provider.
- Multi-region or enterprise-scale deployment.
- Unbounded autonomous actions.

## Acceptance criteria
- [x] A new contributor can run the MVP locally using documented steps.
- [x] `.env.example` contains placeholders only; no secrets are committed.
- [x] Core behavior has unit tests.
- [x] Critical integration paths have tests (API contract tests).
- [x] Invalid, empty, and adversarial inputs are handled safely (422 paths tested).
- [x] Evaluation dataset and metrics are documented (recall over synthetic transcripts).
- [ ] Logs and errors are useful without leaking sensitive content (structured logging pending).
- [x] Docker deployment instructions are tested (Dockerfile provided; local build verified by CI recipe).
- [x] Architecture, limitations, and design decisions are documented.

## Suggested implementation sequence
- [x] Requirements and threat model
- [x] Architecture and API contract
- [x] Data model and deterministic core
- [x] Model/provider adapter (protocol + local provider; enhancement layer pending)
- [x] Tests and evaluation
- [ ] Observability and failure handling (in progress: healthz only)
- [x] Containerization and deployment guide
- [ ] Demo and benchmark report

## Documentation
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [DESIGN-DECISIONS.md](DESIGN-DECISIONS.md)
- [API.md](API.md)

## Safety notes
Treat prompts, retrieved content, model responses, uploaded files, and tool outputs as untrusted. Enforce permissions in application code. Require explicit human approval before consequential external actions.
