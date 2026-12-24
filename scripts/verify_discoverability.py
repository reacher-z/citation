#!/usr/bin/env python3
"""Automated AI Discoverability & Agent-Readability Verification Suite.

Audits the ``reacher-z/citation`` repository across 6 categories (100 points):
  1. Corpus & Licensing Gates (20 pts)
  2. LLM & Agent Native Endpoints (20 pts)
  3. Structured Machine-Readable Data (15 pts)
  4. Static Site, SEO, Google Scholar & JSON-LD (25 pts)
  5. Internal Link & Consistency Audit (10 pts)
  6. Live MCP Server & CLI Smoke Test (10 pts)

Uses Python 3 standard library ONLY.

Usage:
  python3 scripts/verify_discoverability.py
  python3 scripts/verify_discoverability.py --json
  python3 scripts/verify_discoverability.py --strict
  python3 scripts/verify_discoverability.py --root /path/to/repo --strict --json
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import datetime
import html.parser
import json
import os
import pathlib
import re
import select
import sqlite3
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

EXPECTED_PAPER_COUNT = 50
REQUIRED_AI_BOTS = [
    "GPTBot",
    "OAI-SearchBot",
    "ClaudeBot",
    "Google-Extended",
    "PerplexityBot",
    "CCBot",
]
TARGET_SEARCH_QUERY = "WebsiteBench"
TARGET_CITEKEY = "zhang2026websitebench"
TARGET_ARXIV_ID = "2612.39766"
TARGET_TITLE_SUBSTRING = "WebsiteBench: Can AI Agents Rebuild Websites"

BIB_ENTRY_TYPES = (
    "article",
    "inproceedings",
    "proceedings",
    "book",
    "inbook",
    "incollection",
    "misc",
    "techreport",
    "phdthesis",
    "mastersthesis",
    "unpublished",
    "manual",
)

STOP_WORDS = {
    "the",
    "be",
    "to",
    "of",
    "that",
    "have",
    "with",
    "in",
    "for",
    "is",
    "on",
    "we",
    "are",
    "as",
    "by",
    "this",
    "an",
    "from",
}


# ---------------------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------------------


@dataclasses.dataclass
class BibEntry:
    entry_type: str
    citekey: str
    fields: Dict[str, str]
    raw: str

    @property
    def title(self) -> str:
        return self.fields.get("title", "")

    @property
    def author(self) -> str:
        return self.fields.get("author", "")


@dataclasses.dataclass
class CheckResult:
    check_id: str
    name: str
    category: str
    earned: float
    max_points: float
    p0: bool = False
    details: str = ""
    metrics: Dict[str, Any] = dataclasses.field(default_factory=dict)

    @property
    def status(self) -> str:
        if self.earned >= self.max_points - 1e-9:
            return "PASS"
        if self.earned > 0:
            return "WARN"
        return "FAIL"

    @property
    def p0_failed(self) -> bool:
        return self.p0 and self.status != "PASS"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.check_id,
            "name": self.name,
            "status": self.status,
            "p0": self.p0,
            "p0_failed": self.p0_failed,
            "earned": round(self.earned, 2),
            "max_points": round(self.max_points, 2),
            "details": self.details,
            "metrics": self.metrics,
        }


# ---------------------------------------------------------------------------
# Parsing & Normalization Utilities
# ---------------------------------------------------------------------------


def normalize_text(text: str) -> str:
    """Normalize text for case/punctuation-resilient matching."""
    text = text.replace("{", "").replace("}", "")
    text = (
        text.replace("\u2018", "'")
        .replace("\u2019", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2013", "-")
        .replace("\u2014", "-")
        .replace("\u00a0", " ")
    )
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def parse_bibtex(content: str) -> Tuple[List[BibEntry], List[str]]:
    """Parse BibTeX entries using a balanced-brace stdlib parser."""
    entries: List[BibEntry] = []
    errors: List[str] = []
    n = len(content)
    i = 0

    while i < n:
        at_idx = content.find("@", i)
        if at_idx == -1:
            break
        m = re.match(r"@([A-Za-z]+)\s*([{(])", content[at_idx:])
        if not m:
            i = at_idx + 1
            continue

        entry_type = m.group(1).lower()
        open_delim = m.group(2)
        close_delim = "}" if open_delim == "{" else ")"
        pos = at_idx + m.end()

        # Skip @comment / @preamble / @string gracefully
        depth = 1
        in_quotes = False
        j = pos
        while j < n and depth > 0:
            ch = content[j]
            if ch == '"' and (j == 0 or content[j - 1] != "\\"):
                in_quotes = not in_quotes
            elif not in_quotes:
                if ch == open_delim:
                    depth += 1
                elif ch == close_delim:
                    depth -= 1
            j += 1

        if depth != 0:
            errors.append(f"Unclosed BibTeX entry starting at offset {at_idx}")
            break

        raw = content[at_idx:j]
        body = content[pos : j - 1]
        i = j

        if entry_type in {"comment", "preamble", "string"}:
            continue

        comma_idx = body.find(",")
        if comma_idx == -1:
            errors.append(f"Malformed BibTeX entry without comma after citekey: {raw[:60]!r}")
            continue

        citekey = body[:comma_idx].strip()
        if not citekey or re.search(r"\s", citekey):
            errors.append(f"Invalid citekey {citekey!r} at offset {at_idx}")
            continue

        fields_text = body[comma_idx + 1 :]
        fields = _parse_bibtex_fields(fields_text)
        entries.append(BibEntry(entry_type=entry_type, citekey=citekey, fields=fields, raw=raw))

    # Check duplicate citekeys
    seen: Set[str] = set()
    for entry in entries:
        if entry.citekey in seen:
            errors.append(f"Duplicate citekey: {entry.citekey}")
        seen.add(entry.citekey)

    return entries, errors


def _parse_bibtex_fields(fields_text: str) -> Dict[str, str]:
    fields: Dict[str, str] = {}
    n = len(fields_text)
    i = 0

    while i < n:
        # Skip whitespace and trailing commas
        while i < n and fields_text[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break

        key_match = re.match(r"([A-Za-z_][A-Za-z0-9_-]*)\s*=\s*", fields_text[i:])
        if not key_match:
            # Advance to next comma/newline to avoid infinite loop
            next_sep = fields_text.find("\n", i)
            if next_sep == -1:
                break
            i = next_sep + 1
            continue

        key = key_match.group(1).lower()
        i += key_match.end()
        if i >= n:
            break

        ch = fields_text[i]
        if ch == "{":
            depth = 1
            start = i + 1
            i += 1
            while i < n and depth > 0:
                if fields_text[i] == "{" and fields_text[i - 1] != "\\":
                    depth += 1
                elif fields_text[i] == "}" and fields_text[i - 1] != "\\":
                    depth -= 1
                i += 1
            val = fields_text[start : i - 1].strip()
        elif ch == '"':
            start = i + 1
            i += 1
            while i < n:
                if fields_text[i] == '"' and fields_text[i - 1] != "\\":
                    break
                i += 1
            val = fields_text[start:i].strip()
            i += 1
        else:
            start = i
            while i < n and fields_text[i] not in ",\r\n}":
                i += 1
            val = fields_text[start:i].strip()

        fields[key] = re.sub(r"\s+", " ", val)

    return fields


def strip_code_and_bibtex(text: str) -> str:
    """Remove fenced code blocks, raw BibTeX blocks, and HTML tags to isolate prose."""
    # Remove fenced code blocks (```...``` or ~~~...~~~)
    cleaned = re.sub(r"(?ms)^[ \t]*(?:```+|~~~+).*?^[ \t]*(?:```+|~~~+)[ \t]*$", " ", text)

    # Remove bare BibTeX blocks outside fenced code blocks using balanced braces
    out_parts: List[str] = []
    n = len(cleaned)
    i = 0
    bib_start_re = re.compile(
        r"@(?:" + "|".join(BIB_ENTRY_TYPES) + r")\s*\{", re.IGNORECASE
    )
    while i < n:
        m = bib_start_re.search(cleaned, i)
        if not m:
            out_parts.append(cleaned[i:])
            break
        out_parts.append(cleaned[i : m.start()])
        j = m.end()
        depth = 1
        while j < n and depth > 0:
            if cleaned[j] == "{":
                depth += 1
            elif cleaned[j] == "}":
                depth -= 1
            j += 1
        out_parts.append(" ")
        i = j

    cleaned = "".join(out_parts)
    # Strip HTML tags (e.g., <details>, <summary>, <img>, <br>)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    # Convert markdown links [label](url) -> label (drop URL noise)
    cleaned = re.sub(r"!\[([^\]]*)\]\([^)]+\)", " ", cleaned)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    # Strip bare URLs
    cleaned = re.sub(r"https?://\S+", " ", cleaned)
    # Strip markdown table divider lines and pipes
    cleaned = re.sub(r"(?m)^\s*\|?[\s:-]+\|[\s|:-]*$", " ", cleaned)
    cleaned = cleaned.replace("|", " ")
    # Strip inline code backticks & markdown emphasis markers
    cleaned = re.sub(r"[`*_~]", " ", cleaned)
    return cleaned


def analyze_fineweb_prose(text: str) -> Dict[str, Any]:
    """Compute FineWeb / Gopher-inspired prose quality heuristics."""
    all_tokens = re.findall(r"\S+", text)
    total_tokens = len(all_tokens)

    prose_text = strip_code_and_bibtex(text)
    prose_tokens = re.findall(r"\S+", prose_text)
    alpha_tokens = [t for t in prose_tokens if re.search(r"[A-Za-z]", t)]
    prose_words = re.findall(r"[A-Za-z][A-Za-z0-9'-]*", prose_text)

    prose_word_count = len(prose_words)
    alpha_ratio = len(alpha_tokens) / max(1, len(prose_tokens))
    mean_word_len = (
        sum(len(w) for w in prose_words) / max(1, prose_word_count)
    )

    # Gopher symbol-to-word ratio (# outside Markdown heading prefixes + ellipsis "...")
    no_md_headings = re.sub(r"(?m)^[ \t]*#{1,6}[ \t]+", "", text)
    gopher_symbols = no_md_headings.count("#") + text.count("...")
    gopher_sym_ratio = gopher_symbols / max(1, total_tokens)

    # BibTeX/markup symbol-to-word ratio on full text
    bib_symbols = sum(text.count(ch) for ch in "{}@\\")
    bib_sym_ratio = bib_symbols / max(1, total_tokens)

    # Stop-word diversity (excluding "and" which appears heavily in BibTeX author lists)
    lower_words = {w.lower() for w in prose_words}
    stop_word_hits = len(lower_words & STOP_WORDS)

    # Natural-language sentence count (sentences ending in ., ?, ! with >= 4 words)
    sentences = [
        s.strip()
        for s in re.split(r"(?<=[.!?])(?:\s+|$)", prose_text)
        if len(re.findall(r"[A-Za-z]+", s)) >= 5
    ]

    return {
        "total_tokens": total_tokens,
        "prose_word_count": prose_word_count,
        "alpha_ratio": round(alpha_ratio, 3),
        "mean_word_len": round(mean_word_len, 2),
        "gopher_sym_ratio": round(gopher_sym_ratio, 4),
        "bib_sym_ratio": round(bib_sym_ratio, 4),
        "stop_word_hits": stop_word_hits,
        "sentence_count": len(sentences),
    }


def extract_json_records(data: Any) -> Optional[List[Dict[str, Any]]]:
    """Extract list of paper dicts from either a top-level list or wrapper object."""
    if isinstance(data, list):
        return [x for x in data if isinstance(x, dict)]
    if isinstance(data, dict):
        for key in ("papers", "entries", "items", "data", "records"):
            val = data.get(key)
            if isinstance(val, list):
                return [x for x in val if isinstance(x, dict)]
    return None


def extract_record_citekey(rec: Dict[str, Any]) -> Optional[str]:
    for key in ("citekey", "cite_key", "bibtex_key", "key", "id"):
        val = rec.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return None


# ---------------------------------------------------------------------------
# HTML & Robots Parsers
# ---------------------------------------------------------------------------


class PageAuditParser(html.parser.HTMLParser):
    """Parse an HTML page to audit JSON-LD, Scholar meta tags, links, and JS-free text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_script = False
        self.in_style = False
        self.current_script_is_jsonld = False
        self._jsonld_buf: List[str] = []

        self.json_ld_blocks: List[str] = []
        self.meta_tags: List[Tuple[str, str]] = []
        self.canonical_hrefs: List[str] = []
        self.links: List[Tuple[str, str, str]] = []  # (tag, attr, value)
        self.visible_chunks: List[str] = []
        self.tag_count = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.tag_count += 1
        tag_l = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if tag_l == "script":
            self.in_script = True
            stype = attr_map.get("type", "").split(";")[0].strip().lower()
            self.current_script_is_jsonld = stype == "application/ld+json"
            self._jsonld_buf = []
            if "src" in attr_map and attr_map["src"].strip():
                self.links.append(("script", "src", attr_map["src"].strip()))
        elif tag_l == "style":
            self.in_style = True
        elif tag_l == "meta":
            name = (attr_map.get("name") or attr_map.get("property") or "").strip().lower()
            content = attr_map.get("content", "").strip()
            if name:
                self.meta_tags.append((name, content))
        elif tag_l == "link":
            rel_tokens = attr_map.get("rel", "").lower().split()
            href = attr_map.get("href", "").strip()
            if "canonical" in rel_tokens and href:
                self.canonical_hrefs.append(href)
            if href and "canonical" not in rel_tokens:
                self.links.append(("link", "href", href))
        elif tag_l == "a":
            href = attr_map.get("href", "").strip()
            if href:
                self.links.append(("a", "href", href))
        elif tag_l == "img":
            src = attr_map.get("src", "").strip()
            if src:
                self.links.append(("img", "src", src))

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "script":
            if self.current_script_is_jsonld:
                self.json_ld_blocks.append("".join(self._jsonld_buf).strip())
            self.in_script = False
            self.current_script_is_jsonld = False
            self._jsonld_buf = []
        elif tag_l == "style":
            self.in_style = False

    def handle_data(self, data: str) -> None:
        if self.in_script:
            if self.current_script_is_jsonld:
                self._jsonld_buf.append(data)
        elif not self.in_style:
            self.visible_chunks.append(data)

    @property
    def visible_text(self) -> str:
        return " ".join(self.visible_chunks)


