"""Structured trace of one agent run.

Traces are what you debug with and what you evaluate against: tool-call
correctness, number of steps, tokens and latency. Keep them as JSON lines so they
are easy to diff and to load into eval scripts.
"""

from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class Trace:
    events: list[dict[str, Any]] = field(default_factory=list)
    started: float = field(default_factory=time.time)

    def log(self, kind: str, **data: Any) -> None:
        self.events.append({"t": round(time.time() - self.started, 3), "kind": kind, **data})

    def tool_calls(self) -> list[dict]:
        return [e for e in self.events if e["kind"] == "tool"]

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w") as f:
            for e in self.events:
                f.write(json.dumps(e, default=str) + "\n")

    # TODO(milestone 2): token usage per call, total latency, cost estimate.
