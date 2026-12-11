from pydantic import BaseModel, Field

from support_agent.harness.tools import Tool, ToolContext


class GetOrderArgs(BaseModel):
    order_id: str = Field(description="Order ID, e.g. 'O1001'")


def get_order(ctx: ToolContext, args: GetOrderArgs) -> dict:
    order = ctx.db.get_order(args.order_id)
    # Authorization is enforced here, in code; the prompt alone is not enough.
    if order is None or order["customer_id"] != ctx.customer_id:
        return {"error": "order not found"}
    return order


class ListOrdersArgs(BaseModel):
    pass


def list_orders(ctx: ToolContext, args: ListOrdersArgs) -> list[dict]:
    return [{"id": o["id"], "status": o["status"], "placed_at": o["placed_at"], "total": o["total"]}
            for o in ctx.db.list_orders(ctx.customer_id)]


TOOLS = [
    Tool("get_order", "Get full details (items, status, dates, total) of one of the customer's orders.",
         GetOrderArgs, get_order),
    Tool("list_orders", "List the current customer's orders, as a summary of each. Use this when the "
         "customer doesn't know the order ID.", ListOrdersArgs, list_orders),
]
