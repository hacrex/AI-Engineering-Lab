# AI Engineering Lab

**From LLM fundamentals to production-grade AI systems.**

An open-source, hands-on collection of independently runnable projects covering the AI engineering lifecycle: data pipelines, RAG, multimodal applications, agents, model engineering, inference infrastructure, evaluation, security, and observability.

> The goal is not to collect chatbot demos. The goal is to demonstrate systems engineering: evidence, validation, failure handling, security, measurement, and reproducible deployment.

## Project domains

| Domain | Projects |
|---|---:|
| LLM applications and RAG | 4 |
| Multimodal AI | 3 |
| Agentic AI | 4 |
| Business AI | 3 |
| Model engineering | 3 |
| AI infrastructure | 4 |
| AI quality and security | 2 |
| AI memory | 1 |
| AI software engineering | 1 |
| AI data engineering | 1 |
| **Total** | **26** |

## Start here

1. Choose a project from the [project index](docs/PROJECT-INDEX.md).
2. Read its `README.md`, `ARCHITECTURE.md`, and `DESIGN-DECISIONS.md`.
3. Follow its local setup and run the tests.
4. Record evaluation results and known limitations.
5. Deploy using the provided container or infrastructure examples.

## Engineering principles

- Open-source and local-first where practical; cloud providers remain optional adapters.
- Keep projects independently runnable and deployable.
- Prefer explicit workflows and bounded tools over unconstrained autonomy.
- Treat model output as untrusted until validated.
- Include evaluation datasets and regression tests.
- Make latency, cost, resource use, and failure modes observable.
- Never commit secrets, private datasets, or sensitive traces.

## Repository structure

- `01-...` through `10-...`: independent project implementations.
- `shared/`: reusable libraries, added only when a real shared need emerges.
- `infrastructure/`: Docker, Kubernetes, Helm, and IaC examples.
- `datasets/`: synthetic and appropriately licensed sample data.
- `docs/`: architecture standards, roadmap, and project index.
- `benchmarks/`: reproducible benchmark definitions and result formats.

## Technology direction

Python-first; TypeScript for web interfaces and selected integrations. Typical options include FastAPI, PostgreSQL, Qdrant/pgvector, Redis, Hugging Face, Ollama, vLLM, LangGraph, OpenTelemetry, Prometheus, Grafana, Docker/Podman, Kubernetes, and OpenTofu.

These are options, not mandatory dependencies. Select the smallest stack that solves each project's requirements.

## Status

This repository begins as a scaffold. A project is not considered complete merely because its directory or documentation exists. Use the status and acceptance criteria in each project README.

See [ROADMAP.md](ROADMAP.md), [CONTRIBUTING.md](CONTRIBUTING.md), and [SECURITY.md](SECURITY.md).

### Implemented projects

- `01-llm-applications/document-summarizer` — MVP shipped: deterministic extractive core, FastAPI API (`POST /v1/summarize`), 16 passing tests including a synthetic-data evaluation suite, Dockerfile. See the [project README](01-llm-applications/document-summarizer/README.md).

### Tooling

- `make install / lint / test / run-project` (see `Makefile`; `PROJECT` variable selects the target).
- Ruff configured at the repo root (`pyproject.toml`).
- Pre-commit hooks (`.pre-commit-config.yaml`): whitespace, YAML/JSON validation, ruff lint + format.
- CI (`.github/workflows/ci.yml`): lint job plus a Python 3.11/3.12 test matrix running the document-summarizer unit, API, and evaluation tests.
