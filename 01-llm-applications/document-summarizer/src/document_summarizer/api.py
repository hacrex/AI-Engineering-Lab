"""HTTP API for the document summarizer.

Bound to localhost by default; no authentication in the MVP (see
DESIGN-DECISIONS.md DD-005). Input length is capped and validated.
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .adapters import get_provider
from .core import EmptyInputError, SummaryResult, summarize

MAX_TEXT_CHARS = 200_000

app = FastAPI(
    title="Document Summarizer",
    version="0.1.0",
    description="Deterministic-first meeting and document summarization.",
)


class SummarizeRequest(BaseModel):
    text: str = Field(
        ..., min_length=1, max_length=MAX_TEXT_CHARS, description="Raw document or transcript text"
    )
    max_sentences: int = Field(
        default=5, ge=1, le=20, description="Maximum extractive summary length"
    )


class ItemOut(BaseModel):
    text: str
    start: int
    end: int
    kind: str


class SummarizeResponse(BaseModel):
    summary: list[str]
    decisions: list[ItemOut]
    action_items: list[ItemOut]
    risks: list[ItemOut]
    input_chars: int
    engine: str


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok", "provider": get_provider().name}


@app.post("/v1/summarize", response_model=SummarizeResponse)
def summarize_endpoint(req: SummarizeRequest) -> SummaryResult:
    try:
        result: SummaryResult = summarize(req.text, max_sentences=req.max_sentences)
    except EmptyInputError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return result
