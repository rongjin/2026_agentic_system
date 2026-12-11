"""Interactive chat: python -m support_agent.cli [--customer C001] [--trace]"""

from __future__ import annotations

import argparse

from support_agent.config import TRACE_DIR, Settings
from support_agent.harness import Agent, ToolContext
from support_agent.llm import LLMClient
from support_agent.store import StoreDB
from support_agent.tools import build_registry


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--customer", default="C001")
    parser.add_argument("--trace", action="store_true", help="save each turn's trace under traces/")
    args = parser.parse_args()

    settings = Settings.from_env()
    agent = Agent(llm=LLMClient(settings), registry=build_registry(), max_turns=settings.max_turns)
    ctx = ToolContext(db=StoreDB().fork(), customer_id=args.customer)

    print(f"Support agent ({settings.model}) chatting as customer {args.customer}. Ctrl-D to quit.")
    turn = 0
    while True:
        try:
            user = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not user:
            continue
        result = agent.run(user, ctx)
        for e in result.trace.tool_calls():
            print(f"  [tool] {e['name']}({e['args']})")
        print(f"agent> {result.reply}")
        if args.trace:
            result.trace.save(TRACE_DIR / f"turn_{turn:03d}.jsonl")
        turn += 1


if __name__ == "__main__":
    main()
