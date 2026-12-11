"""Domain tools for the support agent. build_registry() is the single place to register them."""

from support_agent.harness.tools import ToolRegistry

from . import escalation, knowledge, orders, refunds


def build_registry() -> ToolRegistry:
    reg = ToolRegistry()
    for module in (orders, refunds, knowledge, escalation):
        for tool in module.TOOLS:
            reg.register(tool)
    return reg
