# Shared components

Add a shared library only after at least two projects demonstrate the same stable need.

Potential future modules:
- `llm-client/`: provider-neutral model interface, timeouts, retries, streaming.
- `model-adapters/`: local and hosted provider adapters.
- `embedding-engine/`: embedding interfaces and version metadata.
- `vector-store/`: retrieval interfaces and backend adapters.
- `agent-runtime/`: shared workflow primitives, not a universal autonomous agent.
- `evaluation-sdk/`: dataset, evaluator, and result schemas.
- `observability-sdk/`: trace and metric conventions.
- `security/`: policy helpers, redaction, and authorization utilities.
- `common/`: genuinely cross-project utilities only.

Avoid premature abstractions and circular dependencies.