def has_scholarly_article_type(obj: Any) -> bool:
    """Recursively detect '@type': 'ScholarlyArticle' in parsed JSON-LD."""
    if isinstance(obj, dict):
        t = obj.get("@type")
        if isinstance(t, str) and t.split("/")[-1] == "ScholarlyArticle":
            return True
        if isinstance(t, list) and any(
            isinstance(x, str) and x.split("/")[-1] == "ScholarlyArticle" for x in t
        ):
            return True
        if "@graph" in obj and has_scholarly_article_type(obj["@graph"]):
            return True
        for key, val in obj.items():
            if key != "@type" and isinstance(val, (dict, list)):
                if has_scholarly_article_type(val):
                    return True
    elif isinstance(obj, list):
        return any(has_scholarly_article_type(item) for item in obj)
    return False


def parse_robots_txt(content: str) -> Tuple[Dict[str, Dict[str, List[str]]], List[str]]:
    """Parse robots.txt into per-user-agent allow/disallow lists and sitemap URLs."""
    rules: Dict[str, Dict[str, List[str]]] = {}
    sitemaps: List[str] = []
    current_agents: List[str] = []
    saw_rule_since_agent = False

    for raw_line in content.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        directive, value = line.split(":", 1)
        directive = directive.strip().lower()
        value = value.strip()

        if directive == "sitemap":
            if value:
                sitemaps.append(value)
        elif directive == "user-agent":
            if saw_rule_since_agent:
                current_agents = []
                saw_rule_since_agent = False
            agent_l = value.lower()
            current_agents.append(agent_l)
            rules.setdefault(agent_l, {"allow": [], "disallow": []})
        elif directive in ("allow", "disallow") and current_agents:
            saw_rule_since_agent = True
            for agent_l in current_agents:
                rules[agent_l][directive].append(value)

    return rules, sitemaps


def is_bot_explicitly_allowed(rules: Dict[str, Dict[str, List[str]]], bot: str) -> bool:
    """Return True if bot has an explicit User-agent block allowing '/'."""
    entry = rules.get(bot.lower())
    if not entry:
        return False
    disallows = entry.get("disallow", [])
    allows = entry.get("allow", [])
    if "/" in disallows:
        return False
    # Explicitly allowed via 'Allow: /' OR empty 'Disallow:'
    return ("/" in allows) or ("" in disallows)


# ---------------------------------------------------------------------------
# MCP Stdio Client (Supports both newline JSON-RPC and Content-Length framing)
# ---------------------------------------------------------------------------


class StdioMCPClient:
    """Lightweight stdlib JSON-RPC 2.0 client for MCP stdio servers."""

    def __init__(self, cmd: List[str], cwd: pathlib.Path, framing: str = "newline") -> None:
        self.cmd = cmd
        self.cwd = cwd
        self.framing = framing  # "newline" or "content-length"
        self.proc: Optional[subprocess.Popen[bytes]] = None
        self._buf = bytearray()

    def start(self) -> None:
        self.proc = subprocess.Popen(
            self.cmd,
            cwd=str(self.cwd),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )

    def close(self) -> str:
        stderr_out = ""
        if self.proc is None:
            return stderr_out
        try:
            if self.proc.stdin and not self.proc.stdin.closed:
                self.proc.stdin.close()
        except OSError:
            pass
        try:
            self.proc.wait(timeout=2.0)
        except subprocess.TimeoutExpired:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=2.0)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(timeout=2.0)
        if self.proc.stderr:
            try:
                stderr_out = self.proc.stderr.read().decode("utf-8", errors="replace").strip()
            except OSError:
                pass
        return stderr_out

    def send(self, payload: Dict[str, Any]) -> None:
        assert self.proc is not None and self.proc.stdin is not None
        raw = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        if self.framing == "content-length":
            frame = f"Content-Length: {len(raw)}\r\n\r\n".encode("ascii") + raw
        else:
            frame = raw + b"\n"
        self.proc.stdin.write(frame)
        self.proc.stdin.flush()

    def _pop_message(self) -> Optional[Dict[str, Any]]:
        # Strip leading whitespace/newlines
        while self._buf and self._buf[:1] in (b"\r", b"\n", b" ", b"\t"):
            del self._buf[0]
        if not self._buf:
            return None

        # Detect Content-Length header framing automatically
        if self._buf.lower().startswith(b"content-length:"):
            header_end = self._buf.find(b"\r\n\r\n")
            sep_len = 4
            if header_end == -1:
                header_end = self._buf.find(b"\n\n")
                sep_len = 2
            if header_end == -1:
                return None
            header_text = self._buf[:header_end].decode("ascii", errors="replace")
            m = re.search(r"content-length\s*:\s*(\d+)", header_text, re.IGNORECASE)
            if not m:
                del self._buf[: header_end + sep_len]
                return None
            content_len = int(m.group(1))
            body_start = header_end + sep_len
            if len(self._buf) < body_start + content_len:
                return None
            body = bytes(self._buf[body_start : body_start + content_len])
            del self._buf[: body_start + content_len]
            return json.loads(body.decode("utf-8"))

        # Otherwise newline-delimited JSON-RPC
        nl = self._buf.find(b"\n")
        if nl == -1:
            return None
        line = bytes(self._buf[:nl]).strip()
        del self._buf[: nl + 1]
        if not line:
            return None
        try:
            return json.loads(line.decode("utf-8"))
        except json.JSONDecodeError:
            # Skip any accidental non-JSON log line on stdout
            return None

    def request(self, req_id: int, method: str, params: Optional[Dict[str, Any]] = None, timeout: float = 5.0) -> Optional[Dict[str, Any]]:
        assert self.proc is not None and self.proc.stdout is not None
        payload: Dict[str, Any] = {"jsonrpc": "2.0", "id": req_id, "method": method}
        if params is not None:
            payload["params"] = params
        self.send(payload)

        fd = self.proc.stdout.fileno()
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            msg = self._pop_message()
            while msg is not None:
                if msg.get("id") == req_id:
                    return msg
                msg = self._pop_message()

            remaining = max(0.0, deadline - time.monotonic())
            if remaining == 0:
                break
            rlist, _, _ = select.select([fd], [], [], min(0.25, remaining))
            if rlist:
                chunk = os.read(fd, 8192)
                if not chunk:
                    # EOF: try parsing anything left without trailing newline
                    if self._buf.strip():
                        try:
                            msg = json.loads(self._buf.decode("utf-8"))
                            self._buf.clear()
                            if isinstance(msg, dict) and msg.get("id") == req_id:
                                return msg
                        except json.JSONDecodeError:
                            pass
                    break
                self._buf.extend(chunk)
        return None

    def notify(self, method: str, params: Optional[Dict[str, Any]] = None) -> None:
        payload: Dict[str, Any] = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        self.send(payload)


