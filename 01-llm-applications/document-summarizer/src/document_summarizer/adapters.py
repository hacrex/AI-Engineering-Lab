"""Optional LLM provider adapter.

The deterministic core never calls these. An adapter is only used by
future enhancement layers (e.g. abstractive rewrites) and must remain
behind this protocol so the application can run fully offline.
"""

from __future__ import annotations

import json
import os
import urllib.request
from typing import Protocol


class LLMProvider(Protocol):
    name: str

    def complete(self, prompt: str, *, timeout: float = 30.0) -> str: ...


class NullProvider:
    """Default provider: nothing configured, nothing called."""

    name = "null"

    def complete(self, prompt: str, *, timeout: float = 30.0) -> str:
        raise RuntimeError(
            "No LLM provider configured. The deterministic core does not "
            "require one; set MODEL_PROVIDER if an enhancement layer needs it."
        )


class OllamaProvider:
    """Local Ollama runtime (http://localhost:11434 by default)."""

    name = "ollama"

    def __init__(self, base_url: str | None = None, model: str = "llama3.1:8b") -> None:
        self.base_url = (base_url or os.environ.get("OLLAMA_URL", "http://localhost:11434")).rstrip(
            "/"
        )
        self.model = model

    def complete(self, prompt: str, *, timeout: float = 30.0) -> str:
        payload = json.dumps({"model": self.model, "prompt": prompt, "stream": False}).encode()
        req = urllib.request.Request(
            f"{self.base_url}/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode())
        return str(body.get("response", ""))


def get_provider() -> LLMProvider:
    """Factory driven by environment; never a hard dependency."""
    provider = os.environ.get("MODEL_PROVIDER", "null").lower()
    if provider == "ollama":
        return OllamaProvider()
    return NullProvider()
