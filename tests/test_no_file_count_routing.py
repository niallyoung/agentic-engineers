"""Guard: role/routing material must size work by complexity and scope, never by file count."""

import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
NUM = r"(?:\d+|one|two|three|four|five)"
PATTERNS = [
    re.compile(rf"\b{NUM}[- ]files?\b.{{0,20}}(?:limit|boundary|cap)", re.I),
    re.compile(rf"(?:at most|no more than|up to|more than|fewer than|over|under|exceeds?)\s+{NUM}\s+(?:files|packages)", re.I),
    re.compile(rf"[≤<>]=?\s*{NUM}\s+files", re.I),
    re.compile(r"files/packages", re.I),
    re.compile(r"same package", re.I),
]
# Historical records legitimately quote old rules.
EXCLUDED_PARTS = {"decisions", "dist", "__pycache__"}


def _role_material():
    files = [ROOT / "src" / "AGENTS.md", ROOT / "docs" / "AGENTS.md"]
    files += (ROOT / "src" / "agents").glob("*.md")
    files += (ROOT / "src" / "skills").glob("*/SKILL.md")
    files += (ROOT / "docs").glob("*.md")
    files += (ROOT / "config").glob("*.yaml")
    return [f for f in files if f.exists() and not EXCLUDED_PARTS & set(f.parts)]


def test_no_file_count_routing_thresholds():
    hits = []
    for f in _role_material():
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if any(p.search(line) for p in PATTERNS):
                hits.append(f"{f.relative_to(ROOT)}:{n}: {line.strip()}")
    assert not hits, "File-count routing rules found; use complexity/scope criteria:\n" + "\n".join(hits)
