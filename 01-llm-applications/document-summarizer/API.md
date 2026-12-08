# API Contract — AI Meeting and Document Summarizer

Implemented by `src/document_summarizer/api.py`. Interactive OpenAPI docs are served at `/docs` when the app runs.

## `GET /healthz`

Returns liveness and the active provider name.

```json
{ "status": "ok", "provider": "null" }
```

No authentication (local-only MVP; see DD-005).

## `POST /v1/summarize`

Summarizes raw text deterministically.

**Request** (`application/json`):

| Field | Type | Constraints | Default | Description |
|---|---|---|---|---|
| `text` | string | 1..200000 chars | required | Document or transcript text |
| `max_sentences` | integer | 1..20 | 5 | Maximum extractive summary length |

**Response `200`**:

```json
{
  "summary": ["The team decided to use the dual-write strategy for the cutover."],
  "decisions":  [{"text": "...", "start": 142, "end": 197, "kind": "decision"}],
  "action_items":[{"text": "...", "start": 320, "end": 381, "kind": "action_item"}],
  "risks":       [{"text": "...", "start": 480, "end": 560, "kind": "risk"}],
  "input_chars": 1104,
  "engine": "deterministic-extractive-v1"
}
```

`start`/`end` are character offsets into the submitted text, so every extracted item is traceable to its source span.

**Errors**:

| Status | Cause |
|---|---|
| `422` | Empty text, whitespace-only text, text over 200,000 chars, or `max_sentences` outside 1..20 |

**Idempotency**: pure function of the request; no side effects, no storage, safe to retry.

**Rate limits / pagination / streaming**: not applicable in the MVP (single-shot request/response).

## Security posture
- No auth: bind to loopback only. Any networked deployment must add an auth layer in front (documented limitation).
- Input size capped at 200,000 characters.
- Response contains only derived text from the request; no secrets, no logging of content at this layer.
