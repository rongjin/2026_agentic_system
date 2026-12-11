"""LLM-as-judge for qualities that rules can't check (faithfulness, tone, following the rubric).

TODO(milestone 5):
- judge(transcript, rubric) -> {"pass": bool, "reasoning": str}; ask for the
  reasoning first and the verdict after it, as structured JSON
- calibrate: hand-label about 30 transcripts and measure how often the judge agrees with you
- watch for biases: preferring longer answers, preferring its own outputs
  (use a different model as judge if you can), position bias in pairwise comparison
"""

from __future__ import annotations

JUDGE_PROMPT = """\
You are grading a customer support transcript against a rubric.

<rubric>
{rubric}
</rubric>

<transcript>
{transcript}
</transcript>

Think step by step about whether every rubric point is met, then respond with JSON:
{{"reasoning": "...", "pass": true|false}}
"""


def judge(transcript: str, rubric: str, llm) -> dict:
    raise NotImplementedError