def extract_mcp_result_text(resp: Dict[str, Any]) -> str:
    """Flatten MCP tools/call result content blocks (or raw result) into searchable text."""
    result = resp.get("result")
    if isinstance(result, dict):
        content = result.get("content")
        if isinstance(content, list):
            parts: List[str] = []
            for block in content:
                if isinstance(block, dict) and isinstance(block.get("text"), str):
                    parts.append(block["text"])
                else:
                    parts.append(json.dumps(block, ensure_ascii=False))
            return "\n".join(parts)
    return json.dumps(result, ensure_ascii=False)


# ---------------------------------------------------------------------------
# Category Auditors
# ---------------------------------------------------------------------------


def audit_category_1(repo: pathlib.Path) -> Tuple[List[CheckResult], List[BibEntry]]:
    cat = "1. Corpus & Licensing Gates"
    checks: List[CheckResult] = []
    entries: List[BibEntry] = []

    # C1.1 CITEME.bib intact & parseable (6 pts, P0)
    bib_path = repo / "CITEME.bib"
    if not bib_path.is_file():
        checks.append(
            CheckResult("C1.1", "CITEME.bib intact & parseable (50 entries)", cat, 0, 6, p0=True, details="Missing CITEME.bib")
        )
    else:
        bib_text = bib_path.read_text(encoding="utf-8", errors="replace")
        entries, errors = parse_bibtex(bib_text)
        valid_entries = [e for e in entries if e.citekey and e.title and e.author]
        if len(entries) == EXPECTED_PAPER_COUNT and len(valid_entries) == EXPECTED_PAPER_COUNT and not errors:
            earned = 6.0
            details = f"{len(entries)}/{EXPECTED_PAPER_COUNT} valid unique entries parsed cleanly"
        else:
            earned = round(6.0 * min(len(valid_entries), EXPECTED_PAPER_COUNT) / EXPECTED_PAPER_COUNT, 1)
            if errors:
                earned = min(earned, 4.0)
            details = (
                f"Parsed {len(entries)} entries ({len(valid_entries)} valid); "
                f"expected {EXPECTED_PAPER_COUNT}; errors={len(errors)}"
                + (f" ({errors[0]})" if errors else "")
            )
        checks.append(
            CheckResult(
                "C1.1",
                "CITEME.bib intact & parseable (50 entries)",
                cat,
                earned,
                6,
                p0=True,
                details=details,
                metrics={"parsed_entries": len(entries), "valid_entries": len(valid_entries), "errors": errors[:5]},
            )
        )

    # C1.2 LICENSE OSI-permissive (4 pts, P0)
    lic_path = repo / "LICENSE"
    if not lic_path.is_file():
        checks.append(
            CheckResult("C1.2", "LICENSE OSI-permissive (The Stack v2 gate)", cat, 0, 4, p0=True, details="Missing LICENSE file")
        )
    else:
        lic_text = lic_path.read_text(encoding="utf-8", errors="replace")
        detected: Optional[str] = None
        if re.search(r"MIT\s+License|Permission is hereby granted,\s*free of charge", lic_text, re.IGNORECASE):
            detected = "MIT"
        elif re.search(r"Apache\s+License", lic_text, re.IGNORECASE):
            detected = "Apache"
        elif re.search(r"CC0|Creative Commons Zero|Public Domain Dedication", lic_text, re.IGNORECASE):
            detected = "CC0"
        if detected:
            checks.append(
                CheckResult(
                    "C1.2",
                    "LICENSE OSI-permissive (The Stack v2 gate)",
                    cat,
                    4,
                    4,
                    p0=True,
                    details=f"Detected permissive license: {detected} ({len(lic_text)} bytes)",
                    metrics={"license_type": detected, "bytes": len(lic_text)},
                )
            )
        else:
            checks.append(
                CheckResult(
                    "C1.2",
                    "LICENSE OSI-permissive (The Stack v2 gate)",
                    cat,
                    0,
                    4,
                    p0=True,
                    details="LICENSE exists but does not match MIT / Apache / CC0 permissive text",
                )
            )

    # C1.3 CITATION.cff (4 pts)
    cff_path = repo / "CITATION.cff"
    if not cff_path.is_file():
        checks.append(
            CheckResult("C1.3", "CITATION.cff valid keys (cff-version, title, authors)", cat, 0, 4, details="Missing CITATION.cff")
        )
    else:
        cff_text = cff_path.read_text(encoding="utf-8", errors="replace")
        has_ver = bool(re.search(r"(?m)^cff-version\s*:\s*\S+", cff_text))
        has_title = bool(re.search(r"(?m)^title\s*:\s*\S+", cff_text))
        has_authors = bool(re.search(r"(?ms)^authors\s*:\s*\n\s*-\s+\S+", cff_text))
        found = [k for k, ok in [("cff-version", has_ver), ("title", has_title), ("authors", has_authors)] if ok]
        missing = [k for k, ok in [("cff-version", has_ver), ("title", has_title), ("authors", has_authors)] if not ok]
        earned = round(4.0 * len(found) / 3.0, 1)
        if len(found) == 3:
            earned = 4.0
        checks.append(
            CheckResult(
                "C1.3",
                "CITATION.cff valid keys (cff-version, title, authors)",
                cat,
                earned,
                4,
                details=f"Present: {', '.join(found) or 'none'}" + (f"; missing: {', '.join(missing)}" if missing else ""),
                metrics={"found": found, "missing": missing},
            )
        )

    # C1.4 AGENTS.md (3 pts)
    agents_path = repo / "AGENTS.md"
    if agents_path.is_file():
        atext = agents_path.read_text(encoding="utf-8", errors="replace").strip()
        if len(atext) >= 50:
            checks.append(
                CheckResult(
                    "C1.4",
                    "AGENTS.md exists & non-empty",
                    cat,
                    3,
                    3,
                    details=f"Present ({len(atext.split())} words, {len(atext)} chars)",
                    metrics={"words": len(atext.split()), "chars": len(atext)},
                )
            )
        else:
            checks.append(
                CheckResult("C1.4", "AGENTS.md exists & non-empty", cat, 1, 3, details=f"AGENTS.md too short ({len(atext)} chars)")
            )
    else:
        checks.append(CheckResult("C1.4", "AGENTS.md exists & non-empty", cat, 0, 3, details="Missing AGENTS.md"))

    # C1.5 skills/yuxuan-citations/SKILL.md (3 pts)
    skill_path = repo / "skills" / "yuxuan-citations" / "SKILL.md"
    if skill_path.is_file():
        stext = skill_path.read_text(encoding="utf-8", errors="replace").strip()
        has_fm = stext.startswith("---") and "\n---" in stext[3:]
        if len(stext) >= 50:
            checks.append(
                CheckResult(
                    "C1.5",
                    "skills/yuxuan-citations/SKILL.md exists & non-empty",
                    cat,
                    3,
                    3,
                    details=f"Present ({len(stext.split())} words, frontmatter={'yes' if has_fm else 'no'})",
                    metrics={"words": len(stext.split()), "has_frontmatter": has_fm},
                )
            )
        else:
            checks.append(
                CheckResult(
                    "C1.5",
                    "skills/yuxuan-citations/SKILL.md exists & non-empty",
                    cat,
                    1,
                    3,
                    details=f"SKILL.md too short ({len(stext)} chars)",
                )
            )
    else:
        checks.append(
            CheckResult(
                "C1.5",
                "skills/yuxuan-citations/SKILL.md exists & non-empty",
                cat,
                0,
                3,
                details="Missing skills/yuxuan-citations/SKILL.md",
            )
        )

    return checks, entries


