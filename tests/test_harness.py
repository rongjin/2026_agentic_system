"""Test the loop with a scripted fake LLM: deterministic, fast, needs no GPU."""

from types import SimpleNamespace as NS

from support_agent.harness import Agent, ToolContext
from support_agent.store import StoreDB
from support_agent.tools import build_registry


class ScriptedLLM:
    def __init__(self, replies):
        self.replies = list(replies)

    def chat(self, messages, tools=None, **kw):
        return self.replies.pop(0)


def tool_call(name, args, id="call_1"):
    return NS(id=id, type="function", function=NS(name=name, arguments=args))


def test_loop_runs_tool_then_answers():
    llm = ScriptedLLM([
        NS(content=None, tool_calls=[tool_call("get_order", '{"order_id": "O1002"}')]),
        NS(content="Your order O1002 has shipped.", tool_calls=None),
    ])
    agent = Agent(llm=llm, registry=build_registry())
    result = agent.run("where's my order?", ToolContext(db=StoreDB().fork(), customer_id="C001"))
    assert result.stopped_reason == "answered"
    assert [e["name"] for e in result.trace.tool_calls()] == ["get_order"]
    assert any(m["role"] == "tool" and "shipped" in m["content"] for m in result.messages)


def test_max_turns_stops_runaway_loop():
    llm = ScriptedLLM([NS(content=None, tool_calls=[tool_call("list_orders", "{}")])] * 3)
    agent = Agent(llm=llm, registry=build_registry(), max_turns=3)
    result = agent.run("hi", ToolContext(db=StoreDB().fork(), customer_id="C001"))
    assert result.stopped_reason == "max_turns"
