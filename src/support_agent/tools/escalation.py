from typing import Literal

from pydantic import BaseModel

from support_agent.harness.tools import Tool, ToolContext


class EscalateArgs(BaseModel):
    summary: str
    priority: Literal["low", "normal", "high"] = "normal"


def escalate_to_human(ctx: ToolContext, args: EscalateArgs) -> dict:
    return ctx.db.create_ticket(ctx.customer_id, args.summary, args.priority)


TOOLS = [
    Tool("escalate_to_human", "Hand the conversation to a human agent with a short summary. Use it for "
         "warranty claims, refunds over $500, angry customers, or when you are unsure.",
         EscalateArgs, escalate_to_human),
]