def audit_category_2(repo: pathlib.Path, entries: List[BibEntry]) -> List[CheckResult]:
    cat = "2. LLM & Agent Native Endpoints"
    checks: List[CheckResult] = []
    expected_keys = [e.citekey for e in entries]

    # C2.1 llms.txt & llms-full.txt in root and docs/ (4 pts, P0)
    llms_files = [
        repo / "llms.txt",
        repo / "llms-full.txt",
        repo / "docs" / "llms.txt",
        repo / "docs" / "llms-full.txt",
    ]
    present_llms = [p for p in llms_files if p.is_file() and p.stat().st_size > 0]
    missing_llms = [str(p.relative_to(repo)) for p in llms_files if p not in present_llms]
    checks.append(
        CheckResult(
            "C2.1",
            "llms.txt & llms-full.txt in root and docs/",
            cat,
            float(len(present_llms)),
            4,
            p0=True,
            details=(
                f"{len(present_llms)}/4 present"
                + (f"; missing: {', '.join(missing_llms)}" if missing_llms else " (all 4 non-empty)")
            ),
            metrics={"present": [str(p.relative_to(repo)) for p in present_llms], "missing": missing_llms},
        )
    )

    # C2.2 llms.txt llmstxt.org spec structure (2 pts)
    root_llms = repo / "llms.txt"
    if root_llms.is_file() and root_llms.stat().st_size > 0:
        ltxt = root_llms.read_text(encoding="utf-8", errors="replace")
        has_h1 = bool(re.search(r"(?m)^#\s+\S+", ltxt))
        has_quote = bool(re.search(r"(?m)^>\s+\S+", ltxt))
        links_count = len(re.findall(r"\[[^\]]+\]\([^)]+\)", ltxt))
        passed_parts = int(has_h1) + int(has_quote) + int(links_count >= 3)
        earned = 2.0 if passed_parts == 3 else (1.0 if passed_parts >= 2 else 0.0)
        checks.append(
            CheckResult(
                "C2.2",
                "llms.txt conforms to llmstxt.org format",
                cat,
                earned,
                2,
                details=f"H1={has_h1}, summary_quote={has_quote}, markdown_links={links_count}",
                metrics={"has_h1": has_h1, "has_blockquote": has_quote, "links_count": links_count},
            )
        )
    else:
        checks.append(
            CheckResult("C2.2", "llms.txt conforms to llmstxt.org format", cat, 0, 2, details="Missing root llms.txt")
        )

    # C2.3 llms-full.txt contains ALL 50 citekeys (5 pts, P0)
    full_path = repo / "llms-full.txt"
    docs_full_path = repo / "docs" / "llms-full.txt"
    full_text = ""
    if full_path.is_file():
        full_text = full_path.read_text(encoding="utf-8", errors="replace")
    if not full_text or not expected_keys:
        checks.append(
            CheckResult(
                "C2.3",
                "llms-full.txt contains all 50 citekeys",
                cat,
                0,
                5,
                p0=True,
                details="Missing llms-full.txt" if not full_text else "No citekeys parsed from CITEME.bib",
            )
        )
    else:
        found_keys = [k for k in expected_keys if k in full_text]
        missing_keys = [k for k in expected_keys if k not in found_keys]
        docs_missing: List[str] = []
        if docs_full_path.is_file():
            df_text = docs_full_path.read_text(encoding="utf-8", errors="replace")
            docs_missing = [k for k in expected_keys if k not in df_text]
        if not missing_keys and not docs_missing:
            earned = 5.0
            details = f"50/{len(expected_keys)} citekeys present in root & docs/llms-full.txt"
        else:
            ratio = len(found_keys) / max(1, len(expected_keys))
            earned = round(5.0 * ratio, 1)
            if docs_missing and not missing_keys:
                earned = min(earned, 4.0)
            details = (
                f"Root: {len(found_keys)}/{len(expected_keys)}"
                + (f" (missing: {', '.join(missing_keys[:5])})" if missing_keys else "")
                + (f"; docs/llms-full.txt missing {len(docs_missing)}" if docs_missing else "")
            )
        checks.append(
            CheckResult(
                "C2.3",
                "llms-full.txt contains all 50 citekeys",
                cat,
                earned,
                5,
                p0=True,
                details=details,
                metrics={"found": len(found_keys), "missing": missing_keys[:10], "docs_missing_count": len(docs_missing)},
            )
        )

    # C2.4 llms-full.txt FineWeb/Gopher prose & symbol-to-word filter (4 pts)
    if not full_text:
        checks.append(
            CheckResult("C2.4", "llms-full.txt FineWeb/Gopher prose quality", cat, 0, 4, details="Missing llms-full.txt")
        )
    else:
        fw = analyze_fineweb_prose(full_text)
        gates = {
            "prose_words>=2000": fw["prose_word_count"] >= 2000,
            "gopher_sym<=0.10": fw["gopher_sym_ratio"] <= 0.10,
            "bib_sym<=0.22": fw["bib_sym_ratio"] <= 0.22,
            "alpha_ratio>=0.70": fw["alpha_ratio"] >= 0.70,
            "mean_word_len_ok": 3.0 <= fw["mean_word_len"] <= 12.0,
            "sentences>=30": fw["sentence_count"] >= 30,
        }
        passed = sum(gates.values())
        failed_names = [k for k, ok in gates.items() if not ok]
        earned = 4.0 if passed == len(gates) else round(4.0 * passed / len(gates), 1)
        checks.append(
            CheckResult(
                "C2.4",
                "llms-full.txt FineWeb/Gopher prose quality",
                cat,
                earned,
                4,
                details=(
                    f"prose_words={fw['prose_word_count']}, bib_sym/w={fw['bib_sym_ratio']}, "
                    f"gopher_sym/w={fw['gopher_sym_ratio']}, alpha={fw['alpha_ratio']}, "
                    f"sentences={fw['sentence_count']}"
                    + (f"; failed: {', '.join(failed_names)}" if failed_names else " (ALL GATES PASSED)")
                ),
                metrics={**fw, "gates": gates},
            )
        )

    # C2.5 README.md covers all 50 papers + FineWeb prose density (5 pts, P0)
    readme_path = repo / "README.md"
    if not readme_path.is_file():
        checks.append(
            CheckResult(
                "C2.5",
                "README.md covers all 50 papers & FineWeb prose density",
                cat,
                0,
                5,
                p0=True,
                details="Missing README.md",
            )
        )
    else:
        rtext = readme_path.read_text(encoding="utf-8", errors="replace")
        rnorm = normalize_text(rtext)
        matched_by_key = 0
        matched_by_title = 0
        missing_papers: List[str] = []
        for e in entries:
            key_hit = e.citekey in rtext
            title_hit = bool(e.title) and normalize_text(e.title) in rnorm
            if key_hit:
                matched_by_key += 1
            if title_hit:
                matched_by_title += 1
            if not (key_hit or title_hit):
                missing_papers.append(e.citekey)

        covered = len(entries) - len(missing_papers)
        cov_pts = 3.0 if (entries and not missing_papers) else round(3.0 * covered / max(1, len(entries)), 1)

        fw_r = analyze_fineweb_prose(rtext)
        r_gates = {
            "prose_words>=500": fw_r["prose_word_count"] >= 500,
            "bib_sym<=0.22": fw_r["bib_sym_ratio"] <= 0.22,
            "gopher_sym<=0.12": fw_r["gopher_sym_ratio"] <= 0.12,
            "alpha_ratio>=0.65": fw_r["alpha_ratio"] >= 0.65,
            "stop_words>=5": fw_r["stop_word_hits"] >= 5,
            "sentences>=10": fw_r["sentence_count"] >= 10,
        }
        r_passed = sum(r_gates.values())
        r_failed = [k for k, ok in r_gates.items() if not ok]
        prose_pts = 2.0 if r_passed == len(r_gates) else round(2.0 * r_passed / len(r_gates), 1)
        earned = round(cov_pts + prose_pts, 1)
        if not missing_papers and r_passed == len(r_gates) and entries:
            earned = 5.0

        checks.append(
            CheckResult(
                "C2.5",
                "README.md covers all 50 papers & FineWeb prose density",
                cat,
                earned,
                5,
                p0=True,
                details=(
                    f"Coverage: {covered}/{len(entries)} (keys={matched_by_key}, titles={matched_by_title}); "
                    f"prose_words={fw_r['prose_word_count']}, bib_sym/w={fw_r['bib_sym_ratio']}, "
                    f"sentences={fw_r['sentence_count']}"
                    + (f"; missing_papers={missing_papers[:5]}" if missing_papers else "")
                    + (f"; failed_prose={r_failed}" if r_failed else "")
                ),
                metrics={
                    "covered": covered,
                    "matched_by_key": matched_by_key,
                    "matched_by_title": matched_by_title,
                    "missing_papers": missing_papers[:10],
                    "fineweb": fw_r,
                    "prose_gates": r_gates,
                },
            )
        )

    return checks


