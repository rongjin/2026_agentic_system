"""Context builder: decides what goes into the context window on each turn.

Context engineering covers *what* the model sees, *in what order*, and *how much*.
Layers to assemble, in a stable order (stable prefixes also help prompt caching):

    1. system prompt (instructions and policies)  -- static
    2. tool definitions                            -- static
    3. customer profile (tier, recent orders)      -- per session, injected up front
    4. retrieved KB chunks (RAG)                   -- per turn; or left to a tool
    5. conversation summary (from compaction)      -- when history is long
    6. recent messages, verbatim                   -- sliding window

TODO(milestone 2):
- build(history, ctx) -> messages, under a token budget per layer
- decide how to retrieve: always inject chunks up front, or let the model call
  search_policy (agentic RAG)? Measure both with evals.
- count tokens and log the budget breakdown to the trace
"""

from __future__ import annotations

from typing import Any


def build_messages(history: list[dict[str, Any]], ctx: Any, token_budget: int = 8000) -> list[dict[str, Any]]:
    raise NotImplementedError
