"""The agent loop, the core of the harness.

v0 (works now): call the model -> run any tool calls -> append the results -> repeat,
until the model answers in plain text or we reach max_turns.

Milestones to add (see docs/roadmap.md):
- [ ] guardrails: input checks, and confirmation before write tools (guardrails.py)
- [ ] context builder in place of the raw message list (context/builder.py)
- [ ] compaction once the conversation passes a token budget (context/memory.py)
- [ ] tracing of every step, with token usage and latency (trace.py)
- [ ] retries/timeouts for model calls; parallel tool calls
- [ ] escalation to a human as a first-class result
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from support_agent.context.prompts import SYSTEM_PROMPT
from support_agent.harness.tools import ToolContext, ToolRegistry
from support_agent.harness.trace import Trace


@dataclass
class AgentResult:
    reply: str
    messages: list[dict[str, Any]]
    trace: Trace
    stopped_reason: str  # "answered" | "max_turns" | "escalated" | "blocked"


@dataclass
class Agent:
    llm: Any                      # anything with .chat(messages, tools) -> message
    registry: ToolRegistry
    max_turns: int = 8
    system_prompt: str = SYSTEM_PROMPT
    history: list[dict[str, Any]] = field(default_factory=list)

    def run(self, user_message: str, ctx: ToolContext) -> AgentResult:
        trace = Trace()
        if not self.history:
            self.history.append({"role": "system", "content": self.system_prompt})
        self.history.append({"role": "user", "content": user_message})

        for turn in range(self.max_turns):
            msg = self.llm.chat(self.history, tools=self.registry.schemas())
            trace.log("llm", turn=turn, content=msg.content, tool_calls=_calls(msg))

            if not msg.tool_calls:
                self.history.append({"role": "assistant", "content": msg.content or ""})
                return AgentResult(msg.content or "", self.history, trace, "answered")

            self.history.append({
                "role": "assistant",
                "content": msg.content or "",
                "tool_calls": [tc.model_dump() if hasattr(tc, "model_dump") else tc
                               for tc in msg.tool_calls],
            })
            for tc in msg.tool_calls:
                result = self.registry.execute(tc.function.name, tc.function.arguments, ctx)
                trace.log("tool", name=tc.function.name, args=tc.function.arguments, result=result)
                self.history.append({"role": "tool", "tool_call_id": tc.id, "content": result})

        reply = "Sorry, I couldn't finish that. Let me connect you with a human agent."
        return AgentResult(reply, self.history, trace, "max_turns")


def _calls(msg: Any) -> list[dict]:
    return [{"name": tc.function.name, "args": tc.function.arguments} for tc in (msg.tool_calls or [])]