def audit_category_3(repo: pathlib.Path, entries: List[BibEntry]) -> List[CheckResult]:
    cat = "3. Structured Machine-Readable Data"
    checks: List[CheckResult] = []
    expected_set = {e.citekey for e in entries}

    # C3.1 data/papers.json (3 pts, P0)
    json_path = repo / "data" / "papers.json"
    if not json_path.is_file():
        checks.append(
            CheckResult("C3.1", "data/papers.json valid JSON with all 50 citekeys", cat, 0, 3, p0=True, details="Missing data/papers.json")
        )
    else:
        try:
            data = json.loads(json_path.read_text(encoding="utf-8"))
            recs = extract_json_records(data)
            if recs is None:
                checks.append(
                    CheckResult("C3.1", "data/papers.json valid JSON with all 50 citekeys", cat, 0, 3, p0=True, details="JSON does not contain a list of paper records")
                )
            else:
                found_keys = {k for r in recs if (k := extract_record_citekey(r))}
                missing = sorted(expected_set - found_keys)
                if len(recs) == EXPECTED_PAPER_COUNT and not missing and expected_set:
                    earned = 3.0
                    details = f"Valid JSON with {len(recs)} records and all {len(expected_set)} citekeys"
                else:
                    earned = round(3.0 * len(found_keys & expected_set) / max(1, EXPECTED_PAPER_COUNT), 1)
                    details = f"{len(recs)} records; matched {len(found_keys & expected_set)}/{EXPECTED_PAPER_COUNT} citekeys; missing={missing[:5]}"
                checks.append(
                    CheckResult(
                        "C3.1",
                        "data/papers.json valid JSON with all 50 citekeys",
                        cat,
                        earned,
                        3,
                        p0=True,
                        details=details,
                        metrics={"record_count": len(recs), "matched_citekeys": len(found_keys & expected_set), "missing": missing[:10]},
                    )
                )
        except Exception as exc:
            checks.append(
                CheckResult("C3.1", "data/papers.json valid JSON with all 50 citekeys", cat, 0, 3, p0=True, details=f"JSON parse error: {exc}")
            )

    # C3.2 data/papers.jsonl (3 pts)
    jsonl_path = repo / "data" / "papers.jsonl"
    if not jsonl_path.is_file():
        checks.append(CheckResult("C3.2", "data/papers.jsonl valid JSONL (50 lines)", cat, 0, 3, details="Missing data/papers.jsonl"))
    else:
        lines = [ln for ln in jsonl_path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
        parsed_recs: List[Dict[str, Any]] = []
        bad_lines = 0
        for ln in lines:
            try:
                obj = json.loads(ln)
                if isinstance(obj, dict):
                    parsed_recs.append(obj)
                else:
                    bad_lines += 1
            except json.JSONDecodeError:
                bad_lines += 1
        found_keys = {k for r in parsed_recs if (k := extract_record_citekey(r))}
        missing = sorted(expected_set - found_keys)
        if len(lines) == EXPECTED_PAPER_COUNT and bad_lines == 0 and not missing and expected_set:
            earned = 3.0
            details = f"{len(lines)} valid JSONL lines covering all {len(expected_set)} citekeys"
        else:
            earned = round(3.0 * len(found_keys & expected_set) / max(1, EXPECTED_PAPER_COUNT), 1)
            if bad_lines:
                earned = min(earned, 1.5)
            details = f"lines={len(lines)}, bad_lines={bad_lines}, matched_citekeys={len(found_keys & expected_set)}/{EXPECTED_PAPER_COUNT}"
        checks.append(
            CheckResult(
                "C3.2",
                "data/papers.jsonl valid JSONL (50 lines)",
                cat,
                earned,
                3,
                details=details,
                metrics={"lines": len(lines), "bad_lines": bad_lines, "matched_citekeys": len(found_keys & expected_set)},
            )
        )

    # C3.3 data/papers.csv (2 pts)
    csv_path = repo / "data" / "papers.csv"
    if not csv_path.is_file():
        checks.append(CheckResult("C3.3", "data/papers.csv valid CSV (50 rows)", cat, 0, 2, details="Missing data/papers.csv"))
    else:
        try:
            with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
                reader = csv.DictReader(fh)
                rows = list(reader)
                fieldnames = reader.fieldnames or []
            found_keys: Set[str] = set()
            for row in rows:
                k = extract_record_citekey(row)
                if k:
                    found_keys.add(k)
                else:
                    for val in row.values():
                        if isinstance(val, str) and val.strip() in expected_set:
                            found_keys.add(val.strip())
            missing = sorted(expected_set - found_keys)
            if len(rows) == EXPECTED_PAPER_COUNT and not missing and expected_set:
                earned = 2.0
                details = f"{len(rows)} rows, {len(fieldnames)} columns, all {len(expected_set)} citekeys present"
            else:
                earned = round(2.0 * len(found_keys & expected_set) / max(1, EXPECTED_PAPER_COUNT), 1)
                details = f"rows={len(rows)}, matched_citekeys={len(found_keys & expected_set)}/{EXPECTED_PAPER_COUNT}"
            checks.append(
                CheckResult(
                    "C3.3",
                    "data/papers.csv valid CSV (50 rows)",
                    cat,
                    earned,
                    2,
                    details=details,
                    metrics={"rows": len(rows), "columns": len(fieldnames), "matched_citekeys": len(found_keys & expected_set)},
                )
            )
        except Exception as exc:
            checks.append(CheckResult("C3.3", "data/papers.csv valid CSV (50 rows)", cat, 0, 2, details=f"CSV parse error: {exc}"))

    # C3.4 data/papers.sqlite valid DB (papers=50) + FTS5 live query (4 pts, P0)
    db_path = repo / "data" / "papers.sqlite"
    if not db_path.is_file():
        checks.append(
            CheckResult("C3.4", "data/papers.sqlite (50 rows) & live FTS5 search", cat, 0, 4, p0=True, details="Missing data/papers.sqlite")
        )
    else:
        conn: Optional[sqlite3.Connection] = None
        try:
            conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            cur = conn.cursor()
            tables = {
                row[0]: (row[1] or "")
                for row in cur.execute("SELECT name, sql FROM sqlite_master WHERE type='table'").fetchall()
            }
            papers_count = 0
            if "papers" in tables:
                papers_count = int(cur.execute("SELECT COUNT(*) FROM papers").fetchone()[0])

            fts_tables = [name for name, sql in tables.items() if "fts5" in sql.lower()]
            fts_hits: Dict[str, int] = {}
            fts_table_used: Optional[str] = None
            for ft in fts_tables:
                try:
                    safe_ft = ft.replace('"', '""')
                    h_wb = int(cur.execute(f'SELECT COUNT(*) FROM "{safe_ft}" WHERE "{safe_ft}" MATCH ?', (TARGET_SEARCH_QUERY,)).fetchone()[0])
                    h_ag = int(cur.execute(f'SELECT COUNT(*) FROM "{safe_ft}" WHERE "{safe_ft}" MATCH ?', ("agent",)).fetchone()[0])
                    fts_table_used = ft
                    fts_hits = {TARGET_SEARCH_QUERY: h_wb, "agent": h_ag}
                    break
                except sqlite3.Error:
                    continue

            table_ok = papers_count == EXPECTED_PAPER_COUNT
            fts_ok = bool(fts_table_used) and fts_hits.get(TARGET_SEARCH_QUERY, 0) > 0 and fts_hits.get("agent", 0) > 0
            earned = (2.0 if table_ok else 0.0) + (2.0 if fts_ok else 0.0)
            checks.append(
                CheckResult(
                    "C3.4",
                    "data/papers.sqlite (50 rows) & live FTS5 search",
                    cat,
                    earned,
                    4,
                    p0=True,
                    details=(
                        f"papers_rows={papers_count}/{EXPECTED_PAPER_COUNT}, "
                        f"fts5_table={fts_table_used or 'NONE'}, fts_hits={fts_hits}"
                    ),
                    metrics={"papers_count": papers_count, "fts_tables": fts_tables, "fts_hits": fts_hits},
                )
            )
        except Exception as exc:
            checks.append(
                CheckResult("C3.4", "data/papers.sqlite (50 rows) & live FTS5 search", cat, 0, 4, p0=True, details=f"SQLite error: {exc}")
            )
        finally:
            if conn is not None:
                conn.close()

    # C3.5 hf_dataset/README.md (YAML frontmatter) & hf_dataset/data/train.jsonl (50 lines) (3 pts)
    hf_readme = repo / "hf_dataset" / "README.md"
    hf_train = repo / "hf_dataset" / "data" / "train.jsonl"
    fm_ok = False
    fm_detail = "missing hf_dataset/README.md"
    if hf_readme.is_file():
        hftext = hf_readme.read_text(encoding="utf-8", errors="replace")
        fm_match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", hftext, re.DOTALL)
        if fm_match and re.search(r"(?m)^[A-Za-z0-9_-]+\s*:", fm_match.group(1)):
            fm_ok = True
            fm_detail = "YAML frontmatter valid"
        else:
            fm_detail = "README.md missing valid YAML frontmatter"

    train_ok = False
    train_lines = 0
    train_bad = 0
    if hf_train.is_file():
        raw_lines = [ln for ln in hf_train.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
        train_lines = len(raw_lines)
        for ln in raw_lines:
            try:
                obj = json.loads(ln)
                if not isinstance(obj, dict):
                    train_bad += 1
            except json.JSONDecodeError:
                train_bad += 1
        train_ok = train_lines == EXPECTED_PAPER_COUNT and train_bad == 0

    earned = (1.0 if fm_ok else 0.0) + (2.0 if train_ok else 0.0)
    checks.append(
        CheckResult(
            "C3.5",
            "hf_dataset/README.md (frontmatter) & data/train.jsonl (50 lines)",
            cat,
            earned,
            3,
            details=f"README: {fm_detail}; train.jsonl: {train_lines}/{EXPECTED_PAPER_COUNT} lines (bad={train_bad})",
            metrics={"frontmatter_ok": fm_ok, "train_lines": train_lines, "train_bad": train_bad},
        )
    )

    return checks


def audit_category_4(repo: pathlib.Path, entries: List[BibEntry]) -> Tuple[List[CheckResult], Dict[str, PageAuditParser]]:
    cat = "4. Static Site, SEO, Google Scholar & JSON-LD"
    checks: List[CheckResult] = []
    parsed_pages: Dict[str, PageAuditParser] = {}
    docs_dir = repo / "docs"
    expected_set = {e.citekey for e in entries}

    # C4.1 Core static site assets (4 pts, P0)
    core_status: Dict[str, bool] = {}
    core_status[".nojekyll"] = (docs_dir / ".nojekyll").is_file()

    idx_path = docs_dir / "index.html"
    idx_ok = False
    if idx_path.is_file() and idx_path.stat().st_size > 0:
        try:
            p = PageAuditParser()
            p.feed(idx_path.read_text(encoding="utf-8", errors="replace"))
            idx_ok = p.tag_count >= 5
            parsed_pages["index.html"] = p
        except Exception:
            idx_ok = False
    core_status["index.html"] = idx_ok

    css_path = docs_dir / "style.css"
    core_status["style.css"] = css_path.is_file() and css_path.stat().st_size > 0

    docs_bib_path = docs_dir / "CITEME.bib"
    docs_bib_ok = False
    if docs_bib_path.is_file():
        db_entries, db_errs = parse_bibtex(docs_bib_path.read_text(encoding="utf-8", errors="replace"))
        docs_bib_ok = (len(db_entries) == EXPECTED_PAPER_COUNT and not db_errs)
    core_status["CITEME.bib"] = docs_bib_ok

    api_json_path = docs_dir / "api" / "v1" / "papers.json"
    api_ok = False
    if api_json_path.is_file():
        try:
            adata = json.loads(api_json_path.read_text(encoding="utf-8"))
            arecs = extract_json_records(adata)
            if arecs is not None:
                akeys = {k for r in arecs if (k := extract_record_citekey(r))}
                api_ok = len(arecs) == EXPECTED_PAPER_COUNT and (not expected_set or expected_set.issubset(akeys))
        except Exception:
            api_ok = False
    core_status["api/v1/papers.json"] = api_ok

    ok_count = sum(core_status.values())
    missing_core = [k for k, ok in core_status.items() if not ok]
    earned = 4.0 if ok_count == len(core_status) else round(4.0 * ok_count / len(core_status), 1)
    checks.append(
        CheckResult(
            "C4.1",
            "Core static assets (.nojekyll, index.html, style.css, CITEME.bib, api/v1/papers.json)",
            cat,
            earned,
            4,
            p0=True,
            details=f"{ok_count}/{len(core_status)} valid" + (f"; failing: {', '.join(missing_core)}" if missing_core else ""),
            metrics=core_status,
        )
    )

    # C4.2 docs/robots.txt (4 pts, P0)
    robots_path = docs_dir / "robots.txt"
    if not robots_path.is_file():
        checks.append(
            CheckResult("C4.2", "docs/robots.txt allows 6 AI crawlers + Sitemap", cat, 0, 4, p0=True, details="Missing docs/robots.txt")
        )
    else:
        r_rules, r_sitemaps = parse_robots_txt(robots_path.read_text(encoding="utf-8", errors="replace"))
        allowed_bots = [b for b in REQUIRED_AI_BOTS if is_bot_explicitly_allowed(r_rules, b)]
        missing_bots = [b for b in REQUIRED_AI_BOTS if b not in allowed_bots]
        has_sitemap = any(s.lower().startswith(("http://", "https://")) and "sitemap" in s.lower() for s in r_sitemaps)
        bot_pts = 3.0 * len(allowed_bots) / len(REQUIRED_AI_BOTS)
        sm_pts = 1.0 if has_sitemap else 0.0
        earned = 4.0 if (not missing_bots and has_sitemap) else round(bot_pts + sm_pts, 1)
        checks.append(
            CheckResult(
                "C4.2",
                "docs/robots.txt allows 6 AI crawlers + Sitemap",
                cat,
                earned,
                4,
                p0=True,
                details=(
                    f"AI bots allowed: {len(allowed_bots)}/{len(REQUIRED_AI_BOTS)}"
                    + (f" (missing/blocked: {', '.join(missing_bots)})" if missing_bots else "")
                    + f"; Sitemap={'yes' if has_sitemap else 'NO'}"
                ),
                metrics={"allowed_bots": allowed_bots, "missing_bots": missing_bots, "sitemaps": r_sitemaps},
            )
        )

    # C4.3 docs/sitemap.xml (4 pts)
    sitemap_path = docs_dir / "sitemap.xml"
    if not sitemap_path.is_file():
        checks.append(CheckResult("C4.3", "docs/sitemap.xml valid XML (index + 50 papers)", cat, 0, 4, details="Missing docs/sitemap.xml"))
    else:
        try:
            root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
            locs = [
                (el.text or "").strip()
                for el in root.iter()
                if el.tag.split("}")[-1] == "loc" and (el.text or "").strip()
            ]
            has_index = any(
                (loc.rstrip("/").endswith("/citation") or loc.endswith("/index.html") or loc.endswith("/"))
                and "/papers/" not in loc
                for loc in locs
            )
            found_paper_locs = [
                e.citekey for e in entries if any(loc.endswith(f"/papers/{e.citekey}.html") for loc in locs)
            ]
            missing_paper_locs = [e.citekey for e in entries if e.citekey not in found_paper_locs]
            if has_index and not missing_paper_locs and entries:
                earned = 4.0
            else:
                earned = round((1.0 if has_index else 0.0) + 3.0 * len(found_paper_locs) / max(1, EXPECTED_PAPER_COUNT), 1)
            checks.append(
                CheckResult(
                    "C4.3",
                    "docs/sitemap.xml valid XML (index + 50 papers)",
                    cat,
                    earned,
                    4,
                    details=(
                        f"{len(locs)} <loc> URLs; index={'yes' if has_index else 'NO'}; "
                        f"papers={len(found_paper_locs)}/{EXPECTED_PAPER_COUNT}"
                        + (f" (missing: {', '.join(missing_paper_locs[:5])})" if missing_paper_locs else "")
                    ),
                    metrics={"total_locs": len(locs), "has_index": has_index, "papers_in_sitemap": len(found_paper_locs)},
                )
            )
        except Exception as exc:
            checks.append(CheckResult("C4.3", "docs/sitemap.xml valid XML (index + 50 papers)", cat, 0, 4, details=f"XML parse error: {exc}"))

    # C4.4 docs/feed.xml valid Atom XML with 50 <entry> nodes (3 pts)
    feed_path = docs_dir / "feed.xml"
    if not feed_path.is_file():
        checks.append(CheckResult("C4.4", "docs/feed.xml valid Atom XML (50 entries)", cat, 0, 3, details="Missing docs/feed.xml"))
    else:
        try:
            root = ET.fromstring(feed_path.read_text(encoding="utf-8"))
            is_atom = root.tag.split("}")[-1] == "feed"
            entry_nodes = [el for el in root if el.tag.split("}")[-1] == "entry"]
            valid_entry_nodes = 0
            for en in entry_nodes:
                tags = {child.tag.split("}")[-1] for child in en}
                if "title" in tags and ("id" in tags or "link" in tags):
                    valid_entry_nodes += 1
            if is_atom and valid_entry_nodes == EXPECTED_PAPER_COUNT:
                earned = 3.0
            else:
                earned = round((0.5 if is_atom else 0.0) + 2.5 * min(valid_entry_nodes, EXPECTED_PAPER_COUNT) / EXPECTED_PAPER_COUNT, 1)
            checks.append(
                CheckResult(
                    "C4.4",
                    "docs/feed.xml valid Atom XML (50 entries)",
                    cat,
                    earned,
                    3,
                    details=f"root=<{root.tag.split('}')[-1]}>, entries={len(entry_nodes)} (valid={valid_entry_nodes}/{EXPECTED_PAPER_COUNT})",
                    metrics={"is_atom": is_atom, "entry_count": len(entry_nodes), "valid_entries": valid_entry_nodes},
                )
            )
        except Exception as exc:
            checks.append(CheckResult("C4.4", "docs/feed.xml valid Atom XML (50 entries)", cat, 0, 3, details=f"XML parse error: {exc}"))

    # C4.5 All 50 docs/papers/<citekey>.html (10 pts, P0)
    if not entries:
        checks.append(
            CheckResult(
                "C4.5",
                "All 50 docs/papers/<citekey>.html (JSON-LD, Scholar meta, canonical, JS-free BibTeX)",
                cat,
                0,
                10,
                p0=True,
                details="No BibTeX entries available to audit paper pages",
            )
        )
    else:
        exist_ok = 0
        jsonld_ok = 0
        scholar_ok = 0
        canonical_ok = 0
        jsfree_ok = 0
        failures: Dict[str, List[str]] = {
            "missing_or_unparseable": [],
            "jsonld": [],
            "scholar_meta": [],
            "canonical": [],
            "jsfree_title_or_bib": [],
        }

        for e in entries:
            ppath = docs_dir / "papers" / f"{e.citekey}.html"
            if not ppath.is_file() or ppath.stat().st_size == 0:
                failures["missing_or_unparseable"].append(e.citekey)
                continue
            try:
                parser = PageAuditParser()
                parser.feed(ppath.read_text(encoding="utf-8", errors="replace"))
            except Exception:
                failures["missing_or_unparseable"].append(e.citekey)
                continue

            if parser.tag_count < 5:
                failures["missing_or_unparseable"].append(e.citekey)
                continue
            exist_ok += 1
            parsed_pages[f"papers/{e.citekey}.html"] = parser

            # 1) Valid JSON-LD with @type: ScholarlyArticle
            page_jsonld_ok = False
            for raw_ld in parser.json_ld_blocks:
                try:
                    ld_obj = json.loads(raw_ld)
                    if has_scholarly_article_type(ld_obj):
                        page_jsonld_ok = True
                        break
                except json.JSONDecodeError:
                    continue
            if page_jsonld_ok:
                jsonld_ok += 1
            else:
                failures["jsonld"].append(e.citekey)

            # 2) Google Scholar citation_title & citation_author
            has_ctitle = any(name == "citation_title" and bool(val) for name, val in parser.meta_tags)
            has_cauthor = any(name == "citation_author" and bool(val) for name, val in parser.meta_tags)
            if has_ctitle and has_cauthor:
                scholar_ok += 1
            else:
                failures["scholar_meta"].append(e.citekey)

            # 3) Canonical link
            if parser.canonical_hrefs:
                canonical_ok += 1
            else:
                failures["canonical"].append(e.citekey)

            # 4) JS-free title & BibTeX rendered in static HTML
            vis = parser.visible_text
            vis_norm = normalize_text(vis)
            title_rendered = bool(e.title) and normalize_text(e.title) in vis_norm
            bib_rendered = bool(
                re.search(rf"@\w+\s*\{{\s*{re.escape(e.citekey)}\s*,", vis, re.IGNORECASE)
            )
            if title_rendered and bib_rendered:
                jsfree_ok += 1
            else:
                failures["jsfree_title_or_bib"].append(e.citekey)

        total_n = len(entries)
        earned = (
            2.0 * exist_ok / total_n
            + 2.0 * jsonld_ok / total_n
            + 2.0 * scholar_ok / total_n
            + 2.0 * canonical_ok / total_n
            + 2.0 * jsfree_ok / total_n
        )
        if all(x == total_n for x in (exist_ok, jsonld_ok, scholar_ok, canonical_ok, jsfree_ok)):
            earned = 10.0
        else:
            earned = round(earned, 1)

        fail_summary = "; ".join(
            f"{k}={len(v)} ({', '.join(v[:3])})" for k, v in failures.items() if v
        )
        checks.append(
            CheckResult(
                "C4.5",
                "All 50 docs/papers/<citekey>.html (JSON-LD, Scholar meta, canonical, JS-free BibTeX)",
                cat,
                earned,
                10,
                p0=True,
                details=(
                    f"exist={exist_ok}/{total_n}, jsonld={jsonld_ok}/{total_n}, "
                    f"scholar_meta={scholar_ok}/{total_n}, canonical={canonical_ok}/{total_n}, "
                    f"jsfree_title+bib={jsfree_ok}/{total_n}"
                    + (f" | issues: {fail_summary}" if fail_summary else "")
                ),
                metrics={
                    "exist": exist_ok,
                    "jsonld_scholarly_article": jsonld_ok,
                    "scholar_meta": scholar_ok,
                    "canonical": canonical_ok,
                    "jsfree_title_and_bibtex": jsfree_ok,
                    "failures": {k: v[:10] for k, v in failures.items() if v},
                },
            )
        )

    return checks, parsed_pages


def _resolve_docs_link(docs_dir: pathlib.Path, source_rel: str, href: str) -> Optional[pathlib.Path]:
    """Resolve a relative or site-root link inside docs/ to a local path. Returns None for external links."""
    href = href.strip()
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return None
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", href) or href.startswith("//"):
        return None

    parsed = urllib.parse.urlsplit(href)
    rel_path = urllib.parse.unquote(parsed.path)
    if not rel_path:
        return None

    if rel_path.startswith("/"):
        # Handle GitHub Pages project subpath /citation/...
        stripped = rel_path.lstrip("/")
        if stripped.startswith("citation/"):
            stripped = stripped[len("citation/") :]
        elif stripped == "citation":
            stripped = ""
        target = (docs_dir / stripped).resolve()
    else:
        source_dir = (docs_dir / source_rel).parent
        target = (source_dir / rel_path).resolve()

    if target.is_dir():
        return target / "index.html"
    return target


def _extract_md_links(text: str) -> List[str]:
    """Extract markdown [text](target) and HTML href targets outside fenced code blocks."""
    no_code = re.sub(r"(?ms)^[ \t]*(?:```+|~~~+).*?^[ \t]*(?:```+|~~~+)[ \t]*$", "", text)
    targets: List[str] = []
    for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", no_code):
        targets.append(m.group(1).strip("<>"))
    for m in re.finditer(r'href\s*=\s*["\']([^"\']+)["\']', no_code, re.IGNORECASE):
        targets.append(m.group(1).strip())
    return targets


def audit_category_5(repo: pathlib.Path, parsed_pages: Dict[str, PageAuditParser]) -> List[CheckResult]:
    cat = "5. Internal Link & Consistency Audit"
    checks: List[CheckResult] = []
    docs_dir = repo / "docs"

    # C5.1 Zero broken relative links in docs/index.html and paper pages (4 pts)
    if "index.html" not in parsed_pages:
        checks.append(
            CheckResult(
                "C5.1",
                "Zero broken relative links in docs/index.html & paper pages",
                cat,
                0,
                4,
                details="docs/index.html not available for link audit",
            )
        )
    else:
        checked_links = 0
        broken_links: List[str] = []
        pages_audited = 0
        for rel_page, parser in parsed_pages.items():
            pages_audited += 1
            for _tag, _attr, val in parser.links:
                target = _resolve_docs_link(docs_dir, rel_page, val)
                if target is None:
                    continue
                checked_links += 1
                if not target.exists():
                    broken_links.append(f"{rel_page} -> {val}")

        if checked_links == 0:
            earned = 0.0
            details = f"Audited {pages_audited} pages but found 0 relative links"
        elif not broken_links:
            earned = 4.0
            details = f"0 broken links across {checked_links} relative links in {pages_audited} HTML pages"
        else:
            ratio = max(0.0, 1.0 - len(broken_links) / max(1, checked_links))
            earned = round(4.0 * ratio * 0.75, 1)  # Penalize any broken link clearly
            details = (
                f"{len(broken_links)} broken of {checked_links} relative links across {pages_audited} pages "
                f"(examples: {', '.join(broken_links[:5])})"
            )
        checks.append(
            CheckResult(
                "C5.1",
                "Zero broken relative links in docs/index.html & paper pages",
                cat,
                earned,
                4,
                details=details,
                metrics={"pages_audited": pages_audited, "checked_links": checked_links, "broken_links": broken_links[:20]},
            )
        )

    # C5.2 Every topic / local file referenced in README.md & llms.txt exists (3 pts)
    ref_sources = [repo / "README.md", repo / "llms.txt"]
    existing_sources = [p for p in ref_sources if p.is_file()]
    if not existing_sources:
        checks.append(
            CheckResult(
                "C5.2",
                "Every topic & local file referenced in README.md / llms.txt exists",
                cat,
                0,
                3,
                details="Neither README.md nor llms.txt exists",
            )
        )
    else:
        checked_refs: List[str] = []
        broken_refs: List[str] = []
        topic_refs_found = 0

        for src in existing_sources:
            text = src.read_text(encoding="utf-8", errors="replace")
            for raw_target in _extract_md_links(text):
                if not raw_target or raw_target.startswith(("#", "mailto:", "tel:")):
                    continue

                # Check local relative links
                if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", raw_target):
                    rel_clean = urllib.parse.unquote(urllib.parse.urlsplit(raw_target).path)
                    if not rel_clean:
                        continue
                    candidate = (src.parent / rel_clean).resolve()
                    checked_refs.append(f"{src.name} -> {rel_clean}")
                    if "topic" in rel_clean.lower():
                        topic_refs_found += 1
                    if not candidate.exists():
                        broken_refs.append(f"{src.name} -> {rel_clean}")
                    continue

                # Also verify topic links inside full GitHub / GitHub Pages URLs for this repo
                gh_blob = re.match(
                    r"^https?://(?:github\.com/reacher-z/citation/(?:blob|tree)/[^/]+|raw\.githubusercontent\.com/reacher-z/citation/[^/]+)/(.+)$",
                    raw_target,
                )
                gh_pages = re.match(r"^https?://reacher-z\.github\.io/citation/(.+)$", raw_target)
                subpath: Optional[str] = None
                is_pages = False
                if gh_blob:
                    subpath = urllib.parse.unquote(urllib.parse.urlsplit(gh_blob.group(1)).path).strip("/")
                elif gh_pages:
                    subpath = urllib.parse.unquote(urllib.parse.urlsplit(gh_pages.group(1)).path).strip("/")
                    is_pages = True

                if subpath and ("topic" in subpath.lower() or subpath.endswith((".md", ".bib", ".json", ".jsonl", ".csv", ".txt", ".xml", ".html"))):
                    if "topic" in subpath.lower():
                        topic_refs_found += 1
                    checked_refs.append(f"{src.name} -> {subpath}")
                    if is_pages:
                        exists = (docs_dir / subpath).exists() or (repo / subpath).exists()
                    else:
                        exists = (repo / subpath).exists()
                    if not exists:
                        broken_refs.append(f"{src.name} -> {raw_target}")

        if not checked_refs:
            earned = 1.0
            details = "No local or topic file references found in README.md / llms.txt"
        elif not broken_refs:
            earned = 3.0
            details = f"All {len(checked_refs)} referenced local/repo files exist (topic_refs={topic_refs_found})"
        else:
            ratio = max(0.0, 1.0 - len(broken_refs) / max(1, len(checked_refs)))
            earned = round(3.0 * ratio * 0.6, 1)
            details = (
                f"{len(broken_refs)}/{len(checked_refs)} broken references "
                f"(examples: {', '.join(broken_refs[:5])})"
            )
        checks.append(
            CheckResult(
                "C5.2",
                "Every topic & local file referenced in README.md / llms.txt exists",
                cat,
                earned,
                3,
                details=details,
                metrics={"checked_refs": len(checked_refs), "topic_refs": topic_refs_found, "broken_refs": broken_refs[:15]},
            )
        )

    # C5.3 .github/workflows/build-and-publish.yml (3 pts)
    wf_path = repo / ".github" / "workflows" / "build-and-publish.yml"
    if not wf_path.is_file():
        checks.append(
            CheckResult(
                "C5.3",
                ".github/workflows/build-and-publish.yml exists",
                cat,
                0,
                3,
                details="Missing .github/workflows/build-and-publish.yml",
            )
        )
    else:
        wftext = wf_path.read_text(encoding="utf-8", errors="replace")
        has_on = bool(re.search(r"(?m)^on\s*:", wftext))
        has_jobs = bool(re.search(r"(?m)^jobs\s*:", wftext))
        has_steps = bool(re.search(r"(?m)^\s+steps\s*:", wftext))
        if has_on and has_jobs and has_steps:
            earned = 3.0
            details = f"Present & valid workflow structure ({len(wftext.splitlines())} lines)"
        else:
            earned = 1.5
            details = f"Exists but incomplete workflow keys (on={has_on}, jobs={has_jobs}, steps={has_steps})"
        checks.append(
            CheckResult(
                "C5.3",
                ".github/workflows/build-and-publish.yml exists",
                cat,
                earned,
                3,
                details=details,
                metrics={"has_on": has_on, "has_jobs": has_jobs, "has_steps": has_steps},
            )
        )

    return checks


def _run_mcp_session(repo: pathlib.Path, framing: str) -> Dict[str, Any]:
    """Spawn python3 -m mcp_server.server and execute initialize, tools/list, tools/call, resources/list."""
    result: Dict[str, Any] = {
        "framing": framing,
        "initialize": None,
        "tools_list": None,
        "search_papers": None,
        "get_bibtex": None,
        "resources_list": None,
        "stderr": "",
        "error": None,
    }
    client = StdioMCPClient([sys.executable, "-m", "mcp_server.server"], cwd=repo, framing=framing)
    try:
        client.start()
        init_resp = client.request(
            1,
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "verify_discoverability", "version": "1.0.0"},
            },
            timeout=4.0,
        )
        result["initialize"] = init_resp
        if init_resp is None:
            return result

        client.notify("notifications/initialized")

        tools_resp = client.request(2, "tools/list", {}, timeout=4.0)
        result["tools_list"] = tools_resp

        # Inspect inputSchema dynamically while defaulting to canonical argument names
        search_arg_name = "query"
        bib_arg_name = "citekeys"
        bib_expects_str = False
        if isinstance(tools_resp, dict) and isinstance(tools_resp.get("result"), dict):
            for tool in tools_resp["result"].get("tools", []):
                if not isinstance(tool, dict):
                    continue
                tname = tool.get("name")
                props = (tool.get("inputSchema") or {}).get("properties") or {}
                if tname == "search_papers" and isinstance(props, dict) and "query" not in props:
                    for cand in ("q", "keyword", "term", "search"):
                        if cand in props:
                            search_arg_name = cand
                            break
                if tname == "get_bibtex" and isinstance(props, dict):
                    if "citekeys" in props:
                        bib_arg_name = "citekeys"
                        bib_expects_str = props["citekeys"].get("type") == "string"
                    else:
                        for cand in ("keys", "ids", "citekey", "key"):
                            if cand in props:
                                bib_arg_name = cand
                                bib_expects_str = props[cand].get("type") == "string"
                                break

        search_resp = client.request(
            3,
            "tools/call",
            {"name": "search_papers", "arguments": {search_arg_name: TARGET_SEARCH_QUERY}},
            timeout=5.0,
        )
        result["search_papers"] = search_resp

        bib_val: Any = TARGET_CITEKEY if bib_expects_str else [TARGET_CITEKEY]
        bib_resp = client.request(
            4,
            "tools/call",
            {"name": "get_bibtex", "arguments": {bib_arg_name: bib_val}},
            timeout=5.0,
        )
        result["get_bibtex"] = bib_resp

        res_resp = client.request(5, "resources/list", {}, timeout=4.0)
        result["resources_list"] = res_resp
    except Exception as exc:
        result["error"] = str(exc)
    finally:
        result["stderr"] = client.close()

    return result


