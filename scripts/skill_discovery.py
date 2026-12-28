"""Publish the citation skill for clients that probe a supplied site URL."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit


SCHEMA = "https://schemas.agentskills.io/discovery/0.2.0/schema.json"
DISCOVERY_DIR = Path(".well-known/agent-skills")
SKILL_NAME = "yuxuan-citations"


def _metadata(content: bytes) -> dict[str, str]:
    """Read the two plain, single-line YAML fields used by the repository."""
    lines = content.decode("utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("SKILL.md needs YAML front matter")
    end = lines.index("---", 1)
    if not any(line.strip() for line in lines[end + 1:]):
        raise ValueError("SKILL.md needs instructions")
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        if key not in ("name", "description"):
            continue
        value = value.strip()
        if key in fields or not value or value[0] in "\"'|>#" or " #" in value or ": " in value:
            raise ValueError(f"SKILL.md needs a single plain-text {key}")
        fields[key] = value
    if fields.get("name") != SKILL_NAME:
        raise ValueError(f"SKILL.md name must match the {SKILL_NAME} directory")
    if not 1 <= len(fields.get("description", "")) <= 1024:
        raise ValueError("SKILL.md description must contain 1 to 1024 characters")
    return fields


def write_skill_discovery(repo_root: Path, output_dir: Path, base_url: str) -> None:
    """Emit a v0.2.0 index and the original, self-contained SKILL.md under the site prefix."""
    base = urlsplit(base_url)
    if base.scheme not in {"https", "http"} or not base.hostname or base.query or base.fragment:
        raise ValueError("Expected a site base URL without a query or fragment")
    source = repo_root / "skills" / SKILL_NAME / "SKILL.md"
    content = source.read_bytes()
    fields = _metadata(content)
    artifact = DISCOVERY_DIR / fields["name"] / "SKILL.md"
    entry = {
        **fields,
        "type": "skill-md",
        "url": f"{base_url.rstrip('/')}/{artifact.as_posix()}",
        "digest": "sha256:" + hashlib.sha256(content).hexdigest(),
    }
    index = {"$schema": SCHEMA, "skills": [entry]}
    (output_dir / artifact).parent.mkdir(parents=True, exist_ok=True)
    (output_dir / artifact).write_bytes(content)
    (output_dir / DISCOVERY_DIR / "index.json").write_text(
        json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
