# Customer Support Agent (study project)

A support agent for a fictional online retailer. I'm building it to learn the
parts of AI engineering system design: **harnesses, context engineering, RAG and evals**.

It runs against any OpenAI-compatible endpoint, by default a local model on Ollama.

## Quickstart

```bash
ollama pull qwen3:30b && ollama pull nomic-embed-text
cp .env.example .env
pip install -e ".[dev,rag]"
pytest                               # offline tests with a scripted fake LLM
python -m support_agent.cli          # chat as customer C001
python -m evals.run_agent            # end-to-end eval on evals/datasets/tasks.jsonl
```

## Layout

```
src/support_agent/
  llm/        thin OpenAI-compatible client (swap local / hosted models)
  harness/    agent loop, tool registry, guardrails, tracing        -> HARNESS
  context/    prompts, context builder, memory/compaction           -> CONTEXT ENGINEERING
  rag/        chunking, embeddings index, retriever                 -> RAG
  tools/      domain tools: orders, refunds, policy search, escalation
  store/      in-memory fake backend (orders, refunds, tickets)
  cli.py      interactive chat
evals/
  datasets/   retrieval.jsonl (query -> relevant doc), tasks.jsonl (scenarios + expected outcomes)
  metrics.py  deterministic metrics: recall@k, MRR, tool match, state checks
  judges.py   LLM-as-judge for rubric grading                       -> EVALS
  run_*.py    eval runners; results go to evals/reports/
data/
  kb/         policy docs (the RAG corpus)
  store/      seed data for the fake backend
docs/
  roadmap.md  milestones, each tied to a concept
  design.md   write-up in system-design-interview format
tests/        unit tests (no LLM needed)
```

See [docs/roadmap.md](docs/roadmap.md) for the build order.
