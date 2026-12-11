from pydantic import BaseModel, Field

from support_agent.harness.tools import Tool, ToolContext


class SearchPolicyArgs(BaseModel):
    query: str = Field(description="A standalone search query, e.g. 'return window for gold members'")


def search_policy(ctx: ToolContext, args: SearchPolicyArgs) -> list[dict]:
    if ctx.retriever is None:
        return [{"error": "knowledge base not indexed yet (milestone 3)"}]
    return [{"source": c.source, "text": c.text} for c in ctx.retriever.search(args.query)]


TOOLS = [
    Tool("search_policy", "Search the store's policy knowledge base (returns, shipping, warranty, "
         "account). Always use it before answering a policy question.",
         SearchPolicyArgs, search_policy),
]