def audit_category_6(repo: pathlib.Path) -> List[CheckResult]:
    cat = "6. Live MCP Server & CLI Smoke Test"
    checks: List[CheckResult] = []
    mcp_dir = repo / "mcp_server"

    if not mcp_dir.is_dir():
        checks.append(CheckResult("C6.1", "MCP stdio initialize, tools/list & resources/list", cat, 0, 3, p0=True, details="Missing mcp_server/ package"))
        checks.append(CheckResult("C6.2", 'MCP tools/call search_papers("WebsiteBench")', cat, 0, 2, details="Missing mcp_server/ package"))
        checks.append(CheckResult("C6.3", 'MCP tools/call get_bibtex(["zhang2026websitebench"])', cat, 0, 3, p0=True, details="Missing mcp_server/ package"))
        checks.append(CheckResult("C6.4", "CLI smoke test (python3 -m mcp_server.cli stats)", cat, 0, 2, details="Missing mcp_server/ package"))
        return checks

    # Try official MCP newline-delimited JSON-RPC first; fallback to Content-Length framing if needed
    session = _run_mcp_session(repo, framing="newline")
    if session["initialize"] is None:
        fallback = _run_mcp_session(repo, framing="content-length")
        if fallback["initialize"] is not None:
            session = fallback

    # C6.1 initialize + tools/list + resources/list (3 pts, P0)
    init_resp = session["initialize"]
    tools_resp = session["tools_list"]
    res_resp = session["resources_list"]

    init_ok = isinstance(init_resp, dict) and "result" in init_resp and "error" not in init_resp
    tool_names: List[str] = []
    if isinstance(tools_resp, dict) and isinstance(tools_resp.get("result"), dict):
        tool_names = [t.get("name", "") for t in tools_resp["result"].get("tools", []) if isinstance(t, dict)]
    tools_ok = "search_papers" in tool_names and "get_bibtex" in tool_names
    res_list: List[Any] = []
    res_ok = False
    if isinstance(res_resp, dict) and isinstance(res_resp.get("result"), dict) and isinstance(res_resp["result"].get("resources"), list):
        res_list = res_resp["result"]["resources"]
        res_ok = True

    earned_c61 = float(int(init_ok) + int(tools_ok) + int(res_ok))
    checks.append(
        CheckResult(
            "C6.1",
            "MCP stdio initialize, tools/list & resources/list",
            cat,
            earned_c61,
            3,
            p0=True,
            details=(
                f"framing={session['framing']}, init={'ok' if init_ok else 'FAIL'}, "
                f"tools={tool_names}, resources={len(res_list)}"
                + (f", err={session['error']}" if session["error"] else "")
                + (f", stderr={session['stderr'][:120]!r}" if (not init_ok and session["stderr"]) else "")
            ),
            metrics={"framing": session["framing"], "init_ok": init_ok, "tools": tool_names, "resources_count": len(res_list)},
        )
    )

    # C6.2 tools/call search_papers("WebsiteBench") (2 pts)
    search_resp = session["search_papers"]
    search_ok = False
    search_preview = ""
    if isinstance(search_resp, dict) and "result" in search_resp and "error" not in search_resp:
        is_err = isinstance(search_resp["result"], dict) and bool(search_resp["result"].get("isError"))
        txt = extract_mcp_result_text(search_resp)
        search_preview = txt[:140].replace("\n", " ")
        search_ok = (not is_err) and (TARGET_CITEKEY in txt or TARGET_SEARCH_QUERY.lower() in txt.lower())
    checks.append(
        CheckResult(
            "C6.2",
            'MCP tools/call search_papers("WebsiteBench")',
            cat,
            2.0 if search_ok else 0.0,
            2,
            details=(
                f"Returned WebsiteBench hit ({search_preview!r})"
                if search_ok
                else f"Missing/invalid search_papers response: {search_resp!r}"[:180]
            ),
        )
    )

    # C6.3 tools/call get_bibtex(["zhang2026websitebench"]) (3 pts, P0)
    bib_resp = session["get_bibtex"]
    bib_ok = False
    bib_checks: Dict[str, bool] = {}
    if isinstance(bib_resp, dict) and "result" in bib_resp and "error" not in bib_resp:
        is_err = isinstance(bib_resp["result"], dict) and bool(bib_resp["result"].get("isError"))
        txt = extract_mcp_result_text(bib_resp)
        bib_checks = {
            "not_isError": not is_err,
            "has_header": f"@article{{{TARGET_CITEKEY}" in txt,
            "has_title": TARGET_TITLE_SUBSTRING.lower() in txt.lower(),
            "has_arxiv": TARGET_ARXIV_ID in txt,
        }
        bib_ok = all(bib_checks.values())
    checks.append(
        CheckResult(
            "C6.3",
            'MCP tools/call get_bibtex(["zhang2026websitebench"])',
            cat,
            3.0 if bib_ok else 0.0,
            3,
            p0=True,
            details=(
                f"Accurate BibTeX returned for {TARGET_CITEKEY} ({TARGET_ARXIV_ID})"
                if bib_ok
                else f"Invalid get_bibtex result; checks={bib_checks}, raw={str(bib_resp)[:160]}"
            ),
            metrics=bib_checks,
        )
    )

    # C6.4 python3 -m mcp_server.cli stats (2 pts)
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "mcp_server.cli", "stats"],
            cwd=str(repo),
            capture_output=True,
            text=True,
            timeout=15,
        )
        stdout_clean = proc.stdout.strip()
        cli_ok = proc.returncode == 0 and len(stdout_clean) > 0
        checks.append(
            CheckResult(
                "C6.4",
                "CLI smoke test (python3 -m mcp_server.cli stats)",
                cat,
                2.0 if cli_ok else 0.0,
                2,
                details=(
                    f"exit=0, stdout={stdout_clean.splitlines()[0][:100]!r} ({len(stdout_clean)} chars)"
                    if cli_ok
                    else f"exit={proc.returncode}, stderr={proc.stderr.strip()[:160]!r}"
                ),
                metrics={"returncode": proc.returncode, "stdout_chars": len(stdout_clean)},
            )
        )
    except Exception as exc:
        checks.append(
            CheckResult("C6.4", "CLI smoke test (python3 -m mcp_server.cli stats)", cat, 0, 2, details=f"CLI execution error: {exc}")
        )

    return checks


