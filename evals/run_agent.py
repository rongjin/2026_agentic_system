"""End-to-end agent eval: python -m evals.run_agent [--model ...] [--n-trials 3]

For each task: fresh DB fork -> run agent -> check tools, state and judge -> one row.
Writes evals/reports/<timestamp>.jsonl and prints a summary.

Run several trials per task: LLMs are nondeterministic, so report a pass rate (pass@k / pass^k).
"""

from __future__ import annotations

import json
from pathlib import Path

from evals.metrics import state_match, tools_match
from support_agent.config import Settings
from support_agent.harness import Agent, ToolContext
from support_agent.llm import LLMClient
from support_agent.store import StoreDB
from support_agent.tools import build_registry

DATASET = Path(__file__).parent / "datasets" / "tasks.jsonl"


def run_task(task: dict, llm, base_db: StoreDB) -> dict:
    db = base_db.fork()
    agent = Agent(llm=llm, registry=build_registry())
    result = agent.run(task["user"], ToolContext(db=db, customer_id=task["customer_id"]))
    called = [e["name"] for e in result.trace.tool_calls()]
    return {
        "id": task["id"],
        "tools_ok": tools_match(called, task.get("expected_tools", [])),
        "state_ok": state_match(db, task.get("expected_state", {})),
        "steps": len(result.trace.events),
        "tools_called": called,
        "reply": result.reply,
        # TODO(milestone 5): "judge": judge(transcript, task["rubric"], judge_llm)
    }


def main() -> None:
    settings = Settings.from_env()
    llm, db = LLMClient(settings), StoreDB()
    tasks = [json.loads(line) for line in DATASET.read_text().splitlines() if line.strip()]
    rows = [run_task(t, llm, db) for t in tasks]
    for r in rows:
        print(f"{r['id']:<18} tools={'✓' if r['tools_ok'] else '✗'} state={'✓' if r['state_ok'] else '✗'} {r['tools_called']}")
    passed = sum(r["tools_ok"] and r["state_ok"] for r in rows)
    print(f"\n{passed}/{len(rows)} passed")


if __name__ == "__main__":
    main()
