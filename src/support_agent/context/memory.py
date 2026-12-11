"""Memory: short-term (compaction) and long-term (per-customer facts).

TODO(milestone 2):
- compact(history, llm): once history passes N tokens, summarize the older turns
  into one message. Keep tool results that later turns still depend on.
- tool-result clearing: replace old, large tool outputs with short stubs.
- (later) long-term memory: store durable customer facts across sessions, and work
  out when they go stale or conflict.
"""

from __future__ import annotations

from typing import Any


def compact(history: list[dict[str, Any]], llm: Any, keep_last: int = 6) -> list[dict[str, Any]]:
    raise NotImplementedError
