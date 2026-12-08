# Engineering Standards

## Architecture
- Document components, trust boundaries, data flows, and failure paths.
- Keep provider integrations behind adapters.
- Separate deterministic business logic from probabilistic model behavior.
- Make side effects explicit and idempotent where possible.

## Data and model behavior
- Record dataset provenance and licenses.
- Version prompts, models, embedding models, and evaluation datasets.
- Validate model outputs against schemas and business rules.
- Preserve evidence links for generated claims where applicable.
- Define abstention behavior when evidence or confidence is inadequate.

## Reliability
- Set timeouts, bounded retries, rate limits, and circuit breakers.
- Avoid retrying non-idempotent actions without an idempotency strategy.
- Provide graceful degradation and useful error messages.
- Test malformed inputs, empty results, provider outages, and partial failures.

## Security and privacy
- Apply authentication and authorization in application code.
- Minimize collection and retention of personal data.
- Redact secrets and sensitive content from logs.
- Treat documents, retrieved passages, and tool results as untrusted.
- Use human approval for high-impact actions.

## Evaluation
- Keep a versioned golden dataset.
- Report metrics with dataset size, model version, prompt version, and run date.
- Combine automated metrics with human review.
- Test regressions in CI on a small, deterministic evaluation subset.
