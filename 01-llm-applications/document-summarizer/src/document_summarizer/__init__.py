"""AI Meeting and Document Summarizer.

Deterministic-first: the default path is a rule-based extractive engine
with no model dependency. An optional LLM adapter interface exists for
future provider integrations and is never on the critical path.
"""

from .core import SummaryResult, summarize

__all__ = ["SummaryResult", "summarize"]
