"""Tool registry: typed tool definitions -> JSON schemas for the model -> execution.

Concepts:
- The tool *description* is part of the prompt. Write it for the model: say when to
  use the tool, when not to, and what it returns.
- Validate the arguments (pydantic) before running anything. A validation error goes
  back to the model as a tool result so it can correct itself; it is not an exception.
- Return results small and structured. Large tool outputs fill up the context.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable

from pydantic import BaseModel, ValidationError

from support_agent.store import StoreDB


@dataclass
class ToolContext:
    """Per-conversation dependencies the tools may use. The model never sees this."""
    db: StoreDB
    customer_id: str                      # the authenticated user: tools must scope to it
    retriever: Any | None = None          # support_agent.rag.Retriever, once built


@dataclass
class Tool:
    name: str
    description: str
    args_model: type[BaseModel]
    fn: Callable[[ToolContext, BaseModel], Any]
    requires_confirmation: bool = False   # write actions: see guardrails.py

    def schema(self) -> dict:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.args_model.model_json_schema(),
            },
        }


@dataclass
class ToolRegistry:
    tools: dict[str, Tool] = field(default_factory=dict)

    def register(self, tool: Tool) -> None:
        self.tools[tool.name] = tool

    def schemas(self) -> list[dict]:
        return [t.schema() for t in self.tools.values()]

    def execute(self, name: str, raw_args: str, ctx: ToolContext) -> str:
        tool = self.tools.get(name)
        if tool is None:
            return json.dumps({"error": f"unknown tool '{name}'"})
        try:
            args = tool.args_model.model_validate_json(raw_args or "{}")
        except ValidationError as e:
            return json.dumps({"error": "invalid arguments", "details": e.errors(include_url=False)})
        try:
            return json.dumps(tool.fn(ctx, args), default=str)
        except Exception as e:  # report the failure to the model so it can recover
            return json.dumps({"error": f"{type(e).__name__}: {e}"})
