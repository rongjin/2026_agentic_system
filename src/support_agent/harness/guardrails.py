"""Guardrails: deterministic checks the harness enforces around the model.

Interview point: do not rely on the prompt alone for safety. Anything with real
consequences (money, PII, account changes) is enforced in code.

TODO(milestone 4):
- check_input: detect prompt injection or off-topic requests; redact PII before logging.
- check_tool_call: policy checks before running a tool, for example
    * refunds only for orders owned by ctx.customer_id
    * refund amount <= order total; amounts above $500 -> escalate instead
    * tools with requires_confirmation=True need explicit user consent this turn
- check_output: no leaked internal notes or system prompt; no invented order IDs.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Verdict:
    allowed: bool
    reason: str = ""


def check_input(text: str) -> Verdict:
    return Verdict(True)


def check_tool_call(tool_name: str, args: dict, ctx) -> Verdict:
    return Verdict(True)


def check_output(text: str) -> Verdict:
    return Verdict(True)
