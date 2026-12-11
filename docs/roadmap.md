# Roadmap

Each milestone ends with an eval run, so every change has a number attached.

## M1: Harness v0 (scaffold done)
- [x] tool registry with pydantic validation; errors go back to the model
- [x] agent loop: model -> tools -> repeat, with max_turns
- [x] fake backend + domain tools, with authorization in code
- [ ] run the CLI against the local model; read the traces; note the failure modes
- [ ] `python -m evals.run_agent`: record the **baseline** pass rate

## M2: Context engineering
- [ ] context builder with layers and per-layer token budgets (`context/builder.py`)
- [ ] inject the customer profile at session start vs. fetching it with a tool: compare
- [ ] compaction once the conversation gets long; clear old tool results (`context/memory.py`)
- [ ] log token usage and latency per turn; prompt version in traces
- Learn: context rot, the lost-in-the-middle effect, prompt caching and stable prefixes, writing tool descriptions

## M3: RAG
- [ ] chunking: fixed-size vs. by heading → compare recall@k with `evals/run_retrieval.py`
- [ ] dense retrieval (numpy index) → hybrid with BM25 + RRF → reranking
- [ ] agentic RAG (a tool the model calls) vs. always injecting chunks up front
- [ ] answers cite their sources; groundedness checked by the judge
- Learn: embedding choice, chunk size trade-offs, ANN indexes, when RAG beats long context

## M4: Guardrails & reliability
- [ ] policy checks in code before write tools (`harness/guardrails.py`)
- [ ] confirmation step for refunds; escalation as a first-class outcome
- [ ] prompt-injection tests (inside the user message, and inside KB documents)
- [ ] retries, timeouts, fallback model
- Learn: defense in depth, human-in-the-loop, blast radius of tools

## M5: Evals, properly
- [ ] grow tasks.jsonl to 30+ scenarios (happy paths, edge cases, adversarial)
- [ ] LLM judge + calibration against your own labels
- [ ] multiple trials per task → pass@k; compare models (local vs. hosted)
- [ ] simulated user (an LLM plays the customer) for multi-turn tasks
- [ ] regression gate: a change to a prompt or tool must not lower the pass rate
- Learn: offline vs. online eval, judge bias, eval-driven development

## M6 (stretch)
- [ ] serve it as an API (FastAPI) with streaming
- [ ] rewrite the loop with LangGraph and compare it with your hand-written harness
- [ ] multi-agent: a router plus specialist agents (billing, shipping). Is it worth it?
- [ ] observability dashboard over traces
