"""Split KB documents into retrievable chunks.

TODO(milestone 3): try several strategies and compare them with evals/run_retrieval.py.
- fixed size, with overlap
- split on markdown headings (each '## Section' is a chunk; keep the doc title as a prefix)
Keep metadata (source file, section heading) on every chunk so answers can cite sources.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Chunk:
    id: str
    text: str
    source: str
    metadata: dict = field(default_factory=dict)


def load_documents(kb_dir: Path) -> list[tuple[str, str]]:
    return [(p.name, p.read_text()) for p in sorted(kb_dir.glob("*.md"))]


def chunk_by_heading(source: str, text: str) -> list[Chunk]:
    raise NotImplementedError