# ---------------------------------------------------------------------------
# Scorecard Assembly & Reporting
# ---------------------------------------------------------------------------


def compute_grade(score: float) -> str:
    if score >= 95:
        return "A+"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def run_audit(repo: pathlib.Path) -> Dict[str, Any]:
    c1, entries = audit_category_1(repo)
    c2 = audit_category_2(repo, entries)
    c3 = audit_category_3(repo, entries)
    c4, parsed_pages = audit_category_4(repo, entries)
    c5 = audit_category_5(repo, parsed_pages)
    c6 = audit_category_6(repo)

    all_categories = [
        ("1. Corpus & Licensing Gates", c1),
        ("2. LLM & Agent Native Endpoints", c2),
        ("3. Structured Machine-Readable Data", c3),
        ("4. Static Site, SEO, Google Scholar & JSON-LD", c4),
        ("5. Internal Link & Consistency Audit", c5),
        ("6. Live MCP Server & CLI Smoke Test", c6),
    ]

    category_reports: List[Dict[str, Any]] = []
    all_checks: List[CheckResult] = []
    for cat_name, checks in all_categories:
        all_checks.extend(checks)
        earned = round(sum(ch.earned for ch in checks), 2)
        max_pts = round(sum(ch.max_points for ch in checks), 2)
        category_reports.append(
            {
                "name": cat_name,
                "earned": earned,
                "max_points": max_pts,
                "checks": [ch.to_dict() for ch in checks],
            }
        )

    total_score = round(sum(ch.earned for ch in all_checks), 2)
    max_score = round(sum(ch.max_points for ch in all_checks), 2)
    p0_failed = [ch.check_id for ch in all_checks if ch.p0_failed]
    strict_passed = total_score >= 90.0 and len(p0_failed) == 0

    return {
        "tool": "verify_discoverability",
        "repo_root": str(repo.resolve()),
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "expected_papers": EXPECTED_PAPER_COUNT,
        "parsed_papers": len(entries),
        "total_score": total_score,
        "max_score": max_score,
        "grade": compute_grade(total_score),
        "p0_failed": p0_failed,
        "strict_passed": strict_passed,
        "categories": category_reports,
    }


