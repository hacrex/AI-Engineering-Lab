# AI Document Intelligence

**Status:** Scaffold / not yet implemented

## Problem
Build a document-grounded assistant that ingests PDFs, DOCX and CSV files, retrieves relevant passages, answers questions with source citations, and abstains when evidence is insufficient.

## Learning objectives
RAG, parsing, chunking, embeddings, hybrid retrieval, reranking, citations, access control.

## Proposed stack
PyMuPDF or Docling, FastAPI, Sentence Transformers, Qdrant or pgvector, PostgreSQL.

Choose only the components required for the first working version. Keep external providers optional where feasible.

## MVP scope
1. Define a narrow, testable user workflow.
2. Implement the deterministic data and business-logic path.
3. Integrate one model/runtime behind a small adapter.
4. Validate all model-generated structured output.
5. Add error handling, timeouts, and useful telemetry.
6. Provide a local quickstart and synthetic sample data.
7. Add a small repeatable evaluation suite.

## Non-goals for the first release
- Supporting every model/provider.
- Multi-region or enterprise-scale deployment.
- Unbounded autonomous actions.
- Claims of production readiness without operational evidence.

## Acceptance criteria
- [ ] A new contributor can run the MVP locally using documented steps.
- [ ] `.env.example` contains placeholders only; no secrets are committed.
- [ ] Core behavior has unit tests.
- [ ] Critical integration paths have tests or documented manual checks.
- [ ] Invalid, empty, and adversarial inputs are handled safely.
- [ ] Evaluation dataset and metrics are documented.
- [ ] Logs and errors are useful without leaking sensitive content.
- [ ] Docker deployment instructions are tested.
- [ ] Architecture, limitations, and design decisions are documented.

## Suggested implementation sequence
- [ ] Requirements and threat model
- [ ] Architecture and API contract
- [ ] Data model and deterministic core
- [ ] Model/provider adapter
- [ ] Tests and evaluation
- [ ] Observability and failure handling
- [ ] Containerization and deployment guide
- [ ] Demo and benchmark report

## Documentation
- [ARCHITECTURE.md](ARCHITECTURE.md)
- [DESIGN-DECISIONS.md](DESIGN-DECISIONS.md)
- [API.md](API.md)

## Safety notes
Treat prompts, retrieved content, model responses, uploaded files, and tool outputs as untrusted. Enforce permissions in application code. Require explicit human approval before consequential external actions.
