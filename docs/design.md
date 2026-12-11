# System Design: Customer Support Agent

Fill this in as you build it. It doubles as practice for answering the interview question.

## 1. Requirements
- Functional: order status, policy Q&A, returns/refunds, escalation to a human
- Non-functional: latency target (p95?), cost per conversation, accuracy, safety (no unauthorized refunds), auditability
- Scale assumptions: conversations/day, KB size, peak QPS

## 2. High-level architecture
```
user ─▶ API/gateway ─▶ input guardrails ─▶ agent harness (loop)
                                             │   ├─ context builder (prompt, profile, memory, RAG)
                                             │   ├─ LLM (router: small/large model)
                                             │   └─ tools ─▶ orders / refunds / tickets APIs
                                             ▼
                                   output guardrails ─▶ user
                    traces ─▶ eval pipeline / dashboards / human review
```

## 3. Key decisions & trade-offs
| Decision | Options | Chosen | Why (with eval numbers) |
|---|---|---|---|
| Agent pattern | single agent + tools / workflow / multi-agent | | |
| Retrieval | inject up front / agentic tool / hybrid | | |
| Chunking | fixed / heading / semantic | | |
| Memory | full history / sliding window / summary | | |
| Model | local small / hosted large / routing | | |
| Safety | prompt-only / code guardrails / human approval | | |

## 4. Evaluation strategy
- Offline: retrieval metrics, task success, state checks, LLM judge (calibrated)
- Online: resolution rate, escalation rate, CSAT, human review sampling
- Regression gating before deploy

## 5. Failure modes & mitigations
- hallucinated policy → grounding + citations + judge check
- unauthorized actions → scoping in code + confirmation + limits
- prompt injection → input checks, treat tool/KB content as data
- runaway loops / cost → max_turns, token budgets

## 6. What I'd do next at scale
