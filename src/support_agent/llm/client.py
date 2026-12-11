"""Thin wrapper over an OpenAI-compatible chat API (Ollama, vLLM, hosted).

Keep this layer thin. The harness depends on `LLMClient.chat` only, so tests can
pass in a fake client and evals can swap models without touching agent code.
"""

from __future__ import annotations

from typing import Any

from openai import OpenAI

from support_agent.config import Settings


class LLMClient:
    def __init__(self, settings: Settings, model: str | None = None):
        self._client = OpenAI(base_url=settings.base_url, api_key=settings.api_key)
        self.model = model or settings.model
        self.embed_model = settings.embed_model

    def chat(self, messages: list[dict[str, Any]], tools: list[dict] | None = None, **kwargs) -> Any:
        """Return the assistant message (with `.content` and `.tool_calls`)."""
        resp = self._client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=tools or None,
            **kwargs,
        )
        # TODO(milestone 2): record resp.usage (prompt/completion tokens) in the trace.
        return resp.choices[0].message

    def embed(self, texts: list[str]) -> list[list[float]]:
        resp = self._client.embeddings.create(model=self.embed_model, input=texts)
        return [d.embedding for d in resp.data]
