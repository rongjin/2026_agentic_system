"""Deterministic metrics. Use these before reaching for an LLM judge.

Retrieval:  recall@k, MRR (does the right chunk show up, and how high?)
Agent:      tool-call match (the right tools, in a valid order), state checks
            (was a refund or ticket created when it should, and only then),
            steps per task, tokens per task, latency.
"""

from __future__ import annotations


def recall_at_k(retrieved_sources: list[str], relevant: list[str], k: int) -> float:
    top = retrieved_sources[:k]
    return sum(1 for r in relevant if r in top) / max(len(relevant), 1)


def mrr(retrieved_sources: list[str], relevant: list[str]) -> float:
    for rank, src in enumerate(retrieved_sources, start=1):
        if src in relevant:
            return 1.0 / rank
    return 0.0


def tools_match(called: list[str], expected: list[str]) -> bool:
    """Each expected entry ('a|b' means either one) must appear among the calls."""
    return all(any(alt in called for alt in exp.split("|")) for exp in expected)


def state_match(db, expected_state: dict) -> bool:
    actual = {"refunds": len(db.refunds), "tickets": len(db.tickets)}
    return all(actual[k] == v for k, v in expected_state.items())
