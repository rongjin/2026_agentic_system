"""Settings loaded from environment variables (and an optional .env file)."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
KB_DIR = DATA_DIR / "kb"
SEED_PATH = DATA_DIR / "store" / "seed.json"
INDEX_DIR = DATA_DIR / "index"
TRACE_DIR = ROOT / "traces"


def _load_dotenv(path: Path = ROOT / ".env") -> None:
    """Tiny .env loader so we avoid an extra dependency."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_key: str
    model: str
    embed_model: str
    judge_model: str
    max_turns: int

    @classmethod
    def from_env(cls) -> "Settings":
        _load_dotenv()
        return cls(
            base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
            api_key=os.getenv("LLM_API_KEY", "ollama"),
            model=os.getenv("LLM_MODEL", "qwen3:30b"),
            embed_model=os.getenv("EMBED_MODEL", "nomic-embed-text"),
            judge_model=os.getenv("JUDGE_MODEL", os.getenv("LLM_MODEL", "qwen3:30b")),
            max_turns=int(os.getenv("MAX_TURNS", "8")),
        )
