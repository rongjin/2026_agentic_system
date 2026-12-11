"""Retriever: the interface the agent's search_policy tool calls.

TODO(milestone 3), in steps, measuring each with evals:
  1. dense retrieval (embeddings + index)
  2. hybrid: dense + BM25, merged with reciprocal rank fusion
  3. query rewriting (use conversation context to make the query standalone)
  4. reranking (an LLM or cross-encoder scores the top-k candidates)
"""

from __future__ import annotations

from typing import Protocol

from support_agent.rag.chunking import Chunk


class Retriever(Protocol):
    def search(self, query: str, k: int = 4) -> list[Chunk]: ...
