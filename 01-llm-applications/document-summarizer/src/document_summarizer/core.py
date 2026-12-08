"""Deterministic extractive summarization core.

No model calls, no network, fully reproducible. Every extracted item
carries a character span into the source text so results are traceable.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field

_WORD_RE = re.compile(r"[a-zA-Z][a-zA-Z'-]+")
_SENTENCE_RE = re.compile(r"[^.!?\n]+[.!?]*")

_STOPWORDS = frozenset(
    """a an the and or but if then else when while of to in on at for with by from as
    is are was were be been being do does did have has had will would can could should
    shall may might must this that these those it its we you they he she i our your
    their his her them us so not no yes ok okay um uh just really very more most some
    any all what which who whom how why where when about into over under again then
    than there here now also only own same too s t don now""".split()
)

DECISION_PAT = re.compile(
    r"\b(decided|agreement|agreed|approved|sign(ed)? off|go(ing)? with|"
    r"conclusion (is|was)|resolved)\b",
    re.IGNORECASE,
)
ACTION_PAT = re.compile(
    r"\b(action items?|to-?dos?|follow[ -]?up|will \w+|needs to|todo)\b",
    re.IGNORECASE,
)
RISK_PAT = re.compile(
    r"\b(risks?|blockers?|concerns?|delays?|issues?|problems?|worried|"
    r"might (fail|slip|break)|dependent on)\b",
    re.IGNORECASE,
)


class EmptyInputError(ValueError):
    """Raised when the input text contains no usable content."""


@dataclass(frozen=True)
class Span:
    start: int
    end: int


@dataclass(frozen=True)
class ExtractedItem:
    text: str
    start: int
    end: int
    kind: str


@dataclass
class SummaryResult:
    summary: list[str] = field(default_factory=list)
    decisions: list[ExtractedItem] = field(default_factory=list)
    action_items: list[ExtractedItem] = field(default_factory=list)
    risks: list[ExtractedItem] = field(default_factory=list)
    input_chars: int = 0
    engine: str = "deterministic-extractive-v1"

    def to_dict(self) -> dict:
        def items(xs: list[ExtractedItem]) -> list[dict]:
            return [{"text": x.text, "start": x.start, "end": x.end, "kind": x.kind} for x in xs]

        return {
            "summary": self.summary,
            "decisions": items(self.decisions),
            "action_items": items(self.action_items),
            "risks": items(self.risks),
            "input_chars": self.input_chars,
            "engine": self.engine,
        }


def _sentences_with_spans(text: str) -> list[tuple[str, int, int]]:
    """Split text into sentence units, keeping (start, end) character spans.

    Lines without terminal punctuation (transcript fragments, bullets)
    become their own units.
    """
    out: list[tuple[str, int, int]] = []
    for m in _SENTENCE_RE.finditer(text):
        s = m.group().strip()
        if not s:
            continue
        start = text.find(s, m.start(), m.end() + 1)
        if start == -1:
            continue
        out.append((s, start, start + len(s)))
    return out


def _tokenize(sentence: str) -> list[str]:
    return [w.lower() for w in _WORD_RE.findall(sentence)]


def _frequency_table(sentences: list[str]) -> dict[str, float]:
    freq: dict[str, int] = {}
    for s in sentences:
        for tok in _tokenize(s):
            if tok in _STOPWORDS or len(tok) < 3:
                continue
            freq[tok] = freq.get(tok, 0) + 1
    if not freq:
        return {}
    # Sublinear scaling reduces dominance of repeated boilerplate.
    return {k: 1.0 + math.log(v) for k, v in freq.items()}


def _score(sentence: str, freq: dict[str, float]) -> float:
    toks = [t for t in _tokenize(sentence) if t in freq]
    if not toks:
        return 0.0
    return sum(freq[t] for t in toks) / math.sqrt(len(toks) + 1)


def _extract(
    sentences: list[tuple[str, int, int]], pattern: re.Pattern[str], kind: str, limit: int = 10
) -> list[ExtractedItem]:
    out = [ExtractedItem(s, a, b, kind) for s, a, b in sentences if pattern.search(s)]
    return out[:limit]


def summarize(text: str, max_sentences: int = 5) -> SummaryResult:
    """Summarize ``text`` deterministically.

    Raises EmptyInputError for empty/whitespace-only input.
    """
    if not text or not text.strip():
        raise EmptyInputError("input text is empty")

    sents = _sentences_with_spans(text)
    if not sents:
        raise EmptyInputError("input text has no sentences")

    plain = [s for s, _, _ in sents]
    freq = _frequency_table(plain)
    scored = sorted(
        range(len(sents)),
        key=lambda i: (-_score(plain[i], freq), i),
    )
    top = sorted(scored[: max(1, max_sentences)])
    summary = [plain[i] for i in top]

    return SummaryResult(
        summary=summary,
        decisions=_extract(sents, DECISION_PAT, "decision"),
        action_items=_extract(sents, ACTION_PAT, "action_item"),
        risks=_extract(sents, RISK_PAT, "risk"),
        input_chars=len(text),
    )
