from pydantic import BaseModel, Field

from support_agent.harness.tools import Tool, ToolContext


class CreateRefundArgs(BaseModel):
    order_id: str
    amount: float = Field(gt=0)
    reason: str


def create_refund(ctx: ToolContext, args: CreateRefundArgs) -> dict:
    order = ctx.db.get_order(args.order_id)
    if order is None or order["customer_id"] != ctx.customer_id:
        return {"error": "order not found"}
    # TODO(milestone 4): move policy checks to guardrails.check_tool_call
    # (return window by tier, non-returnable SKUs, amount <= total, >$500 -> escalate).
    return ctx.db.create_refund(args.order_id, args.amount, args.reason)


TOOLS = [
    Tool("create_refund", "Issue a refund for an order. Use only after checking the return policy "
         "and confirming the order and amount with the customer.",
         CreateRefundArgs, create_refund, requires_confirmation=True),
]