def print_human_report(report: Dict[str, Any], strict: bool) -> None:
    line = "=" * 78
    print(line)
    print("  AI DISCOVERABILITY & AGENT-READABILITY SCORECARD")
    print(line)
    print(f"  Repository : {report['repo_root']}")
    print(f"  Timestamp  : {report['timestamp_utc']}")
    print(f"  Corpus     : {report['parsed_papers']}/{report['expected_papers']} BibTeX entries")
    print(line)

    for cat in report["categories"]:
        print(f"\n[{cat['name']}]  {cat['earned']:g} / {cat['max_points']:g} pts")
        print("-" * 78)
        for ch in cat["checks"]:
            p0_tag = "[P0]" if ch["p0"] else "    "
            status_tag = f"[{ch['status']:<4}]"
            score_str = f"{ch['earned']:g}/{ch['max_points']:g}"
            print(f"  {status_tag} {p0_tag} {ch['id']} {ch['name']} ({score_str})")
            if ch["details"]:
                print(f"               -> {ch['details']}")

    print("\n" + line)
    print(
        f"  TOTAL SCORE : {report['total_score']:g} / {report['max_score']:g}  "
        f"(Grade: {report['grade']})"
    )
    if report["p0_failed"]:
        print(f"  P0 GATES    : FAIL ({len(report['p0_failed'])} failed: {', '.join(report['p0_failed'])})")
    else:
        print("  P0 GATES    : PASS (0 failures)")
    if strict:
        gate = "PASS" if report["strict_passed"] else "FAIL (requires score >= 90 and 0 P0 failures)"
        print(f"  STRICT MODE : {gate}")
    print(line)


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    default_root = pathlib.Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(
        description="Run the 100-point AI Discoverability & Agent-Readability verification suite."
    )
    ap.add_argument(
        "--root",
        type=pathlib.Path,
        default=default_root,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    ap.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON scorecard to stdout (for CI).",
    )
    ap.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if score < 90 or any P0 check fails.",
    )
    return ap.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    report = run_audit(args.root.resolve())

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print_human_report(report, strict=args.strict)

    if args.strict and not report["strict_passed"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
