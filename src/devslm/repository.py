"""Small repository context selector; deliberately not a full RAG system."""
from __future__ import annotations

from pathlib import Path

IGNORED_DIRS = {".git", ".venv", "node_modules", "target", "build", "dist", "__pycache__", ".idea"}
TEXT_SUFFIXES = {".py", ".java", ".kt", ".js", ".ts", ".tsx", ".go", ".rs", ".sql", ".xml", ".yml", ".yaml", ".json", ".toml", ".md", ".sh", ".dockerfile"}


def select_context(root: str, query: str, max_files: int = 8, max_chars: int = 24000) -> tuple[list[str], str]:
    base = Path(root).resolve()
    candidates = []
    terms = {term.lower() for term in query.replace("/", " ").replace(":", " ").split() if len(term) > 2}
    for path in base.rglob("*"):
        if not path.is_file() or any(part in IGNORED_DIRS for part in path.relative_to(base).parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name.lower() != "dockerfile":
            continue
        try:
            text = path.read_text(errors="ignore")
        except OSError:
            continue
        score = sum(text.lower().count(term) for term in terms) + sum(term in str(path).lower() for term in terms) * 3
        candidates.append((score, path, text))
    candidates.sort(key=lambda item: (-item[0], str(item[1])))
    selected, remaining = [], max_chars
    chunks = []
    for score, path, content in candidates[:max_files]:
        if remaining <= 0:
            break
        snippet = content[:remaining]
        selected.append(str(path.relative_to(base)))
        chunks.append(f"FILE: {path.relative_to(base)}\n{snippet}")
        remaining -= len(snippet)
    return selected, "\n\n".join(chunks)

