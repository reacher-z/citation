#!/usr/bin/env python3
"""Static web portal, SEO, Google Scholar, Atom feed & JSON-LD generator.

Generates the GitHub Pages static site under ``docs/`` using Python 3 standard
library only. Reads ``data/papers.json`` when present, falling back to
``data/raw_metadata.json`` for standalone builds.

Usage:
    python3 scripts/build_site.py
    python3 scripts/build_site.py --base-url https://reacher-z.github.io/citation
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import shutil
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

if __package__:
    from .openapi_catalog import write_openapi_catalog
    from .research_archive import build_research_archive
    from .skill_discovery import write_skill_discovery
    from .public_links import live_record
else:
    from openapi_catalog import write_openapi_catalog
    from research_archive import build_research_archive
    from skill_discovery import write_skill_discovery
    from public_links import live_record

SITE_URL = "https://yuxuan.world/citation"
REPO_URL = "https://github.com/reacher-z/citation"
HF_DATASET = "https://huggingface.co/datasets/AgPerry/agentic-ai-citations"
DATA_LICENSE = "https://creativecommons.org/publicdomain/zero/1.0/"
REMOTE_MCP = "https://agperry-citation-mcp.hf.space/mcp"
MCP_APP = "https://huggingface.co/spaces/AgPerry/citation-mcp"
WEBSUB_HUB = "https://pubsubhubbub.appspot.com/"
UBC = {"@type": "Organization", "@id": "https://ror.org/03rmrcq20", "name": "University of British Columbia"}
DISTRIBUTIONS = (
    ("CITEME.bib", "Original BibTeX", "application/x-bibtex"),
    ("cleaned.bib", "Enriched BibTeX", "application/x-bibtex"),
    ("api/v1/papers.json", "Paper metadata", "application/json"),
    ("papers.jsonl", "One paper per line", "application/x-ndjson"),
    ("exports/papers.csv", "CSV table", "text/csv"),
    ("exports/papers.csl.json", "CSL-JSON", "application/vnd.citationstyles.csl+json"),
    ("exports/papers.ris", "RIS", "application/x-research-info-systems"),
    ("exports/papers.yaml", "YAML", "application/yaml"),
    ("papers.sqlite", "SQLite full-text index", "application/vnd.sqlite3"),
    ("exports/papers.ttl", "RDF bibliography", "text/turtle"),
    ("citation-ro-crate.zip", "RO-Crate research archive", "application/zip"),
    ("llms-full.txt", "Single-file Markdown catalog", "text/plain"),
)


AUTHOR_PROFILE = {
    "name": "Yuxuan Zhang",
    "job_title": "Frontier Lab Research Scientist",
    "alternate_name": ["reacher-z", "Reacher Zhang", "Julian Zhang"],
    "handle": "@ReacherZhang",
    "url": "https://yuxuan.world",
    "orcid": "https://orcid.org/0009-0001-6983-5044",
    "github": "https://github.com/reacher-z",
    "twitter": "https://x.com/ReacherZhang",
    "huggingface": "https://huggingface.co/AgPerry",
    "same_as": [
        "https://orcid.org/0009-0001-6983-5044",
        "https://scholar.google.com/citations?user=CTY_8xgAAAAJ",
        "https://www.semanticscholar.org/author/Yuxuan-Zhang/2191206519",
        "https://huggingface.co/AgPerry",
        "https://github.com/reacher-z",
        "https://yuxuan.world",
        "https://x.com/ReacherZhang",
        "https://www.cs.ubc.ca/~reacher/",
        "https://reacher-z.github.io/",
    ],
}

INDEXNOW_KEY = "8f4c2e9a7b1d406e93a5c8f2b6d1e4a7"

AI_AND_SEARCH_BOTS = [
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "Claude-Web",
    "anthropic-ai",
    "Google-Extended",
    "Googlebot",
    "PerplexityBot",
    "CCBot",
    "Applebot-Extended",
    "Meta-ExternalAgent",
    "Bytespider",
    "Amazonbot",
    "Cohere-ai",
    "YouBot",
    "DuckAssistBot",
    "Diffbot",
]

ARXIV_CATEGORY_LABELS = {
    "cs.AI": "Artificial Intelligence",
    "cs.CL": "Computation and Language",
    "cs.CV": "Computer Vision",
    "cs.HC": "Human-Computer Interaction",
    "cs.IR": "Information Retrieval",
    "cs.LG": "Machine Learning",
    "cs.MA": "Multiagent Systems",
    "cs.SE": "Software Engineering",
}

FALLBACK_TOPICS: list[dict[str, str]] = [
    {
        "slug": "self-evolving-agents",
        "name": "Self-Evolving Agents & Harnesses",
        "description": (
            "Recursive self-improvement, agent harness design, experience synthesis, "
            "evolving memory states, tool-space optimization, and autonomous agent post-training."
        ),
    },
    {
        "slug": "web-computer-use-agents",
        "name": "Web, GUI & Real-World Agents",
        "description": (
            "Benchmarks, interactive environments, and workspaces for browser exploration, "
            "GUI navigation, computer-use workflows, scientific discovery, and embodied AI."
        ),
    },
    {
        "slug": "multimodal-generation-evaluation",
        "name": "Multimodal Generation, Rewards & Visual Evaluation",
        "description": (
            "Visual synthesis benchmarks, self-evolving reward calibration, structured feedback, "
            "visually grounded video reasoning, vector quantization, and 3D representation retrieval."
        ),
    },
    {
        "slug": "llm-post-training-architectures",
        "name": "LLM Post-Training, Steering & Architectures",
        "description": (
            "Agentic foundation model mid-training, rubric-anchored data selection, local-preserving SFT, "
            "diffusion LLM self-distillation, looped decision models, activation steering, and safety."
        ),
    },
    {
        "slug": "retrieval-knowledge-systems",
        "name": "Retrieval, Embeddings & Scholarly AI",
        "description": (
            "Unified omni-modal embeddings, token-compressed LLM reranking, peer-review fact-checking, "
            "citation-grounded academic writing, structured generation, and cross-lingual knowledge equity."
        ),
    },
    {
        "slug": "medical-vision-imaging",
        "name": "Medical Vision & Surgical AI",
        "description": (
            "Long-horizon surgical video reasoning harnesses and multimodal medical image fusion "
            "architectures for clinical diagnostics."
        ),
    },
]

FALLBACK_TOPIC_MAP = {t["slug"]: t for t in FALLBACK_TOPICS}


# ---------------------------------------------------------------------------
# Helpers: escaping, slugifying, URL sanitization, date formatting
# ---------------------------------------------------------------------------


def esc(text: Any) -> str:
    """HTML-escape text safely."""
    if text is None:
        return ""
    return html.escape(str(text), quote=True)


def slugify(value: str) -> str:
    """Convert an arbitrary string into a lowercase URL-safe slug."""
    s = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return s or "general"


def render_json_ld(obj: Any) -> str:
    """Serialize JSON-LD safely for embedding inside an HTML <script> tag."""
    raw = json.dumps(obj, ensure_ascii=False, indent=2)
    return raw.replace("<", "\\u003c")


def sanitize_url(url: str) -> str:
    """Clean trailing punctuation or .git suffixes from extracted URLs."""
    cleaned = url.strip().rstrip(".,;:!?)]}>\"'")
    if not cleaned:
        return ""
    if not re.match(r"^https?://", cleaned, flags=re.IGNORECASE):
        return ""
    parsed = urlparse(cleaned)
    host = (parsed.netloc or "").lower()
    if host in {"github.com", "www.github.com", "gitlab.com", "www.gitlab.com"} and cleaned.endswith(".git"):
        cleaned = cleaned[:-4]
    return cleaned


def deduplicate_urls(urls: list[str]) -> list[str]:
    """Deduplicate URLs case-insensitively ignoring trailing slashes."""
    seen: dict[str, str] = {}
    order: list[str] = []
    for raw in urls:
        u = sanitize_url(raw)
        if not u:
            continue
        key = u.rstrip("/").lower()
        key_no_scheme = re.sub(r"^https?://", "", key)
        if key_no_scheme not in seen:
            seen[key_no_scheme] = u
            order.append(key_no_scheme)
        else:
            existing = seen[key_no_scheme]
            # Prefer https over http, and prefer trailing slash on bare origins
            if existing.startswith("http://") and u.startswith("https://"):
                seen[key_no_scheme] = u
            elif len(u) > len(existing) and u.rstrip("/") == existing.rstrip("/"):
                seen[key_no_scheme] = u
    return [seen[k] for k in order]


def parse_bib_authors(authors_bib: str) -> tuple[list[str], bool]:
    """Parse BibTeX 'Last, First and ...' author string into full names.

    Returns (authors_list, has_et_al). Never includes 'others' as an author.
    """
    if not authors_bib:
        return [], False
    parts = re.split(r"\s+and\s+", authors_bib.strip(), flags=re.IGNORECASE)
    authors: list[str] = []
    has_et_al = False
    for raw in parts:
        token = raw.strip().strip("{}").strip()
        if not token:
            continue
        if token.lower() in {"others", "et al.", "et al"}:
            has_et_al = True
            continue
        if "," in token:
            pieces = [p.strip() for p in token.split(",") if p.strip()]
            if len(pieces) >= 2:
                # "Last, First" -> "First Last"
                name = " ".join(pieces[1:] + [pieces[0]])
            else:
                name = pieces[0]
        else:
            name = token
        name = re.sub(r"\s+", " ", name).strip()
        if name:
            authors.append(name)
    return authors, has_et_al


def extract_accepted_venue(comment: str) -> str:
    """Extract conference acceptance highlight from arXiv comment if present."""
    if not comment:
        return ""
    patterns = [
        r"(NeurIPS\s*\d{4}[^.;]*)",
        r"(ICLR\s*\d{4}[^.;]*)",
        r"(ICML\s*\d{4}[^.;]*)",
        r"(ACL\s*\d{4}[^.;]*)",
        r"(EMNLP\s*(?:\d{4}\s*)?(?:Main Conference|Findings|System Demonstrations)?[^.;]*)",
        r"(CVPR\s*\d{4}[^.;]*)",
        r"(ICCV\s*\d{4}[^.;]*)",
        r"(ECCV\s*\d{4}[^.;]*)",
        r"(COLM\s*\d{4}[^.;]*)",
        r"(AAAI\s*\d{4}[^.;]*)",
        r"(KDD\s*\d{4}[^.;]*)",
        r"(WWW\s*\d{4}[^.;]*)",
        r"(CHI\s*\d{4}[^.;]*)",
    ]
    for pat in patterns:
        m = re.search(pat, comment, flags=re.IGNORECASE)
        if m:
            matched = m.group(1).strip().rstrip(".,;")
            # Clean trailing "Code: ..." or "Project page: ..." if attached
            matched = re.split(r"\b(?:Project page|Code|Webpage|https?://)", matched, flags=re.IGNORECASE)[0]
            matched = matched.strip().rstrip(".,;:")
            if matched:
                return matched
    return ""


def parse_iso_ymd(value: str | None) -> str:
    """Extract YYYY-MM-DD from an ISO timestamp or date string if valid."""
    if not value:
        return ""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(value).strip())
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    m2 = re.match(r"^(\d{4})/(\d{2})/(\d{2})", str(value).strip())
    if m2:
        return f"{m2.group(1)}-{m2.group(2)}-{m2.group(3)}"
    return ""


def format_scholar_date(iso_ymd: str, year: int | None) -> str:
    """Return Google Scholar preferred date format (YYYY/MM/DD or YYYY)."""
    if iso_ymd:
        return iso_ymd.replace("-", "/")
    if year:
        return str(year)
    return ""


def format_human_date(iso_ymd: str, year: int | None) -> str:
    """Format a human-readable date like 'Dec 23, 2026' or '2025'."""
    if iso_ymd:
        try:
            d = dt.date.fromisoformat(iso_ymd)
            return d.strftime("%b %d, %Y").replace(" 0", " ")
        except ValueError:
            pass
    if year:
        return str(year)
    return "Date pending"


def format_atom_timestamp(raw_iso: str, iso_ymd: str, year: int | None, fallback_iso: str) -> str:
    """Return a strict RFC 3339 UTC timestamp for Atom 1.0."""
    if raw_iso and re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", raw_iso.strip()):
        return raw_iso.strip()
    if iso_ymd:
        return f"{iso_ymd}T00:00:00Z"
    if year:
        return f"{year}-01-01T00:00:00Z"
    return fallback_iso


def parse_pages(pages: str | None) -> tuple[str, str]:
    """Split BibTeX pages like '31771--31813' into (first, last)."""
    if not pages:
        return "", ""
    parts = [p.strip() for p in re.split(r"--|-|–", str(pages)) if p.strip()]
    if len(parts) >= 2:
        return parts[0], parts[1]
    if len(parts) == 1:
        return parts[0], ""
    return "", ""


def is_primary_author(name: str) -> bool:
    """Check whether an author name refers to Yuxuan Zhang."""
    norm = re.sub(r"\s+", " ", name.strip()).lower()
    return norm in {"yuxuan zhang", "zhang, yuxuan"}


def highlight_authors_html(authors: list[str], has_et_al: bool = False, limit: int | None = None) -> str:
    """Render an author list as clean HTML highlighting Yuxuan Zhang."""
    if not authors:
        return '<span class="muted">Authors listed in BibTeX</span>'

    # A shortened byline must keep the published author order.
    display = authors[:limit] if limit is not None else authors
    truncated_count = len(authors) - len(display)

    rendered: list[str] = []
    for name in display:
        if is_primary_author(name):
            rendered.append(f'<strong class="author-primary">{esc(name)}</strong>')
        else:
            rendered.append(f'<span class="author-name">{esc(name)}</span>')

    joined = ", ".join(rendered)
    if truncated_count > 0:
        joined += f' <span class="author-more">+ {truncated_count} more</span>'
    elif has_et_al:
        joined += ' <span class="author-more">et al.</span>'
    return joined


def truncate_text(text: str, max_chars: int = 260) -> str:
    """Truncate text cleanly at a word boundary."""
    clean = re.sub(r"\s+", " ", (text or "").strip())
    if len(clean) <= max_chars:
        return clean
    cut = clean[:max_chars].rsplit(" ", 1)[0].rstrip(".,;:")
    return cut + "…"


# ---------------------------------------------------------------------------
# Fallback Topic Classification (used only when source JSON omits topics)
# ---------------------------------------------------------------------------


def assign_fallback_topics(paper: dict[str, Any]) -> list[str]:
    """Assign 1-2 research topic slugs using title, abstract, and categories."""
    ck = paper["citekey"].lower()
    text = " ".join(
        [
            paper.get("title", ""),
            paper.get("abstract", ""),
            paper.get("venue_bib", ""),
            " ".join(paper.get("categories", [])),
        ]
    ).lower()

    topics: list[str] = []

    # 1. Medical Vision & Surgical AI
    if any(
        kw in text
        for kw in (
            "surgical video",
            "medical image fusion",
            "biomedicine",
            "medclaw",
            "clinical applications",
        )
    ):
        topics.append("medical-vision-imaging")

    # 2. Self-Evolving Agents & Harnesses
    if any(
        kw in text
        for kw in (
            "self-evolving",
            "self-evolve",
            "recursive self-improvement",
            "recursive harness",
            "agent harness",
            "rewardharness",
            "experience synthesis",
            "evomemstate",
            "stoploss",
            "predict failure and stop early",
            "tool-space optimization",
            "harnessing llms as agents",
            "self-testing and self-judging",
            "openskill",
            "open-world self-evolution",
        )
    ) or ck in {"zhang2026rewardharness", "zhangrewardharness"}:
        topics.append("self-evolving-agents")

    # 3. Web, GUI & Real-World Agents
    if any(
        kw in text
        for kw in (
            "websitebench",
            "rebuild websites",
            "browser exploration",
            "webharbor",
            "gui web agents",
            "gui agent",
            "webworld",
            "browser as a world model",
            "clawbench",
            "everyday online",
            "workflow-gym",
            "computer-use agentic",
            "startupbench",
            "xdailybench",
            "dr. claw",
            "vibe research",
            "deep research agents",
            "plaicraft",
            "embodied ai",
            "medclaw",
        )
    ):
        topics.append("web-computer-use-agents")

    # 4. Multimodal Generation, Rewards & Visual Evaluation
    if any(
        kw in text
        for kw in (
            "image synthesis",
            "image editing",
            "video generation",
            "generative video evaluation",
            "videoscore",
            "text-to-image",
            "defect grounding",
            "vector quantization",
            "3d neural graphics",
            "retri3d",
            "hairstyle recommendation",
            "celebhair",
            "visually grounded post-training",
            "vgi-bench",
            "visual intelligence in video",
            "emoreward",
            "longbanana",
            "rewardharness",
        )
    ):
        topics.append("multimodal-generation-evaluation")

    # 5. LLM Post-Training, Steering & Architectures
    if any(
        kw in text
        for kw in (
            "iquest-q1",
            "foundation capabilities for agentic cli",
            "looped decision models",
            "activation steering",
            "persona dosing",
            "fill-in-the-middle",
            "mid-training",
            "local-preserving supervised fine-tuning",
            "lp-sft",
            "on-policy self-distillation",
            "diffusion llms",
            "rubric anchoring",
            "llm safeguards",
            "intent reasoning",
        )
    ):
        topics.append("llm-post-training-architectures")

    # 6. Retrieval, Embeddings & Scholarly AI
    if any(
        kw in text
        for kw in (
            "omni2vec",
            "unified embeddings",
            "multimodal retrieval",
            "comprank",
            "llm rerank",
            "premisecheck",
            "peer review",
            "scholarcopilot",
            "academic writing",
            "wikigap",
            "wikipedia",
            "structeval",
            "structural outputs",
            "3d neural graphics representation retrieval",
        )
    ):
        topics.append("retrieval-knowledge-systems")

    # Deduplicate preserving order; limit to 2 most specific topics
    deduped = list(dict.fromkeys(topics))
    if not deduped:
        cats = set(paper.get("categories", []))
        if "cs.CV" in cats:
            deduped = ["multimodal-generation-evaluation"]
        elif "cs.IR" in cats:
            deduped = ["retrieval-knowledge-systems"]
        elif "cs.LG" in cats:
            deduped = ["llm-post-training-architectures"]
        else:
            deduped = ["self-evolving-agents"]
    return deduped[:2]


# ---------------------------------------------------------------------------
# BibTeX Enrichment
# ---------------------------------------------------------------------------


def format_authors_for_bibtex(authors: list[str]) -> str:
    """Format full author list as BibTeX 'Last, First and ...'."""
    formatted = []
    for name in authors:
        parts = name.strip().split()
        if len(parts) >= 2:
            formatted.append(f"{parts[-1]}, {' '.join(parts[:-1])}")
        elif parts:
            formatted.append(parts[0])
    return " and ".join(formatted)


def build_enriched_bibtex(paper: dict[str, Any]) -> str:
    """Create an enriched BibTeX entry with full authors, eprint, DOI, and URLs."""
    raw = (paper.get("bibtex") or "").strip()
    entry_type = paper.get("entry_type") or "article"
    citekey = paper["citekey"]

    fields: list[tuple[str, str]] = []
    fields.append(("title", paper["title"]))

    # Use full authors if available and more complete than authors_bib
    authors = paper.get("authors", [])
    authors_bib = paper.get("authors_bib", "")
    if authors and ("others" in authors_bib.lower() or not authors_bib):
        fields.append(("author", format_authors_for_bibtex(authors)))
    elif authors_bib:
        fields.append(("author", authors_bib))

    venue_bib = paper.get("venue_bib") or ""
    if venue_bib:
        venue_key = "booktitle" if entry_type in {"inproceedings", "conference", "proceedings"} else "journal"
        fields.append((venue_key, venue_bib))

    if paper.get("volume"):
        fields.append(("volume", str(paper["volume"])))
    if paper.get("pages"):
        fields.append(("pages", str(paper["pages"])))
    if paper.get("year"):
        fields.append(("year", str(paper["year"])))
    if paper.get("organization"):
        fields.append(("organization", str(paper["organization"])))

    if paper.get("arxiv_id"):
        fields.append(("eprint", str(paper["arxiv_id"])))
        fields.append(("archivePrefix", "arXiv"))
        if paper.get("primary_category"):
            fields.append(("primaryClass", str(paper["primary_category"])))

    if paper.get("doi"):
        fields.append(("doi", str(paper["doi"])))

    primary_url = (
        paper.get("abs_url")
        or paper.get("project_url")
        or paper.get("code_url")
        or paper.get("portal_url")
    )
    if primary_url:
        fields.append(("url", primary_url))

    if paper.get("pdf_url"):
        fields.append(("pdf", paper["pdf_url"]))
    if paper.get("code_url") and paper["code_url"] != primary_url:
        fields.append(("code", paper["code_url"]))
    if paper.get("project_url") and paper["project_url"] != primary_url:
        fields.append(("note", f"Project page: {paper['project_url']}"))
    elif paper.get("accepted_venue"):
        fields.append(("note", paper["accepted_venue"]))

    if not fields and raw:
        return raw

    lines = [f"@{entry_type}{{{citekey},"]
    for i, (k, v) in enumerate(fields):
        comma = "," if i < len(fields) - 1 else ""
        lines.append(f"  {k}={{{v}}}{comma}")
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Data Loading & Normalization (supports data/papers.json & raw_metadata.json)
# ---------------------------------------------------------------------------


def load_source_data(
    data_path: Path,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, str]], list[str], str]:
    """Load papers, optional topic definitions, topic order, and generated_at timestamp."""
    with data_path.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)

    topic_meta: dict[str, dict[str, str]] = {}
    source_topic_order: list[str] = []
    source_generated_at = ""
    if isinstance(payload, list):
        raw_papers = payload
    elif isinstance(payload, dict):
        raw_papers = payload.get("papers") or payload.get("items") or []
        source_generated_at = str(payload.get("generated_at") or "").strip()
        raw_topics = payload.get("topics") or payload.get("themes")
        if isinstance(raw_topics, list):
            for t in raw_topics:
                if isinstance(t, dict):
                    slug = slugify(str(t.get("slug") or t.get("id") or t.get("name") or t.get("title") or ""))
                    name = str(t.get("name") or t.get("title") or slug.replace("-", " ").title()).strip()
                    desc = str(t.get("description") or t.get("summary") or "").strip()
                    overview = str(t.get("overview") or "").strip()
                    topic_meta[slug] = {"slug": slug, "name": name, "description": desc, "overview": overview}
                    source_topic_order.append(slug)
                elif isinstance(t, str):
                    slug = slugify(t)
                    topic_meta[slug] = {"slug": slug, "name": t.strip(), "description": "", "overview": ""}
                    source_topic_order.append(slug)
        elif isinstance(raw_topics, dict):
            for k, v in raw_topics.items():
                if isinstance(v, dict):
                    slug = slugify(str(v.get("slug") or k))
                    name = str(v.get("name") or v.get("title") or k).strip()
                    desc = str(v.get("description") or v.get("summary") or "").strip()
                    overview = str(v.get("overview") or "").strip()
                    topic_meta[slug] = {"slug": slug, "name": name, "description": desc, "overview": overview}
                    source_topic_order.append(slug)
                elif isinstance(v, str):
                    slug = slugify(k)
                    topic_meta[slug] = {"slug": slug, "name": k.strip(), "description": v.strip(), "overview": ""}
                    source_topic_order.append(slug)
    else:
        raise ValueError(f"Unsupported JSON structure in {data_path}")

    return raw_papers, topic_meta, source_topic_order, source_generated_at


def normalize_paper(
    raw: dict[str, Any],
    idx_fallback: int,
    base_url: str,
    topic_meta: dict[str, dict[str, str]],
) -> dict[str, Any]:
    """Normalize a paper record from either papers.json or raw_metadata.json."""
    arx = raw.get("arxiv") if isinstance(raw.get("arxiv"), dict) else {}
    urls_field = raw.get("urls") if isinstance(raw.get("urls"), dict) else {}

    citekey = str(raw.get("citekey") or raw.get("key") or raw.get("id") or f"paper{idx_fallback}").strip()
    title = re.sub(r"\s+", " ", str(raw.get("title") or arx.get("title_arxiv") or citekey).strip())
    entry_type = str(raw.get("entry_type") or raw.get("type") or "article").strip().lower()

    # Authors extraction (never emit "others" as a real author)
    authors_bib = str(raw.get("authors_bib") or "").strip()
    authors_raw = raw.get("authors_full") or raw.get("authors") or arx.get("authors_full")
    authors: list[str] = []
    has_et_al = False
    if isinstance(authors_raw, list) and authors_raw:
        for item in authors_raw:
            name = item.get("name", "") if isinstance(item, dict) else str(item)
            name = re.sub(r"\s+", " ", name.strip())
            if not name:
                continue
            if name.lower() in {"others", "et al.", "et al"}:
                has_et_al = True
                continue
            authors.append(name)
    elif isinstance(authors_raw, str) and authors_raw.strip():
        authors, has_et_al = parse_bib_authors(authors_raw)

    if not authors and authors_bib:
        authors, has_et_al = parse_bib_authors(authors_bib)
    if raw.get("authors_truncated"):
        has_et_al = True

    # Dates & year
    published_raw = str(
        raw.get("published_iso") or raw.get("published") or raw.get("published_date") or arx.get("published") or ""
    ).strip()
    updated_raw = str(
        raw.get("updated") or raw.get("updated_date") or arx.get("updated") or published_raw
    ).strip()
    published_ymd = parse_iso_ymd(published_raw) or parse_iso_ymd(str(raw.get("published") or ""))
    updated_ymd = parse_iso_ymd(updated_raw) or published_ymd

    year_val = raw.get("year")
    year: int | None = None
    if isinstance(year_val, int):
        year = year_val
    elif isinstance(year_val, str) and year_val.strip().isdigit():
        year = int(year_val.strip())
    elif published_ymd:
        year = int(published_ymd[:4])

    # arXiv & DOI
    arxiv_id = str(raw.get("arxiv_id") or arx.get("arxiv_id") or "").strip()
    if arxiv_id.lower().startswith("arxiv:"):
        arxiv_id = arxiv_id.split(":", 1)[1].strip()
    doi = str(raw.get("doi") or arx.get("doi") or "").strip()

    # Venues
    venue_bib = str(
        raw.get("venue_bib")
        or raw.get("venue")
        or raw.get("booktitle")
        or raw.get("journal")
        or ""
    ).strip()
    journal_ref = str(raw.get("journal_ref") or arx.get("journal_ref") or "").strip()
    comment = str(raw.get("comment") or arx.get("comment") or "").strip()
    accepted_venue = str(raw.get("accepted_venue") or raw.get("venue_accepted") or "").strip()
    if not accepted_venue:
        accepted_venue = extract_accepted_venue(comment)

    venue_display = str(raw.get("venue_display") or raw.get("venue") or "").strip()
    if not venue_display:
        if entry_type in {"inproceedings", "conference", "proceedings"}:
            venue_display = venue_bib
        elif journal_ref:
            venue_display = journal_ref
        elif accepted_venue:
            venue_display = accepted_venue
        elif venue_bib:
            venue_display = venue_bib
        elif arxiv_id:
            venue_display = f"arXiv:{arxiv_id}"

    # Determine Google Scholar venue tag type (conference vs journal)
    is_conference = (
        raw.get("publication_type") == "inproceedings"
        or entry_type in {"inproceedings", "conference", "proceedings"}
        or str(raw.get("venue_type") or "").lower() == "conference"
    )
    conference_title = ""
    journal_title = ""
    if is_conference:
        conference_title = str(raw.get("booktitle") or raw.get("conference_title") or venue_bib or venue_display).strip()
    else:
        journal_title = str(raw.get("journal_title") or journal_ref or venue_bib).strip()

    # URLs
    abs_url = sanitize_url(
        str(raw.get("abs_url") or raw.get("arxiv_url") or urls_field.get("abs") or urls_field.get("arxiv") or arx.get("abs_url") or "")
    )
    pdf_url = sanitize_url(
        str(raw.get("pdf_url") or urls_field.get("pdf") or arx.get("pdf_url") or "")
    )
    html_url = sanitize_url(
        str(raw.get("html_url") or urls_field.get("html") or arx.get("html_url") or "")
    )
    if arxiv_id:
        if not abs_url:
            abs_url = f"https://arxiv.org/abs/{arxiv_id}"
        if not pdf_url:
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        if not html_url:
            html_url = f"https://arxiv.org/html/{arxiv_id}"

    project_url = sanitize_url(
        str(raw.get("project_url") or raw.get("homepage_url") or urls_field.get("project") or urls_field.get("homepage") or "")
    )
    code_url = sanitize_url(
        str(raw.get("code_url") or raw.get("github_url") or urls_field.get("code") or urls_field.get("github") or "")
    )
    hf_url = sanitize_url(
        str(raw.get("hf_url") or raw.get("huggingface_url") or urls_field.get("huggingface") or urls_field.get("hf") or "")
    )

    candidate_urls: list[str] = []
    for src_list in (
        raw.get("extracted_urls"),
        arx.get("extracted_urls"),
        raw.get("urls") if isinstance(raw.get("urls"), list) else None,
        urls_field.get("extra") if isinstance(urls_field.get("extra"), list) else None,
    ):
        if isinstance(src_list, list):
            candidate_urls.extend(str(u) for u in src_list if u)

    extra_urls: list[str] = []
    for u in deduplicate_urls(candidate_urls):
        host = (urlparse(u).netloc or "").lower()
        if "arxiv.org" in host:
            continue
        if ("github.com" in host or "gitlab.com" in host) and not code_url:
            code_url = u
        elif "huggingface.co" in host and not hf_url and u != project_url:
            hf_url = u
        elif not project_url and "github.com" not in host and "huggingface.co" not in host:
            project_url = u
        else:
            extra_urls.append(u)

    # Ensure extra_urls doesn't repeat primary urls
    known_norm = {
        u.rstrip("/").lower()
        for u in [abs_url, pdf_url, html_url, project_url, code_url, hf_url]
        if u
    }
    extra_urls = [u for u in extra_urls if u.rstrip("/").lower() not in known_norm]

    # Abstract & descriptions
    abstract = re.sub(
        r"\s+",
        " ",
        str(raw.get("abstract") or arx.get("abstract") or "").strip(),
    )
    summary = re.sub(
        r"\s+",
        " ",
        str(raw.get("summary") or raw.get("tldr") or "").strip(),
    )
    if abstract:
        meta_description = truncate_text(abstract, 240)
    else:
        auth_preview = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 or has_et_al else "")
        auth_sentence = auth_preview if auth_preview.endswith(".") else f"{auth_preview}."
        venue_part = f" Published in {venue_display}" if venue_display else ""
        year_part = f" ({year})" if year else ""
        meta_description = f"{title} by {auth_sentence}{venue_part}{year_part}."

    # Categories & keywords
    primary_category = str(raw.get("primary_category") or arx.get("primary_category") or "").strip()
    categories_raw = raw.get("categories") or raw.get("arxiv_categories") or arx.get("categories") or []
    categories = [str(c).strip() for c in categories_raw if str(c).strip()] if isinstance(categories_raw, list) else []
    if primary_category and primary_category not in categories:
        categories.insert(0, primary_category)

    portal_url = f"{base_url}/papers/{citekey}.html"

    # BibTeX
    bibtex_raw = str(raw.get("bibtex_raw") or raw.get("bibtex") or "").strip()
    pages = str(raw.get("pages") or "").strip()
    volume = str(raw.get("volume") or "").strip()
    organization = str(raw.get("publisher") or raw.get("organization") or "").strip()
    source_host = urlparse(abs_url).hostname or ""
    source_label = {
        "arxiv.org": "arXiv",
        "openreview.net": "OpenReview",
        "proceedings.iclr.cc": "ICLR Proceedings",
    }.get(source_host, "Paper")
    publication_url = sanitize_url(str(raw.get("paper_url") or abs_url))

    paper: dict[str, Any] = {
        "index": int(raw.get("index") or idx_fallback),
        "title_bib": raw.get("title_bib") or title,
        "publication_type": raw.get("publication_type") or entry_type,
        "publication_url": publication_url,
        "source_label": source_label,
        "related_doi": raw.get("related_doi") or "",
        "arxiv_version": raw.get("arxiv_version") or "",
        "metadata_source": raw.get("metadata_source") or abs_url,
        "openalex_id": sanitize_url(str(raw.get("openalex_id") or "")),
        "citekey": citekey,
        "entry_type": entry_type,
        "title": title,
        "authors": authors,
        "authors_bib": authors_bib,
        "has_et_al": has_et_al,
        "year": year,
        "published_raw": published_raw,
        "published_ymd": published_ymd,
        "updated_raw": updated_raw,
        "updated_ymd": updated_ymd,
        "venue_bib": venue_bib,
        "venue_display": venue_display,
        "accepted_venue": accepted_venue,
        "journal_ref": journal_ref,
        "conference_title": conference_title,
        "journal_title": journal_title,
        "pages": pages,
        "volume": volume,
        "organization": organization,
        "arxiv_id": arxiv_id,
        "doi": doi,
        "primary_category": primary_category,
        "categories": categories,
        "comment": comment,
        "abstract": abstract,
        "summary": summary,
        "meta_description": meta_description,
        "portal_url": portal_url,
        "abs_url": abs_url,
        "pdf_url": pdf_url,
        "html_url": html_url,
        "project_url": project_url,
        "code_url": code_url,
        "hf_url": hf_url,
        "extra_urls": extra_urls,
        "bibtex": bibtex_raw,
    }

    # Topics: prefer source JSON topics, otherwise use fallback classifier
    raw_paper_topics = raw.get("topics") or raw.get("themes")
    if not raw_paper_topics and raw.get("topic"):
        raw_paper_topics = [raw["topic"]]
    elif not raw_paper_topics and raw.get("primary_topic"):
        raw_paper_topics = [raw["primary_topic"]]

    topic_slugs: list[str] = []
    if isinstance(raw_paper_topics, list) and raw_paper_topics:
        for item in raw_paper_topics:
            if isinstance(item, dict):
                slug = slugify(str(item.get("slug") or item.get("id") or item.get("name") or item.get("title") or ""))
                name = str(item.get("name") or item.get("title") or slug.replace("-", " ").title()).strip()
                desc = str(item.get("description") or item.get("summary") or "").strip()
                if slug not in topic_meta:
                    topic_meta[slug] = {"slug": slug, "name": name, "description": desc}
                topic_slugs.append(slug)
            elif isinstance(item, str) and item.strip():
                slug = slugify(item)
                if slug not in topic_meta:
                    if slug in FALLBACK_TOPIC_MAP:
                        topic_meta[slug] = dict(FALLBACK_TOPIC_MAP[slug])
                    else:
                        topic_meta[slug] = {
                            "slug": slug,
                            "name": item.strip() if "-" not in item else item.replace("-", " ").title(),
                            "description": f"Research publications in {item.strip()}.",
                        }
                topic_slugs.append(slug)
    else:
        topic_slugs = assign_fallback_topics(paper)
        for slug in topic_slugs:
            if slug not in topic_meta and slug in FALLBACK_TOPIC_MAP:
                topic_meta[slug] = dict(FALLBACK_TOPIC_MAP[slug])

    paper["topics"] = list(dict.fromkeys(topic_slugs))

    # Keywords
    kw_raw = raw.get("keywords") or raw.get("tags") or []
    keywords: list[str] = []
    if isinstance(kw_raw, list):
        keywords.extend(str(k).strip() for k in kw_raw if str(k).strip())
    for slug in paper["topics"]:
        tname = topic_meta.get(slug, {}).get("name")
        if tname:
            keywords.append(tname)
    for cat in categories:
        keywords.append(cat)
        if cat in ARXIV_CATEGORY_LABELS:
            keywords.append(ARXIV_CATEGORY_LABELS[cat])
    paper["keywords"] = list(dict.fromkeys(keywords))

    # Enriched BibTeX
    bibtex_enriched = str(raw.get("bibtex_enriched") or raw.get("enriched_bibtex") or "").strip()
    paper["bibtex_enriched"] = bibtex_enriched or build_enriched_bibtex(paper)

    # SameAs list for Schema.org
    same_as = deduplicate_urls(
        [
            u
            for u in [
                abs_url,
                html_url,
                publication_url,
                paper["openalex_id"],
                f"https://doi.org/{doi}" if doi else "",
            ]
            if u
        ]
    )
    paper["same_as"] = same_as

    return paper


def sort_papers_newest_first(papers: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sort papers newest-first using published date, then year, then index."""

    def sort_key(p: dict[str, Any]) -> tuple[int, str, int, int]:
        has_date = 1 if (p["published_ymd"] or p["year"]) else 0
        # Pad year-only entries to YYYY-00-00 so dated papers in same year appear above undated ones
        date_str = p["published_ymd"] or (f"{p['year']:04d}-00-00" if p["year"] else "0000-00-00")
        year_num = p["year"] or 0
        # Secondary tie-breaker: lower original index first (newer entries appear earlier in CITEME.bib)
        return (has_date, date_str, year_num, -p["index"])

    return sorted(papers, key=sort_key, reverse=True)


# ---------------------------------------------------------------------------
# Stylesheet (docs/style.css) — zero external dependencies, light/dark friendly
# ---------------------------------------------------------------------------


def generate_css() -> str:
    return """/* Yuxuan Zhang — Research Publications & Citation Index
 * Academic-editorial stylesheet. Zero external fonts or CDN dependencies.
 */

:root {
  --bg: #faf9f6;
  --surface: #ffffff;
  --surface-subtle: #f4f2ec;
  --surface-code: #f5f4f0;
  --ink: #18181b;
  --ink-secondary: #4a4a55;
  --ink-muted: #6b6b78;
  --border: #e4e2da;
  --border-strong: #cfccc0;
  --accent: #1d4ed8;
  --accent-hover: #1e40af;
  --accent-soft: #eff6ff;
  --accent-border: #bfdbfe;
  --venue-fg: #0f766e;
  --venue-bg: #f0fdfa;
  --venue-border: #99f6e4;
  --arxiv-fg: #9a3412;
  --arxiv-bg: #fff7ed;
  --arxiv-border: #fed7aa;
  --shadow-sm: 0 1px 2px rgba(24, 24, 27, 0.04);
  --shadow-md: 0 4px 14px rgba(24, 24, 27, 0.06);
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --font-serif: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, "Times New Roman", serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
  --max-width: 1120px;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0f1115;
    --surface: #161922;
    --surface-subtle: #1c202c;
    --surface-code: #12151e;
    --ink: #f4f4f5;
    --ink-secondary: #c4c4cf;
    --ink-muted: #9393a3;
    --border: #272b38;
    --border-strong: #393f52;
    --accent: #60a5fa;
    --accent-hover: #93c5fd;
    --accent-soft: rgba(59, 130, 246, 0.14);
    --accent-border: rgba(96, 165, 250, 0.35);
    --venue-fg: #5eead4;
    --venue-bg: rgba(20, 184, 166, 0.13);
    --venue-border: rgba(94, 234, 212, 0.3);
    --arxiv-fg: #fdba74;
    --arxiv-bg: rgba(249, 115, 22, 0.13);
    --arxiv-border: rgba(253, 186, 116, 0.3);
    --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.25);
    --shadow-md: 0 6px 20px rgba(0, 0, 0, 0.35);
  }
}

:root[data-theme="dark"] {
  --bg: #0f1115;
  --surface: #161922;
  --surface-subtle: #1c202c;
  --surface-code: #12151e;
  --ink: #f4f4f5;
  --ink-secondary: #c4c4cf;
  --ink-muted: #9393a3;
  --border: #272b38;
  --border-strong: #393f52;
  --accent: #60a5fa;
  --accent-hover: #93c5fd;
  --accent-soft: rgba(59, 130, 246, 0.14);
  --accent-border: rgba(96, 165, 250, 0.35);
  --venue-fg: #5eead4;
  --venue-bg: rgba(20, 184, 166, 0.13);
  --venue-border: rgba(94, 234, 212, 0.3);
  --arxiv-fg: #fdba74;
  --arxiv-bg: rgba(249, 115, 22, 0.13);
  --arxiv-border: rgba(253, 186, 116, 0.3);
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.25);
  --shadow-md: 0 6px 20px rgba(0, 0, 0, 0.35);
}

*, *::before, *::after {
  box-sizing: border-box;
}

html {
  font-size: 16px;
  scroll-behavior: smooth;
  -webkit-text-size-adjust: 100%;
}

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  line-height: 1.65;
  text-rendering: optimizeLegibility;
}

a {
  color: var(--accent);
  text-decoration: none;
  text-underline-offset: 0.18em;
}

a:hover {
  color: var(--accent-hover);
  text-decoration: underline;
}

:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}

.skip-link {
  position: absolute;
  left: -9999px;
  top: 0;
  padding: 0.6rem 1rem;
  background: var(--accent);
  color: #ffffff;
  font-weight: 600;
  z-index: 1000;
}

.skip-link:focus {
  left: 0.75rem;
  top: 0.75rem;
  border-radius: var(--radius-sm);
}

.container {
  width: 100%;
  max-width: var(--max-width);
  margin: 0 auto;
  padding: 0 1.25rem;
}

.container-narrow {
  max-width: 880px;
}

/* Header & Navigation */
.site-header {
  border-bottom: 1px solid var(--border);
  background: var(--surface);
  position: sticky;
  top: 0;
  z-index: 50;
}

.header-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-block: 0.85rem;
  flex-wrap: wrap;
}

.site-brand {
  display: flex;
  align-items: baseline;
  gap: 0.55rem;
  color: var(--ink);
  font-weight: 700;
  font-size: 1.02rem;
  letter-spacing: -0.01em;
}

.site-brand:hover {
  text-decoration: none;
  color: var(--accent);
}

.site-brand-sub {
  font-weight: 500;
  font-size: 0.85rem;
  color: var(--ink-muted);
  font-family: var(--font-mono);
}

.site-nav {
  display: flex;
  align-items: center;
  gap: 0.95rem;
  flex-wrap: wrap;
  font-size: 0.9rem;
}

.site-nav a {
  color: var(--ink-secondary);
  font-weight: 500;
}

.site-nav a:hover {
  color: var(--accent);
}

.theme-toggle {
  appearance: none;
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  color: var(--ink-secondary);
  border-radius: var(--radius-sm);
  padding: 0.3rem 0.6rem;
  font-size: 0.8rem;
  font-family: var(--font-sans);
  cursor: pointer;
}

.theme-toggle:hover {
  border-color: var(--border-strong);
  color: var(--ink);
}

/* Hero */
.hero {
  padding: 2.75rem 0 2rem;
  border-bottom: 1px solid var(--border);
}

.hero-eyebrow {
  font-family: var(--font-mono);
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent);
  margin: 0 0 0.6rem;
  font-weight: 600;
}

.hero h1 {
  font-family: var(--font-serif);
  font-size: clamp(1.9rem, 3.6vw, 2.75rem);
  line-height: 1.18;
  letter-spacing: -0.02em;
  margin: 0 0 0.85rem;
  font-weight: 700;
}

.hero-lead {
  font-size: 1.05rem;
  color: var(--ink-secondary);
  max-width: 72ch;
  margin: 0 0 1.25rem;
}

.profile-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
  margin-bottom: 1.75rem;
}

/* Stats bar */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 0.85rem;
  margin-bottom: 1.25rem;
}

.stat-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0.9rem 1.05rem;
  box-shadow: var(--shadow-sm);
}

.stat-value {
  font-family: var(--font-serif);
  font-size: 1.65rem;
  font-weight: 700;
  line-height: 1.15;
  color: var(--ink);
}

.stat-label {
  font-size: 0.82rem;
  color: var(--ink-muted);
  margin-top: 0.2rem;
}

/* Machine-readable endpoints banner */
.endpoints-banner {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0.9rem 1.1rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.85rem;
  flex-wrap: wrap;
  box-shadow: var(--shadow-sm);
}

.endpoints-title {
  font-size: 0.82rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-muted);
  margin: 0;
}

.endpoints-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
}

.endpoint-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  padding: 0.3rem 0.6rem;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  color: var(--ink);
  transition: border-color 0.15s ease, background 0.15s ease;
}

.endpoint-pill:hover {
  border-color: var(--accent);
  background: var(--accent-soft);
  color: var(--accent);
  text-decoration: none;
}

/* Sections */
.section {
  padding: 2rem 0;
}

.section-header {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  margin-bottom: 1.1rem;
}

.section-title {
  font-family: var(--font-serif);
  font-size: 1.45rem;
  line-height: 1.25;
  margin: 0;
  letter-spacing: -0.015em;
}

.section-meta {
  font-size: 0.88rem;
  color: var(--ink-muted);
}

/* Topic cards */
.topics-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 0.95rem;
}

.topic-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 1.05rem 1.15rem;
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.topic-card:hover {
  border-color: var(--accent-border);
  box-shadow: var(--shadow-md);
}

.topic-card.is-active {
  border-color: var(--accent);
  background: var(--accent-soft);
}

.topic-card-top {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 0.5rem;
}

.topic-card h3 {
  font-family: var(--font-serif);
  font-size: 1.06rem;
  line-height: 1.3;
  margin: 0;
}

.topic-card h3 a {
  color: var(--ink);
}

.topic-card h3 a:hover {
  color: var(--accent);
}

.topic-count {
  font-family: var(--font-mono);
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.15rem 0.5rem;
  border-radius: 999px;
  background: var(--surface-subtle);
  border: 1px solid var(--border);
  color: var(--ink-secondary);
  white-space: nowrap;
}

.topic-desc {
  margin: 0;
  font-size: 0.87rem;
  color: var(--ink-secondary);
  line-height: 1.5;
}

.topic-card-actions {
  margin-top: auto;
  padding-top: 0.4rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 0.82rem;
}

.topic-filter-btn {
  appearance: none;
  border: none;
  background: none;
  padding: 0;
  color: var(--accent);
  font-size: 0.82rem;
  font-weight: 600;
  cursor: pointer;
  font-family: var(--font-sans);
}

.topic-filter-btn:hover {
  text-decoration: underline;
}

/* Search & Filter Toolbar */
.filter-bar {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0.9rem 1rem;
  margin-bottom: 1.25rem;
  display: grid;
  grid-template-columns: minmax(220px, 2fr) minmax(160px, 1fr) minmax(120px, 0.7fr) minmax(140px, 0.8fr);
  gap: 0.7rem;
  align-items: end;
  box-shadow: var(--shadow-sm);
}

@media (max-width: 780px) {
  .filter-bar {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 520px) {
  .site-header { position: static; }
  .header-inner { gap: 0.55rem; }
  .site-nav { gap: 0.5rem 0.85rem; font-size: 0.84rem; }
  .hero { padding: 1.7rem 0; }
  .stats-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.6rem; }
  .stat-card { padding: 0.72rem; }
  .stat-card:last-child { grid-column: 1 / -1; }
  .filter-bar {
    grid-template-columns: 1fr;
  }
}

.filter-field {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
}

.filter-field label {
  font-size: 0.76rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--ink-muted);
}

.filter-field input,
.filter-field select {
  width: 100%;
  padding: 0.5rem 0.65rem;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--bg);
  color: var(--ink);
  font-family: var(--font-sans);
  font-size: 0.9rem;
}

.filter-status {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  margin-bottom: 1rem;
  font-size: 0.88rem;
  color: var(--ink-muted);
  flex-wrap: wrap;
}

/* Paper Cards */
.papers-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.paper-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 1.2rem 1.35rem;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.paper-card:hover {
  border-color: var(--border-strong);
  box-shadow: var(--shadow-md);
}

.paper-card[hidden] {
  display: none;
}

.paper-badges {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.45rem;
  margin-bottom: 0.55rem;
}

.badge {
  display: inline-flex;
  align-items: center;
  font-size: 0.75rem;
  font-weight: 600;
  padding: 0.16rem 0.52rem;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  color: var(--ink-secondary);
  line-height: 1.35;
}

.badge-key {
  font-family: var(--font-mono);
  color: var(--ink);
}

.badge-year {
  font-family: var(--font-mono);
  background: var(--accent-soft);
  border-color: var(--accent-border);
  color: var(--accent);
}

.badge-venue {
  background: var(--venue-bg);
  border-color: var(--venue-border);
  color: var(--venue-fg);
}

.badge-arxiv {
  font-family: var(--font-mono);
  background: var(--arxiv-bg);
  border-color: var(--arxiv-border);
  color: var(--arxiv-fg);
}

.paper-title {
  font-family: var(--font-serif);
  font-size: 1.24rem;
  line-height: 1.3;
  margin: 0 0 0.45rem;
  letter-spacing: -0.01em;
}

.paper-title a {
  color: var(--ink);
}

.paper-title a:hover {
  color: var(--accent);
}

.paper-authors {
  font-size: 0.9rem;
  color: var(--ink-secondary);
  margin: 0 0 0.55rem;
  line-height: 1.5;
}

.author-primary {
  color: var(--ink);
  font-weight: 700;
  text-decoration: underline;
  text-decoration-color: var(--accent-border);
  text-decoration-thickness: 2px;
  text-underline-offset: 2px;
}

.author-more {
  color: var(--ink-muted);
  font-style: italic;
}

.paper-abstract-snippet {
  font-size: 0.91rem;
  color: var(--ink-secondary);
  margin: 0 0 0.8rem;
  line-height: 1.58;
}

.paper-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  flex-wrap: wrap;
}

.topic-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}

.topic-pill {
  font-size: 0.77rem;
  font-weight: 500;
  padding: 0.18rem 0.55rem;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface-subtle);
  color: var(--ink-secondary);
}

.topic-pill:hover {
  border-color: var(--accent);
  color: var(--accent);
  text-decoration: none;
}

.paper-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  align-items: center;
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.38rem 0.72rem;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  background: var(--surface);
  color: var(--ink);
  cursor: pointer;
  font-family: var(--font-sans);
  line-height: 1.25;
  transition: border-color 0.15s ease, background 0.15s ease, color 0.15s ease;
}

.btn:hover {
  border-color: var(--accent);
  color: var(--accent);
  background: var(--accent-soft);
  text-decoration: none;
}

.btn-primary {
  background: var(--accent);
  border-color: var(--accent);
  color: #ffffff;
}

.btn-primary:hover {
  background: var(--accent-hover);
  border-color: var(--accent-hover);
  color: #ffffff;
}

.btn-sm {
  font-size: 0.78rem;
  padding: 0.28rem 0.58rem;
}

/* Inline BibTeX details on cards */
.card-bibtex {
  margin-top: 0.75rem;
  border-top: 1px solid var(--border);
  padding-top: 0.65rem;
}

.card-bibtex summary {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--ink-muted);
  cursor: pointer;
  user-select: none;
}

.card-bibtex summary:hover {
  color: var(--accent);
}

/* Breadcrumbs */
.breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.85rem;
  color: var(--ink-muted);
  margin: 1.35rem 0 1rem;
}

.breadcrumb a {
  color: var(--ink-secondary);
}

.breadcrumb-sep {
  opacity: 0.55;
}

/* Paper Detail Page */
.paper-detail-header {
  padding-bottom: 1.5rem;
  border-bottom: 1px solid var(--border);
  margin-bottom: 1.75rem;
}

.paper-detail-title {
  font-family: var(--font-serif);
  font-size: clamp(1.65rem, 3.2vw, 2.3rem);
  line-height: 1.2;
  letter-spacing: -0.02em;
  margin: 0.6rem 0 1rem;
}

.paper-detail-authors {
  font-size: 0.98rem;
  line-height: 1.7;
  color: var(--ink-secondary);
  margin: 0 0 1.15rem;
}

.meta-table {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 0.75rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0.95rem 1.1rem;
  margin-bottom: 1.2rem;
}

.meta-item-label {
  font-size: 0.73rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--ink-muted);
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.meta-item-value {
  font-size: 0.9rem;
  color: var(--ink);
  word-break: break-word;
}

.meta-item-value code {
  font-family: var(--font-mono);
  font-size: 0.86rem;
}

.detail-section {
  margin-bottom: 2rem;
}

.detail-section h2 {
  font-family: var(--font-serif);
  font-size: 1.3rem;
  margin: 0 0 0.75rem;
  letter-spacing: -0.01em;
}

.abstract-box {
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 3px solid var(--accent);
  border-radius: var(--radius-md);
  padding: 1.2rem 1.35rem;
  font-size: 1rem;
  line-height: 1.75;
  color: var(--ink);
}

.abstract-box p {
  margin: 0;
}

/* BibTeX Code Blocks & Progressive Tabs */
.bibtex-tabs {
  display: flex;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
  flex-wrap: wrap;
}

.tab-btn {
  appearance: none;
  border: 1px solid var(--border-strong);
  background: var(--surface-subtle);
  color: var(--ink-secondary);
  padding: 0.42rem 0.85rem;
  border-radius: var(--radius-sm);
  font-size: 0.84rem;
  font-weight: 600;
  cursor: pointer;
  font-family: var(--font-sans);
}

.tab-btn[aria-selected="true"] {
  background: var(--accent);
  border-color: var(--accent);
  color: #ffffff;
}

.bibtex-panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  overflow: hidden;
  margin-bottom: 1rem;
}

.bibtex-panel[hidden] {
  display: none;
}

.bibtex-panel-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.6rem 0.95rem;
  border-bottom: 1px solid var(--border);
  background: var(--surface-subtle);
}

.bibtex-panel-title {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--ink-secondary);
}

pre.code-block {
  margin: 0;
  padding: 1rem 1.1rem;
  background: var(--surface-code);
  color: var(--ink);
  font-family: var(--font-mono);
  font-size: 0.83rem;
  line-height: 1.55;
  overflow-x: auto;
  white-space: pre;
}

/* Related papers grid */
.related-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 0.9rem;
}

.related-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 0.95rem 1.05rem;
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.related-card:hover {
  border-color: var(--accent-border);
}

.related-card h3 {
  font-family: var(--font-serif);
  font-size: 1rem;
  line-height: 1.35;
  margin: 0;
}

.related-card h3 a {
  color: var(--ink);
}

.related-card h3 a:hover {
  color: var(--accent);
}

.related-meta {
  font-size: 0.8rem;
  color: var(--ink-muted);
  font-family: var(--font-mono);
}

/* Empty state */
.empty-state {
  background: var(--surface);
  border: 1px dashed var(--border-strong);
  border-radius: var(--radius-md);
  padding: 2rem;
  text-align: center;
  color: var(--ink-muted);
}

/* Footer */
.site-footer {
  margin-top: 3rem;
  border-top: 1px solid var(--border);
  background: var(--surface);
  padding: 1.75rem 0 2.25rem;
  font-size: 0.86rem;
  color: var(--ink-muted);
}

.footer-inner {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.85rem;
}

.muted {
  color: var(--ink-muted);
}

@media print {
  .site-header,
  .filter-bar,
  .theme-toggle,
  .copy-btn,
  .bibtex-tabs,
  .topic-filter-btn {
    display: none !important;
  }
  .bibtex-panel {
    display: block !important;
  }
  body {
    background: #ffffff;
    color: #000000;
  }
}
"""


# ---------------------------------------------------------------------------
# Shared HTML Chrome & Scripts
# ---------------------------------------------------------------------------


THEME_SCRIPT = """<script>
(function(){
  var btn = document.getElementById('theme-toggle');
  if (!btn) return;
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('citation-theme'); } catch(e) {}
  if (saved === 'light' || saved === 'dark') {
    root.setAttribute('data-theme', saved);
    btn.textContent = saved === 'dark' ? 'Theme: Dark' : 'Theme: Light';
  }
  btn.addEventListener('click', function(){
    var current = root.getAttribute('data-theme');
    var prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    var next = current === 'dark' ? 'light' : (current === 'light' ? 'dark' : (prefersDark ? 'light' : 'dark'));
    root.setAttribute('data-theme', next);
    btn.textContent = next === 'dark' ? 'Theme: Dark' : 'Theme: Light';
    try { localStorage.setItem('citation-theme', next); } catch(e) {}
  });
})();
</script>"""


COPY_HELPER_JS = """
function copyTextToClipboard(text, btn) {
  var original = btn.getAttribute('data-label') || btn.textContent;
  btn.setAttribute('data-label', original);
  function markCopied() {
    btn.textContent = 'Copied!';
    setTimeout(function(){ btn.textContent = original; }, 1600);
  }
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(markCopied, function(){
      fallbackCopy(text, markCopied);
    });
  } else {
    fallbackCopy(text, markCopied);
  }
}
function fallbackCopy(text, done) {
  var ta = document.createElement('textarea');
  ta.value = text;
  ta.style.position = 'fixed';
  ta.style.opacity = '0';
  document.body.appendChild(ta);
  ta.select();
  try { document.execCommand('copy'); } catch(e) {}
  document.body.removeChild(ta);
  done();
}
"""


def render_header(root_prefix: str) -> str:
    return f"""<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="site-brand" href="{root_prefix}index.html">
      <span>{esc(AUTHOR_PROFILE["name"])}</span>
      <span class="site-brand-sub">/ citation</span>
    </a>
    <nav class="site-nav" aria-label="Primary navigation">
      <a href="{root_prefix}index.html#topics">Topics</a>
      <a href="{root_prefix}index.html#papers">Papers</a>
      <a href="{root_prefix}CITEME.bib">CITEME.bib</a>
      <a href="{root_prefix}api/v1/papers.json">JSON API</a>
      <a href="{root_prefix}llms.txt">llms.txt</a>
      <a href="{root_prefix}feed.xml">Atom Feed</a>
      <button type="button" id="theme-toggle" class="theme-toggle" aria-label="Toggle color theme">Theme: Auto</button>
    </nav>
  </div>
</header>"""


def render_footer(root_prefix: str, generated_date: str, total_papers: int) -> str:
    return f"""<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      <strong>{esc(AUTHOR_PROFILE["name"])}</strong> — Scholarly Publication &amp; Citation Portal ({total_papers} papers).<br>
      Canonical BibTeX sourced from <a href="{esc(REPO_URL)}">reacher-z/citation</a> · Static SSR HTML with Schema.org JSON-LD &amp; Google Scholar meta tags · Updated {esc(generated_date)}.
    </div>
    <div class="footer-links">
      <a href="{esc(AUTHOR_PROFILE["url"])}">Homepage</a>
      <a href="{esc(AUTHOR_PROFILE["github"])}">GitHub</a>
      <a href="{esc(AUTHOR_PROFILE["twitter"])}">X / Twitter</a>
      <a href="{root_prefix}CITEME.bib">CITEME.bib</a>
      <a href="{root_prefix}llms.txt">llms.txt</a>
      <a href="{root_prefix}llms-full.txt">llms-full.txt</a>
      <a href="{root_prefix}api/v1/papers.json">API</a>
      <a href="{root_prefix}feed.xml">Atom</a>
      <a href="{root_prefix}sitemap.xml">Sitemap</a>
    </div>
  </div>
</footer>"""


# ---------------------------------------------------------------------------
# Paper Card Component (shared by index.html & topics/<slug>.html)
# ---------------------------------------------------------------------------


def render_paper_card(
    paper: dict[str, Any],
    topic_meta: dict[str, dict[str, str]],
    root_prefix: str,
) -> str:
    paper_href = f"{root_prefix}papers/{paper['citekey']}.html"
    year_label = str(paper["year"]) if paper["year"] else "Preprint"
    date_sort = paper["published_ymd"] or (f"{paper['year']:04d}-00-00" if paper["year"] else "0000-00-00")

    badges = [f'<span class="badge badge-year">{esc(year_label)}</span>']
    badges.append(f'<span class="badge badge-key">{esc(paper["citekey"])}</span>')
    if paper["accepted_venue"]:
        badges.append(f'<span class="badge badge-venue">{esc(paper["accepted_venue"])}</span>')
    elif paper["venue_display"] and not paper["venue_display"].lower().startswith("arxiv preprint"):
        badges.append(f'<span class="badge badge-venue">{esc(paper["venue_display"])}</span>')
    if paper["arxiv_id"]:
        badges.append(f'<span class="badge badge-arxiv">arXiv:{esc(paper["arxiv_id"])}</span>')
    if paper["primary_category"]:
        badges.append(f'<span class="badge">{esc(paper["primary_category"])}</span>')

    topic_pills = "".join(
        f'<a class="topic-pill" href="{root_prefix}topics/{slug}.html">{esc(topic_meta[slug]["name"])}</a>'
        for slug in paper["topics"]
        if slug in topic_meta
    )

    actions = [f'<a class="btn btn-sm btn-primary" href="{paper_href}">Details &amp; BibTeX</a>']
    if paper["abs_url"]:
        actions.append(f'<a class="btn btn-sm" href="{esc(paper["abs_url"])}" rel="noopener">{esc(paper["source_label"])}</a>')
    if paper["pdf_url"]:
        actions.append(f'<a class="btn btn-sm" href="{esc(paper["pdf_url"])}" rel="noopener">PDF</a>')
    if paper["project_url"]:
        actions.append(f'<a class="btn btn-sm" href="{esc(paper["project_url"])}" rel="noopener">Project</a>')
    if paper["code_url"]:
        actions.append(f'<a class="btn btn-sm" href="{esc(paper["code_url"])}" rel="noopener">Code</a>')
    if paper["hf_url"]:
        actions.append(f'<a class="btn btn-sm" href="{esc(paper["hf_url"])}" rel="noopener">Hugging Face</a>')

    snippet = truncate_text(paper["abstract"], 285) if paper["abstract"] else paper["meta_description"]

    search_blob = " ".join(
        [
            paper["citekey"],
            paper["title"],
            paper["title_bib"],
            paper["doi"],
            paper["related_doi"],
            paper["abs_url"],
            paper["publication_url"],
            paper["portal_url"],
            " ".join(paper["keywords"]),
            " ".join(paper["authors"]),
            paper["venue_display"],
            paper["venue_bib"],
            paper["accepted_venue"],
            paper["arxiv_id"],
            paper["abstract"],
            " ".join(topic_meta[s]["name"] for s in paper["topics"] if s in topic_meta),
            " ".join(paper["categories"]),
        ]
    ).lower()

    authors_attr = json.dumps([norm.lower() for norm in paper["authors"]], ensure_ascii=False)
    topics_attr = ",".join(paper["topics"])
    year_attr = str(paper["year"]) if paper["year"] else "undated"

    return f"""<article class="paper-card" data-citekey="{esc(paper["citekey"])}" data-authors="{esc(authors_attr)}" data-topics="{esc(topics_attr)}" data-year="{esc(year_attr)}" data-date="{esc(date_sort)}" data-index="{paper["index"]}" data-title="{esc(paper["title"].lower())}" data-search="{esc(search_blob)}">
  <div class="paper-badges">{"".join(badges)}</div>
  <h3 class="paper-title"><a href="{paper_href}">{esc(paper["title"])}</a></h3>
  <p class="paper-authors">{highlight_authors_html(paper["authors"], has_et_al=paper["has_et_al"], limit=10)}</p>
  <p class="paper-abstract-snippet">{esc(snippet)}</p>
  <div class="paper-footer">
    <div class="topic-pills">{topic_pills}</div>
    <div class="paper-actions">{"".join(actions)}</div>
  </div>
  <details class="card-bibtex">
    <summary>Quick BibTeX ({esc(paper["citekey"])})</summary>
    <div class="bibtex-panel" style="margin-top:0.55rem;">
      <div class="bibtex-panel-bar">
        <span class="bibtex-panel-title">CITEME.bib · {esc(paper["citekey"])}</span>
        <button type="button" class="btn btn-sm copy-btn" data-copy-target="card-bib-{esc(paper["citekey"])}">Copy BibTeX</button>
      </div>
      <pre class="code-block"><code id="card-bib-{esc(paper["citekey"])}">{esc(paper["bibtex"])}</code></pre>
    </div>
  </details>
</article>"""


# ---------------------------------------------------------------------------
# Index Page (docs/index.html)
# ---------------------------------------------------------------------------


def catalog_graph(
    papers: list[dict[str, Any]],
    topics_ordered: list[dict[str, Any]],
    base_url: str,
    generated_date: str,
    citation: dict[str, Any] | None = None,
) -> dict[str, Any]:
    canonical = f"{base_url}/"
    years = sorted({p["year"] for p in papers if p["year"]}, reverse=True)
    year_span = f"{min(years)}–{max(years)}" if years else "2021–2026"
    title = f"{AUTHOR_PROFILE['name']} — Research Publications & Citation Index"
    description = (
        f"{AUTHOR_PROFILE['name']} curates {len(papers)} AI papers ({year_span}) on agents, "
        "benchmarks, multimodal learning and retrieval. Search abstracts and download citations."
    )

    # Schema.org @graph (WebSite + DataCatalog + Dataset + Person)
    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": f"{base_url}/#author",
                "name": AUTHOR_PROFILE["name"],
                "jobTitle": AUTHOR_PROFILE["job_title"],
                "affiliation": UBC,
                "identifier": AUTHOR_PROFILE["orcid"],
                "alternateName": AUTHOR_PROFILE["alternate_name"],
                "url": AUTHOR_PROFILE["url"],
                "sameAs": AUTHOR_PROFILE["same_as"],
            },
            {
                "@type": "WebSite",
                "@id": f"{base_url}/#website",
                "url": canonical,
                "name": title,
                "description": description,
                "inLanguage": "en",
                "author": {"@id": f"{base_url}/#author"},
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": {
                        "@type": "EntryPoint",
                        "urlTemplate": f"{canonical}?q={{search_term_string}}",
                    },
                    "query-input": "required name=search_term_string",
                },
            },
            {
                "@type": "DataCatalog",
                "@id": f"{base_url}/#catalog",
                "name": f"{AUTHOR_PROFILE['name']} Research Publication & Citation Catalog",
                "description": description,
                "url": canonical,
                "inLanguage": "en",
                "creator": {"@id": f"{base_url}/#author"},
                "dataset": {"@id": f"{base_url}/#dataset"},
            },
            {
                "@type": "Dataset",
                "@id": f"{base_url}/#dataset",
                "name": f"{AUTHOR_PROFILE['name']} BibTeX & Scholarly Metadata Dataset",
                "description": description,
                "url": canonical,
                "sameAs": [HF_DATASET, REPO_URL],
                "license": DATA_LICENSE,
                "temporalCoverage": f"{min(years)}/{max(years)}" if years else None,
                "subjectOf": [
                    {"@type": "CreativeWork", "name": "Data Package", "url": f"{base_url}/datapackage.json"},
                    {"@type": "CreativeWork", "name": "API definition", "url": f"{base_url}/openapi.json"},
                ],
                "version": generated_date,
                "dateModified": generated_date,
                "inLanguage": "en",
                "isAccessibleForFree": True,
                "creator": {"@id": f"{base_url}/#author"},
                "includedInDataCatalog": {"@id": f"{base_url}/#catalog"},
                "keywords": [t["name"] for t in topics_ordered],
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "name": name,
                        "encodingFormat": media_type,
                        "contentUrl": f"{base_url}/{path}",
                    }
                    for path, name, media_type in DISTRIBUTIONS
                ] + [{
                    "@type": "DataDownload",
                    "name": "Hugging Face Parquet",
                    "encodingFormat": "application/vnd.apache.parquet",
                    "contentUrl": f"{HF_DATASET}/resolve/main/data/train.parquet",
                }],
            },
        ],
    }
    if citation and citation.get("matches_catalog"):
        described = next(node for node in json_ld["@graph"] if node["@type"] == "Dataset")
        described["identifier"] = f"https://doi.org/{citation['doi']}"
        described["alternateName"] = citation["title"]
        described["sameAs"].append(f"{citation['url']}/tree/{citation['revision']}")
    return json_ld


def generate_index_html(
    papers: list[dict[str, Any]],
    topics_ordered: list[dict[str, Any]],
    topic_meta: dict[str, dict[str, str]],
    base_url: str,
    generated_date: str,
    citation: dict[str, Any] | None = None,
) -> str:
    canonical = f"{base_url}/"
    years = sorted({p["year"] for p in papers if p["year"]}, reverse=True)
    year_span = f"{min(years)}–{max(years)}" if years else "Undated"
    doi_count = sum(1 for p in papers if p["doi"])
    with_code = sum(1 for p in papers if p["code_url"])
    with_project = sum(1 for p in papers if p["project_url"])
    json_ld = catalog_graph(papers, topics_ordered, base_url, generated_date, citation)
    dataset_link = ""
    if citation:
        label = "Dataset DOI" if citation.get("matches_catalog") else "Previous edition"
        dataset_link = (f'<a class="endpoint-pill" href="https://doi.org/{esc(citation["doi"])}">'
                        f'{label} {esc(citation["doi"])}</a>')
    website = next(node for node in json_ld["@graph"] if node["@type"] == "WebSite")
    title = website["name"]
    description = website["description"]
    data_links = "\n".join(
        f'  <link rel="item" type="{media}" title="{esc(name)}" href="{path}">'
        for path, name, media in DISTRIBUTIONS
    )

    topic_cards_html = []
    for t in topics_ordered:
        slug = t["slug"]
        topic_cards_html.append(
            f"""<article class="topic-card" data-topic-card="{esc(slug)}">
  <div class="topic-card-top">
    <h3><a href="topics/{slug}.html">{esc(t["name"])}</a></h3>
    <span class="topic-count">{t["count"]} papers</span>
  </div>
  <p class="topic-desc">{esc(t["description"])}</p>
  <div class="topic-card-actions">
    <a href="topics/{slug}.html">Open topic page &rarr;</a>
    <button type="button" class="topic-filter-btn" data-filter-topic="{esc(slug)}">Filter below</button>
  </div>
</article>"""
        )

    topic_options = ['<option value="">All research topics</option>'] + [
        f'<option value="{esc(t["slug"])}">{esc(t["name"])} ({t["count"]})</option>'
        for t in topics_ordered
    ]

    year_options = ['<option value="">All years</option>'] + [
        f'<option value="{y}">{y}</option>' for y in years
    ]
    if any(p["year"] is None for p in papers):
        year_options.append('<option value="undated">Preprint / Undated</option>')

    paper_cards_html = "\n".join(render_paper_card(p, topic_meta, root_prefix="") for p in papers)

    index_js = f"""<script>
(function(){{
  {COPY_HELPER_JS}
  document.addEventListener('click', function(ev){{
    var copyBtn = ev.target.closest('.copy-btn');
    if (copyBtn) {{
      var targetId = copyBtn.getAttribute('data-copy-target');
      var codeEl = targetId ? document.getElementById(targetId) : null;
      if (codeEl) copyTextToClipboard(codeEl.textContent, copyBtn);
      return;
    }}
    var filterBtn = ev.target.closest('[data-filter-topic]');
    if (filterBtn) {{
      var slug = filterBtn.getAttribute('data-filter-topic');
      var topicSel = document.getElementById('filter-topic');
      if (topicSel) {{
        topicSel.value = topicSel.value === slug ? '' : slug;
        applyFilters();
        var papersSec = document.getElementById('papers');
        if (papersSec) papersSec.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }}
    }}
  }});

  var qInput = document.getElementById('filter-q');
  var topicSel = document.getElementById('filter-topic');
  var yearSel = document.getElementById('filter-year');
  var sortSel = document.getElementById('filter-sort');
  var resetBtn = document.getElementById('filter-reset');
  var listEl = document.getElementById('papers-list');
  var countEl = document.getElementById('visible-count');
  var emptyEl = document.getElementById('empty-state');
  if (!listEl) return;

  var cards = Array.prototype.slice.call(listEl.querySelectorAll('.paper-card'));
  var topicCards = Array.prototype.slice.call(document.querySelectorAll('[data-topic-card]'));
  var byline = new Map();
  cards.forEach(function(card) {{
    JSON.parse(card.dataset.authors).forEach(function(name) {{
      if (!byline.has(name)) byline.set(name, new Set());
      byline.get(name).add(card);
    }});
  }});

  function syncFromQuery() {{
    try {{
      var params = new URLSearchParams(window.location.search);
      if (params.get('q') && qInput) qInput.value = params.get('q');
      if (params.get('topic') && topicSel) topicSel.value = params.get('topic');
      if (params.get('year') && yearSel) yearSel.value = params.get('year');
    }} catch(e) {{}}
  }}

  function applyFilters() {{
    var q = (qInput ? qInput.value : '').trim().toLowerCase();
    q = q.replace(/^(?:doi:\\s*|https?:\\/\\/(?:dx\\.)?doi\\.org\\/)/, '');
    if (/^10\\.\\d+\\//.test(q)) q = q.split(/[?#]/)[0];
    var exactAuthor = byline.get(q.replace(/\\s+/g, ' '));
    var arxiv = q.match(/^(?:arxiv:\\s*|https?:\\/\\/arxiv\\.org\\/(?:abs|pdf|html)\\/|10\\.48550\\/arxiv\\.)([0-9]{{4}}\\.[0-9]{{4,5}})(?:v[0-9]+)?(?:\\.pdf)?$/);
    if (arxiv) q = arxiv[1];
    var terms = q ? q.split(/\\s+/).filter(Boolean) : [];
    var topic = topicSel ? topicSel.value : '';
    var year = yearSel ? yearSel.value : '';
    var sortBy = sortSel ? sortSel.value : 'newest';

    topicCards.forEach(function(tc){{
      tc.classList.toggle('is-active', Boolean(topic && tc.getAttribute('data-topic-card') === topic));
    }});

    var visible = [];
    cards.forEach(function(card){{
      var search = card.getAttribute('data-search') || '';
      var cardTopics = (card.getAttribute('data-topics') || '').split(',');
      var cardYear = card.getAttribute('data-year') || '';
      var ok = true;
      if (topic && cardTopics.indexOf(topic) === -1) ok = false;
      if (ok && year && cardYear !== year) ok = false;
      if (ok && exactAuthor) {{
        ok = exactAuthor.has(card);
      }} else if (ok && terms.length) {{
        for (var i = 0; i < terms.length; i++) {{
          if (search.indexOf(terms[i]) === -1) {{ ok = false; break; }}
        }}
      }}
      card.hidden = !ok;
      if (ok) visible.push(card);
    }});

    cards.sort(function(a, b){{
      if (sortBy === 'oldest') {{
        var da = a.getAttribute('data-date') || '9999-99-99';
        var db = b.getAttribute('data-date') || '9999-99-99';
        if (da !== db) return da < db ? -1 : 1;
        return Number(b.getAttribute('data-index')) - Number(a.getAttribute('data-index'));
      }}
      if (sortBy === 'title') {{
        return (a.getAttribute('data-title') || '').localeCompare(b.getAttribute('data-title') || '');
      }}
      var da2 = a.getAttribute('data-date') || '0000-00-00';
      var db2 = b.getAttribute('data-date') || '0000-00-00';
      if (da2 !== db2) return da2 > db2 ? -1 : 1;
      return Number(a.getAttribute('data-index')) - Number(b.getAttribute('data-index'));
    }});
    cards.forEach(function(card){{ listEl.appendChild(card); }});

    if (countEl) countEl.textContent = 'Showing ' + visible.length + ' of ' + cards.length + ' papers';
    if (emptyEl) emptyEl.hidden = visible.length > 0;
  }}

  if (qInput) qInput.addEventListener('input', applyFilters);
  if (topicSel) topicSel.addEventListener('change', applyFilters);
  if (yearSel) yearSel.addEventListener('change', applyFilters);
  if (sortSel) sortSel.addEventListener('change', applyFilters);
  if (resetBtn) {{
    resetBtn.addEventListener('click', function(){{
      if (qInput) qInput.value = '';
      if (topicSel) topicSel.value = '';
      if (yearSel) yearSel.value = '';
      if (sortSel) sortSel.value = 'newest';
      applyFilters();
    }});
  }}

  syncFromQuery();
  applyFilters();
}})();
</script>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(AUTHOR_PROFILE["name"])}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" type="application/atom+xml" title="{esc(AUTHOR_PROFILE["name"])} Publications Atom Feed" href="feed.xml">
  <link rel="alternate" type="application/json" title="Structured Papers JSON API" href="api/v1/papers.json">
  <link rel="alternate" type="application/x-bibtex" title="Original BibTeX" href="CITEME.bib">
  <link rel="alternate" type="text/plain" title="Agent index" href="llms.txt">
  <link rel="describedby" type="application/ld+json" href="dataset.jsonld">
  <link rel="describedby" type="application/json" href="datapackage.json">
  <link rel="service-desc" type="application/json" href="openapi.json">
  <link rel="type" href="https://schema.org/Dataset">
  <link rel="type" href="https://schema.org/AboutPage">
  <link rel="author" href="{esc(AUTHOR_PROFILE['orcid'])}">
{data_links}
  <link rel="license" href="{DATA_LICENSE}">
  <link rel="stylesheet" href="style.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{esc(AUTHOR_PROFILE["name"])} Citation Index">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:creator" content="{esc(AUTHOR_PROFILE["handle"])}">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <script type="application/ld+json">
{render_json_ld(json_ld)}
  </script>
</head>
<body>
{render_header(root_prefix="")}
<main id="main-content">
  <section class="hero">
    <div class="container">
      <p class="hero-eyebrow">Research bibliography · {esc(year_span)}</p>
      <h1>{esc(AUTHOR_PROFILE["name"])} — AI Research &amp; Citations</h1>
      <p class="hero-lead">
        Search {len(papers)} papers on AI agents, benchmarks, multimodal learning and retrieval.
        Each record includes the full byline, abstract, source links and original BibTeX.
        The collection also includes work by collaborators.
      </p>
      <div class="profile-links">
        <a class="btn btn-primary" href="CITEME.bib">Download CITEME.bib</a>
        <a class="btn" href="{esc(AUTHOR_PROFILE["url"])}" rel="noopener">yuxuan.world</a>
        <a class="btn" href="{REPO_URL}" rel="noopener">GitHub</a>
        <a class="btn" href="{HF_DATASET}" rel="noopener">Hugging Face dataset</a>
        <a class="btn" href="{REPO_URL}/blob/main/README.zh-CN.md" lang="zh-Hans">中文指南</a>
        <a class="btn" href="{esc(AUTHOR_PROFILE["twitter"])}" rel="noopener">X ({esc(AUTHOR_PROFILE["handle"])})</a>
      </div>

      <div class="stats-grid" aria-label="Catalog statistics">
        <div class="stat-card">
          <div class="stat-value">{len(papers)}</div>
          <div class="stat-label">Indexed Publications</div>
        </div>
        <div class="stat-card">
          <div class="stat-value">{with_project}</div>
          <div class="stat-label">Project Pages</div>
        </div>
        <div class="stat-card">
          <div class="stat-value">{len(topics_ordered)}</div>
          <div class="stat-label">Research Themes</div>
        </div>
        <div class="stat-card">
          <div class="stat-value">{doi_count}</div>
          <div class="stat-label">Papers with DOIs</div>
        </div>
        <div class="stat-card">
          <div class="stat-value">{with_code}</div>
          <div class="stat-label">Papers with Code</div>
        </div>
      </div>

      <div class="endpoints-banner" role="region" aria-label="Machine-readable endpoints">
        <p class="endpoints-title">Download data and tools</p>
        <div class="endpoints-links">
          <a class="endpoint-pill" href="llms.txt">llms.txt</a>
          <a class="endpoint-pill" href="llms-full.txt">llms-full.txt</a>
          <a class="endpoint-pill" href="api/v1/papers.json">JSON API</a>
          <a class="endpoint-pill" href="papers.jsonl">JSONL</a>
          <a class="endpoint-pill" href="exports/papers.csv">CSV</a>
          <a class="endpoint-pill" href="exports/papers.csl.json">CSL-JSON</a>
          <a class="endpoint-pill" href="exports/papers.ris">RIS</a>
          <a class="endpoint-pill" href="cleaned.bib">Enriched BibTeX</a>
          <a class="endpoint-pill" href="papers.sqlite">SQLite</a>
          <a class="endpoint-pill" href="{HF_DATASET}/resolve/main/data/train.parquet">Parquet</a>
          <a class="endpoint-pill" href="CITATION.cff">Cite this catalog</a>
          {dataset_link}
          <a class="endpoint-pill" href="datapackage.json">Data Package</a>
          <a class="endpoint-pill" href="exports/papers.ttl">RDF</a>
          <a class="endpoint-pill" href="citation-ro-crate.zip">Research ZIP</a>
          <a class="endpoint-pill" href="openapi.json">OpenAPI</a>
          <a class="endpoint-pill" href="{MCP_APP}">Remote MCP</a>
          <a class="endpoint-pill" href="server.json">MCP manifest</a>
          <a class="endpoint-pill" href="{REPO_URL}/releases/latest">Offline packages</a>
          <a class="endpoint-pill" href="SHA256SUMS">Checksums</a>
          <a class="endpoint-pill" href="dataset.jsonld">JSON-LD</a>
          <a class="endpoint-pill" href="LICENSE-DATA">CC0 metadata</a>
        </div>
      </div>
    </div>
  </section>

  <section id="topics" class="section">
    <div class="container">
      <div class="section-header">
        <h2 class="section-title">Research Themes</h2>
        <span class="section-meta">{len(topics_ordered)} curated topic collections</span>
      </div>
      <div class="topics-grid">
        {"".join(topic_cards_html)}
      </div>
    </div>
  </section>

  <section id="papers" class="section">
    <div class="container">
      <div class="section-header">
        <h2 class="section-title">All Publications</h2>
        <span class="section-meta" id="visible-count">Showing {len(papers)} of {len(papers)} papers</span>
      </div>

      <div class="filter-bar" role="search" aria-label="Filter publications">
        <div class="filter-field">
          <label for="filter-q">Search title, author, citekey, abstract</label>
          <input id="filter-q" type="search" placeholder="e.g. WebsiteBench, RewardHarness, GRPO, arXiv:2612..." autocomplete="off">
        </div>
        <div class="filter-field">
          <label for="filter-topic">Topic</label>
          <select id="filter-topic">
            {"".join(topic_options)}
          </select>
        </div>
        <div class="filter-field">
          <label for="filter-year">Year</label>
          <select id="filter-year">
            {"".join(year_options)}
          </select>
        </div>
        <div class="filter-field">
          <label for="filter-sort">Sort</label>
          <select id="filter-sort">
            <option value="newest">Newest first</option>
            <option value="oldest">Oldest first</option>
            <option value="title">Title (A–Z)</option>
          </select>
        </div>
      </div>

      <div class="filter-status">
        <span>All {len(papers)} entries are statically rendered in HTML and accessible without JavaScript.</span>
        <button type="button" id="filter-reset" class="btn btn-sm">Reset filters</button>
      </div>

      <div id="papers-list" class="papers-list">
{paper_cards_html}
      </div>

      <div id="empty-state" class="empty-state" hidden>
        No publications match the current filter. Try clearing the search box or switching topics.
      </div>
    </div>
  </section>
</main>
{render_footer(root_prefix="", generated_date=generated_date, total_papers=len(papers))}
{THEME_SCRIPT}
{index_js}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Individual Paper Pages (docs/papers/<citekey>.html)
# ---------------------------------------------------------------------------


def find_related_papers(
    target: dict[str, Any],
    all_papers: list[dict[str, Any]],
    limit: int = 6,
) -> list[dict[str, Any]]:
    """Select related papers sharing topics (and categories) to build internal crawl graph."""
    target_topics = set(target["topics"])
    target_cats = set(target["categories"])
    scored: list[tuple[int, int, str, dict[str, Any]]] = []
    for cand in all_papers:
        if cand["citekey"] == target["citekey"]:
            continue
        shared_topics = len(target_topics & set(cand["topics"]))
        if shared_topics == 0:
            continue
        shared_cats = len(target_cats & set(cand["categories"]))
        date_str = cand["published_ymd"] or (f"{cand['year']:04d}-00-00" if cand["year"] else "0000-00-00")
        scored.append((shared_topics, shared_cats, date_str, cand))
    scored.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
    return [item[3] for item in scored[:limit]]


def generate_paper_html(
    paper: dict[str, Any],
    all_papers: list[dict[str, Any]],
    topic_meta: dict[str, dict[str, str]],
    base_url: str,
    generated_date: str,
) -> str:
    canonical = paper["portal_url"]
    scholar_pub_date = format_scholar_date(paper["published_ymd"], paper["year"])
    scholar_online_date = format_scholar_date(paper["published_ymd"], None)
    dc_date = paper["published_ymd"] or (str(paper["year"]) if paper["year"] else "")
    first_page, last_page = parse_pages(paper["pages"])

    # Google Scholar / Highwire Press meta tags
    scholar_tags: list[str] = [
        f'  <meta name="citation_title" content="{esc(paper["title"])}">',
    ]
    for author in paper["authors"]:
        scholar_tags.append(f'  <meta name="citation_author" content="{esc(author)}">')
    if scholar_pub_date:
        scholar_tags.append(f'  <meta name="citation_publication_date" content="{esc(scholar_pub_date)}">')
    if scholar_online_date:
        scholar_tags.append(f'  <meta name="citation_online_date" content="{esc(scholar_online_date)}">')
    if paper["arxiv_id"]:
        scholar_tags.append(f'  <meta name="citation_arxiv_id" content="{esc(paper["arxiv_id"])}">')
    if paper["abstract"]:
        scholar_tags.append(f'  <meta name="citation_abstract" content="{esc(paper["abstract"])}">')
    # Scholar requires a local PDF alongside the abstract. External PDFs
    # remain available as ordinary links and in the structured record.
    if paper["pdf_url"] and paper["pdf_url"].rsplit("/", 1)[0] == canonical.rsplit("/", 1)[0]:
        scholar_tags.append(f'  <meta name="citation_pdf_url" content="{esc(paper["pdf_url"])}">')
    scholar_tags.append(f'  <meta name="citation_abstract_html_url" content="{esc(canonical)}">')
    if paper["doi"]:
        scholar_tags.append(f'  <meta name="citation_doi" content="{esc(paper["doi"])}">')
    if paper["conference_title"]:
        scholar_tags.append(f'  <meta name="citation_conference_title" content="{esc(paper["conference_title"])}">')
    elif paper["journal_title"]:
        scholar_tags.append(f'  <meta name="citation_journal_title" content="{esc(paper["journal_title"])}">')
    if paper["volume"]:
        scholar_tags.append(f'  <meta name="citation_volume" content="{esc(paper["volume"])}">')
    if first_page:
        scholar_tags.append(f'  <meta name="citation_firstpage" content="{esc(first_page)}">')
    if last_page:
        scholar_tags.append(f'  <meta name="citation_lastpage" content="{esc(last_page)}">')
    if paper["organization"]:
        scholar_tags.append(f'  <meta name="citation_publisher" content="{esc(paper["organization"])}">')
    if paper["keywords"]:
        scholar_tags.append(f'  <meta name="citation_keywords" content="{esc("; ".join(paper["keywords"]))}">')

    # Dublin Core meta tags
    dc_tags: list[str] = [
        f'  <meta name="DC.title" content="{esc(paper["title"])}">',
    ]
    for author in paper["authors"]:
        dc_tags.append(f'  <meta name="DC.creator" content="{esc(author)}">')
    if dc_date:
        dc_tags.append(f'  <meta name="DC.date" content="{esc(dc_date)}">')
    dc_tags.append(f'  <meta name="DC.identifier" content="{esc(canonical)}">')
    if paper["arxiv_id"]:
        dc_tags.append(f'  <meta name="DC.identifier" content="arXiv:{esc(paper["arxiv_id"])}">')
    if paper["doi"]:
        dc_tags.append(f'  <meta name="DC.identifier" content="doi:{esc(paper["doi"])}">')
    dc_tags.append(f'  <meta name="DC.description" content="{esc(paper["abstract"] or paper["meta_description"])}">')
    dc_tags.append('  <meta name="DC.type" content="Text">')
    dc_tags.append('  <meta name="DC.language" content="en">')

    # Schema.org ScholarlyArticle JSON-LD
    author_entities = []
    for name in paper["authors"]:
        person: dict[str, Any] = {"@type": "Person", "name": name}
        if is_primary_author(name) or (
            name == "Julian Zhang" and paper["citekey"] in {"zheng2026emoreward", "du2026rsi"}
        ):
            person["url"] = AUTHOR_PROFILE["url"]
            person["sameAs"] = AUTHOR_PROFILE["same_as"]
        author_entities.append(person)

    identifiers: list[dict[str, str]] = [
        {"@type": "PropertyValue", "propertyID": "BibTeX Citekey", "value": paper["citekey"]},
    ]
    if paper["arxiv_id"]:
        identifiers.append({"@type": "PropertyValue", "propertyID": "arXiv", "value": f"arXiv:{paper['arxiv_id']}"})
    if paper["doi"]:
        identifiers.append({"@type": "PropertyValue", "propertyID": "DOI", "value": paper["doi"]})

    scholarly_ld: dict[str, Any] = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "@id": f"{canonical}#article",
        "headline": paper["title"],
        "name": paper["title"],
        "author": author_entities,
        "identifier": identifiers,
        "url": canonical,
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
        "inLanguage": "en",
        "keywords": paper["keywords"],
        "isPartOf": {
            "@type": "DataCatalog",
            "name": f"{AUTHOR_PROFILE['name']} Research Publication & Citation Catalog",
            "url": f"{base_url}/",
        },
    }
    if dc_date:
        scholarly_ld["datePublished"] = dc_date
    if paper["updated_ymd"]:
        scholarly_ld["dateModified"] = paper["updated_ymd"]
    if paper["abstract"]:
        scholarly_ld["abstract"] = paper["abstract"]
    scholarly_ld["description"] = paper["meta_description"]
    if paper["same_as"]:
        scholarly_ld["sameAs"] = paper["same_as"]
    if paper["pdf_url"]:
        scholarly_ld["encoding"] = {
            "@type": "MediaObject",
            "contentUrl": paper["pdf_url"],
            "encodingFormat": "application/pdf",
        }
    if paper["pages"]:
        scholarly_ld["pagination"] = paper["pages"].replace("--", "–")
    if paper["conference_title"]:
        scholarly_ld["publication"] = {
            "@type": "PublicationEvent",
            "name": paper["venue_display"],
        }

    primary_topic_slug = paper["topics"][0] if paper["topics"] else ""
    primary_topic = topic_meta.get(primary_topic_slug)
    breadcrumb_items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{base_url}/"},
    ]
    if primary_topic:
        breadcrumb_items.append(
            {
                "@type": "ListItem",
                "position": 2,
                "name": primary_topic["name"],
                "item": f"{base_url}/topics/{primary_topic['slug']}.html",
            }
        )
        breadcrumb_items.append(
            {"@type": "ListItem", "position": 3, "name": paper["title"], "item": canonical}
        )
    else:
        breadcrumb_items.append(
            {"@type": "ListItem", "position": 2, "name": paper["title"], "item": canonical}
        )

    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": breadcrumb_items,
    }

    # Action buttons
    action_buttons: list[str] = []
    if paper["abs_url"]:
        action_buttons.append(f'<a class="btn btn-primary" href="{esc(paper["abs_url"])}" rel="noopener">{esc(paper["source_label"])}</a>')
    if paper["publication_url"] and paper["publication_url"] != paper["abs_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["publication_url"])}" rel="noopener">Published version</a>')
    if paper["openalex_id"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["openalex_id"])}" rel="noopener">OpenAlex</a>')
    if paper["pdf_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["pdf_url"])}" rel="noopener">Download PDF</a>')
    if paper["html_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["html_url"])}" rel="noopener">arXiv HTML</a>')
    if paper["project_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["project_url"])}" rel="noopener">Project Page</a>')
    if paper["code_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["code_url"])}" rel="noopener">Source Code</a>')
    if paper["hf_url"]:
        action_buttons.append(f'<a class="btn" href="{esc(paper["hf_url"])}" rel="noopener">Hugging Face</a>')
    for extra in paper["extra_urls"]:
        host = urlparse(extra).netloc or "Link"
        action_buttons.append(f'<a class="btn" href="{esc(extra)}" rel="noopener">{esc(host)}</a>')
    action_buttons.append(f'<a class="btn" href="{esc(paper["citekey"])}.md">Markdown (.md)</a>')
    action_buttons.append(f'<a class="btn" href="{esc(paper["citekey"])}.bib">BibTeX (.bib)</a>')
    action_buttons.append(f'<a class="btn" href="../api/v1/papers/{esc(paper["citekey"])}.json">JSON</a>')
    action_buttons.append('<a class="btn" href="../CITEME.bib">Full CITEME.bib</a>')

    # Badges
    badges = []
    if paper["year"]:
        badges.append(f'<span class="badge badge-year">{paper["year"]}</span>')
    badges.append(f'<span class="badge badge-key">{esc(paper["citekey"])}</span>')
    if paper["accepted_venue"]:
        badges.append(f'<span class="badge badge-venue">{esc(paper["accepted_venue"])}</span>')
    elif paper["venue_display"] and not paper["venue_display"].lower().startswith("arxiv preprint"):
        badges.append(f'<span class="badge badge-venue">{esc(paper["venue_display"])}</span>')
    if paper["arxiv_id"]:
        badges.append(f'<span class="badge badge-arxiv">arXiv:{esc(paper["arxiv_id"])}</span>')
    for cat in paper["categories"]:
        badges.append(f'<span class="badge">{esc(cat)}</span>')

    # Metadata grid cells
    meta_cells: list[str] = [
        f'<div><div class="meta-item-label">BibTeX Citekey</div><div class="meta-item-value"><code>{esc(paper["citekey"])}</code></div></div>',
        f'<div><div class="meta-item-label">Publication Date</div><div class="meta-item-value">{esc(format_human_date(paper["published_ymd"], paper["year"]))}</div></div>',
        f'<div><div class="meta-item-label">Venue</div><div class="meta-item-value">{esc(paper["venue_display"] or paper["venue_bib"] or "Preprint")}</div></div>',
    ]
    if paper["arxiv_id"]:
        meta_cells.append(
            f'<div><div class="meta-item-label">arXiv Identifier</div><div class="meta-item-value"><a href="{esc(paper["abs_url"])}" rel="noopener">arXiv:{esc(paper["arxiv_id"])}</a></div></div>'
        )
    if paper["doi"]:
        meta_cells.append(
            f'<div><div class="meta-item-label">DOI</div><div class="meta-item-value"><a href="https://doi.org/{esc(paper["doi"])}" rel="noopener">{esc(paper["doi"])}</a></div></div>'
        )
    if paper["pages"]:
        meta_cells.append(
            f'<div><div class="meta-item-label">Pages</div><div class="meta-item-value">{esc(paper["pages"].replace("--", "–"))}</div></div>'
        )
    if paper["organization"]:
        meta_cells.append(
            f'<div><div class="meta-item-label">Publisher</div><div class="meta-item-value">{esc(paper["organization"])}</div></div>'
        )
    if paper["comment"]:
        meta_cells.append(
            f'<div><div class="meta-item-label">Notes</div><div class="meta-item-value">{esc(paper["comment"])}</div></div>'
        )

    # Abstract block
    if paper["abstract"]:
        abstract_html = f'<div class="abstract-box"><p>{esc(paper["abstract"])}</p></div>'
    else:
        abstract_html = (
            f'<div class="abstract-box"><p>{esc(paper["meta_description"])} '
            f'Full bibliographic record verified from <code>CITEME.bib</code>.</p></div>'
        )

    # Topic pills
    topic_pills = "".join(
        f'<a class="topic-pill" href="../topics/{slug}.html">{esc(topic_meta[slug]["name"])}</a>'
        for slug in paper["topics"]
        if slug in topic_meta
    )

    # Related papers
    related = find_related_papers(paper, all_papers, limit=6)
    related_cards = []
    for rel in related:
        rel_date = format_human_date(rel["published_ymd"], rel["year"])
        rel_meta_parts = [rel["citekey"], rel_date]
        if rel["arxiv_id"]:
            rel_meta_parts.append(f"arXiv:{rel['arxiv_id']}")
        related_cards.append(
            f"""<article class="related-card">
  <div class="related-meta">{esc(" · ".join(rel_meta_parts))}</div>
  <h3><a href="{esc(rel["citekey"])}.html">{esc(rel["title"])}</a></h3>
  <p class="paper-authors" style="margin:0;font-size:0.83rem;">{highlight_authors_html(rel["authors"], has_et_al=rel["has_et_al"], limit=4)}</p>
</article>"""
        )

    breadcrumb_nav = ['<a href="../index.html">Home</a>']
    if primary_topic:
        breadcrumb_nav.append('<span class="breadcrumb-sep">/</span>')
        breadcrumb_nav.append(f'<a href="../topics/{primary_topic["slug"]}.html">{esc(primary_topic["name"])}</a>')
    breadcrumb_nav.append('<span class="breadcrumb-sep">/</span>')
    breadcrumb_nav.append(f'<span aria-current="page">{esc(paper["citekey"])}</span>')

    og_article_meta = []
    if dc_date:
        og_article_meta.append(f'  <meta property="article:published_time" content="{esc(dc_date)}">')
    for author in paper["authors"][:10]:
        og_article_meta.append(f'  <meta property="article:author" content="{esc(author)}">')

    paper_js = f"""<script>
(function(){{
  {COPY_HELPER_JS}
  document.addEventListener('click', function(ev){{
    var btn = ev.target.closest('.copy-btn');
    if (btn) {{
      var targetId = btn.getAttribute('data-copy-target');
      var el = targetId ? document.getElementById(targetId) : null;
      if (el) copyTextToClipboard(el.textContent, btn);
      return;
    }}
    var tab = ev.target.closest('[data-tab-target]');
    if (tab) {{
      var panelId = tab.getAttribute('data-tab-target');
      var tabs = document.querySelectorAll('[data-tab-target]');
      tabs.forEach(function(t){{
        var isCurrent = t === tab;
        t.setAttribute('aria-selected', isCurrent ? 'true' : 'false');
        var p = document.getElementById(t.getAttribute('data-tab-target'));
        if (p) p.hidden = !isCurrent;
      }});
    }}
  }});
  // Progressive enhancement: collapse enriched tab initially only when JS is active
  var enrichedPanel = document.getElementById('panel-bibtex-enriched');
  if (enrichedPanel) enrichedPanel.hidden = true;
}})();
</script>"""

    page_title = f"{paper['title']} ({paper['citekey']}) — {AUTHOR_PROFILE['name']}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(paper["meta_description"])}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" type="application/json" title="Paper metadata" href="../api/v1/papers/{esc(paper["citekey"])}.json">
  <link rel="alternate" type="text/markdown" title="Markdown version ({esc(paper["citekey"])}.md)" href="{esc(paper["citekey"])}.md">
  <link rel="alternate" type="application/x-bibtex" title="BibTeX entry ({esc(paper["citekey"])}.bib)" href="{esc(paper["citekey"])}.bib">
  <link rel="alternate" type="application/atom+xml" title="{esc(AUTHOR_PROFILE["name"])} Publications Atom Feed" href="../feed.xml">
  <link rel="alternate" type="application/rss+xml" title="{esc(AUTHOR_PROFILE["name"])} Publications RSS Feed" href="../rss.xml">
  <link rel="stylesheet" href="../style.css">
  <!-- Google Scholar / Highwire Press Metadata -->
{chr(10).join(scholar_tags)}
  <!-- Dublin Core Metadata -->
{chr(10).join(dc_tags)}
  <!-- OpenGraph & Twitter Cards -->
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="{esc(AUTHOR_PROFILE["name"])} Citation Index">
  <meta property="og:title" content="{esc(paper["title"])}">
  <meta property="og:description" content="{esc(paper["meta_description"])}">
  <meta property="og:url" content="{esc(canonical)}">
{chr(10).join(og_article_meta)}
  <meta name="twitter:card" content="summary">
  <meta name="twitter:creator" content="{esc(AUTHOR_PROFILE["handle"])}">
  <meta name="twitter:title" content="{esc(paper["title"])}">
  <meta name="twitter:description" content="{esc(paper["meta_description"])}">
  <script type="application/ld+json">
{render_json_ld(scholarly_ld)}
  </script>
  <script type="application/ld+json">
{render_json_ld(breadcrumb_ld)}
  </script>
</head>
<body>
{render_header(root_prefix="../")}
<main id="main-content" class="container container-narrow">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    {"".join(breadcrumb_nav)}
  </nav>

  <article>
    <header class="paper-detail-header">
      <div class="paper-badges">{"".join(badges)}</div>
      <h1 class="paper-detail-title">{esc(paper["title"])}</h1>
      <p class="paper-detail-authors">{highlight_authors_html(paper["authors"], has_et_al=paper["has_et_al"], limit=None)}</p>
      <div class="meta-table">
        {"".join(meta_cells)}
      </div>
      <div class="paper-actions">
        {"".join(action_buttons)}
      </div>
    </header>

    <section class="detail-section" aria-labelledby="abstract-heading">
      <h2 id="abstract-heading">Abstract</h2>
      {abstract_html}
    </section>

    <section class="detail-section" aria-labelledby="topics-heading">
      <h2 id="topics-heading">Research Topics</h2>
      <div class="topic-pills">{topic_pills}</div>
    </section>

    <section class="detail-section" aria-labelledby="bibtex-heading">
      <h2 id="bibtex-heading">BibTeX Citation</h2>
      <div class="bibtex-tabs" role="tablist" aria-label="BibTeX format tabs">
        <button type="button" class="tab-btn" role="tab" aria-selected="true" aria-controls="panel-bibtex-exact" data-tab-target="panel-bibtex-exact">Canonical BibTeX (CITEME.bib)</button>
        <button type="button" class="tab-btn" role="tab" aria-selected="false" aria-controls="panel-bibtex-enriched" data-tab-target="panel-bibtex-enriched">Enriched BibTeX (Full Authors &amp; URLs)</button>
      </div>

      <div id="panel-bibtex-exact" class="bibtex-panel" role="tabpanel">
        <div class="bibtex-panel-bar">
          <span class="bibtex-panel-title">Exact CITEME.bib entry · {esc(paper["citekey"])}</span>
          <button type="button" class="btn btn-sm copy-btn" data-copy-target="bibtex-exact">Copy BibTeX</button>
        </div>
        <pre class="code-block"><code id="bibtex-exact">{esc(paper["bibtex"])}</code></pre>
      </div>

      <div id="panel-bibtex-enriched" class="bibtex-panel" role="tabpanel">
        <div class="bibtex-panel-bar">
          <span class="bibtex-panel-title">Enriched BibTeX (eprint, URL, full authors) · {esc(paper["citekey"])}</span>
          <button type="button" class="btn btn-sm copy-btn" data-copy-target="bibtex-enriched">Copy Enriched BibTeX</button>
        </div>
        <pre class="code-block"><code id="bibtex-enriched">{esc(paper["bibtex_enriched"])}</code></pre>
      </div>
    </section>

    <section class="detail-section" aria-labelledby="related-heading">
      <h2 id="related-heading">Related Papers in Same Topic</h2>
      <div class="related-grid">
        {"".join(related_cards)}
      </div>
    </section>
  </article>
</main>
{render_footer(root_prefix="../", generated_date=generated_date, total_papers=len(all_papers))}
{THEME_SCRIPT}
{paper_js}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Topic Collection Pages (docs/topics/<slug>.html)
# ---------------------------------------------------------------------------


def generate_topic_html(
    topic: dict[str, Any],
    topic_papers: list[dict[str, Any]],
    topics_ordered: list[dict[str, Any]],
    topic_meta: dict[str, dict[str, str]],
    total_papers: int,
    base_url: str,
    generated_date: str,
) -> str:
    slug = topic["slug"]
    canonical = f"{base_url}/topics/{slug}.html"
    page_title = f"{topic['name']} — {AUTHOR_PROFILE['name']} Publications"
    description = (
        f"{topic['description']} Browse {len(topic_papers)} publications curated by {AUTHOR_PROFILE['name']} "
        f"with verified abstracts, links, and BibTeX citations."
    ).strip()

    collection_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": f"{canonical}#collection",
        "name": page_title,
        "description": description,
        "url": canonical,
        "inLanguage": "en",
        "isPartOf": {
            "@type": "WebSite",
            "name": f"{AUTHOR_PROFILE['name']} — Research Publications & Citation Index",
            "url": f"{base_url}/",
        },
        "about": {
            "@type": "Thing",
            "name": topic["name"],
            "description": topic["description"],
        },
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(topic_papers),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "url": p["portal_url"],
                    "name": p["title"],
                }
                for idx, p in enumerate(topic_papers, start=1)
            ],
        },
    }

    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{base_url}/"},
            {"@type": "ListItem", "position": 2, "name": topic["name"], "item": canonical},
        ],
    }

    other_topic_links = "".join(
        f'<a class="topic-pill" href="{t["slug"]}.html">{esc(t["name"])} ({t["count"]})</a>'
        for t in topics_ordered
        if t["slug"] != slug
    )

    cards_html = "\n".join(render_paper_card(p, topic_meta, root_prefix="../") for p in topic_papers)

    copy_js = f"""<script>
(function(){{
  {COPY_HELPER_JS}
  document.addEventListener('click', function(ev){{
    var btn = ev.target.closest('.copy-btn');
    if (!btn) return;
    var targetId = btn.getAttribute('data-copy-target');
    var el = targetId ? document.getElementById(targetId) : null;
    if (el) copyTextToClipboard(el.textContent, btn);
  }});
}})();
</script>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="alternate" type="application/atom+xml" title="{esc(AUTHOR_PROFILE["name"])} Publications Atom Feed" href="../feed.xml">
  <link rel="alternate" type="application/rss+xml" title="{esc(AUTHOR_PROFILE["name"])} Publications RSS Feed" href="../rss.xml">
  <link rel="stylesheet" href="../style.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{esc(AUTHOR_PROFILE["name"])} Citation Index">
  <meta property="og:title" content="{esc(page_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:creator" content="{esc(AUTHOR_PROFILE["handle"])}">
  <meta name="twitter:title" content="{esc(page_title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <script type="application/ld+json">
{render_json_ld(collection_ld)}
  </script>
  <script type="application/ld+json">
{render_json_ld(breadcrumb_ld)}
  </script>
</head>
<body>
{render_header(root_prefix="../")}
<main id="main-content" class="container">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../index.html">Home</a>
    <span class="breadcrumb-sep">/</span>
    <a href="../index.html#topics">Topics</a>
    <span class="breadcrumb-sep">/</span>
    <span aria-current="page">{esc(topic["name"])}</span>
  </nav>

  <section class="hero" style="padding-top:0.75rem;">
    <p class="hero-eyebrow">Research Topic Collection · {len(topic_papers)} Papers</p>
    <h1>{esc(topic["name"])}</h1>
    <p class="hero-lead">{esc(topic["description"])}</p>
    {f'<p class="paper-abstract-snippet" style="max-width:74ch;">{esc(topic["overview"])}</p>' if topic.get("overview") and topic["overview"] != topic["description"] else ""}
    <div class="topic-pills" aria-label="Other research topics">
      <a class="topic-pill" href="../index.html">&larr; All {total_papers} Papers</a>
      {other_topic_links}
    </div>
  </section>

  <section class="section">
    <div class="section-header">
      <h2 class="section-title">Papers in {esc(topic["name"])}</h2>
      <span class="section-meta">{len(topic_papers)} publications sorted newest first</span>
    </div>
    <div class="papers-list">
{cards_html}
    </div>
  </section>
</main>
{render_footer(root_prefix="../", generated_date=generated_date, total_papers=total_papers)}
{THEME_SCRIPT}
{copy_js}
</body>
</html>
"""


def generate_topics_index_html(
    topics_ordered: list[dict[str, Any]],
    total_papers: int,
    base_url: str,
    generated_date: str,
) -> str:
    canonical = f"{base_url}/topics/"
    page_title = f"Research Topics — {AUTHOR_PROFILE['name']} Publications"
    description = (
        f"Explore {len(topics_ordered)} research themes covering {total_papers} publications "
        f"curated by {AUTHOR_PROFILE['name']}."
    )

    collection_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": f"{canonical}#topics",
        "name": page_title,
        "description": description,
        "url": canonical,
        "inLanguage": "en",
        "isPartOf": {
            "@type": "WebSite",
            "name": f"{AUTHOR_PROFILE['name']} — Research Publications & Citation Index",
            "url": f"{base_url}/",
        },
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(topics_ordered),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "url": f"{base_url}/topics/{t['slug']}.html",
                    "name": t["name"],
                }
                for idx, t in enumerate(topics_ordered, start=1)
            ],
        },
    }

    cards = "".join(
        f"""<article class="topic-card">
  <div class="topic-card-top">
    <h3><a href="{t['slug']}.html">{esc(t['name'])}</a></h3>
    <span class="topic-count">{t['count']} papers</span>
  </div>
  <p class="topic-desc">{esc(t['description'])}</p>
  <div class="topic-card-actions">
    <a href="{t['slug']}.html">Browse {t['count']} papers &rarr;</a>
  </div>
</article>"""
        for t in topics_ordered
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="stylesheet" href="../style.css">
  <script type="application/ld+json">
{render_json_ld(collection_ld)}
  </script>
</head>
<body>
{render_header(root_prefix="../")}
<main id="main-content" class="container">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../index.html">Home</a>
    <span class="breadcrumb-sep">/</span>
    <span aria-current="page">Topics</span>
  </nav>
  <section class="hero" style="padding-top:0.75rem;">
    <p class="hero-eyebrow">Topic Directory · {len(topics_ordered)} Themes</p>
    <h1>Research Topics</h1>
    <p class="hero-lead">{esc(description)}</p>
  </section>
  <section class="section">
    <div class="topics-grid">
      {cards}
    </div>
  </section>
</main>
{render_footer(root_prefix="../", generated_date=generated_date, total_papers=total_papers)}
{THEME_SCRIPT}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Robots.txt, Sitemap.xml, Atom 1.0 Feed, JSON API Endpoints
# ---------------------------------------------------------------------------


def generate_robots_txt(base_url: str) -> str:
    lines = [
        "# Yuxuan Zhang — Research Publications & Citation Index",
        "# All search engines, scholarly indexers, and AI crawlers are explicitly welcomed.",
        f"# LLM-friendly index: {base_url}/llms.txt",
        f"# Full LLM corpus:    {base_url}/llms-full.txt",
        f"# Structured JSON:    {base_url}/api/v1/papers.json",
        f"# Canonical BibTeX:   {base_url}/CITEME.bib",
        "",
        "User-agent: *",
        "Allow: /",
        "",
    ]
    for bot in AI_AND_SEARCH_BOTS:
        lines.append(f"User-agent: {bot}")
        lines.append("Allow: /")
        lines.append("")
    lines.append(f"Sitemap: {base_url}/sitemap.xml")
    lines.append("")
    return "\n".join(lines)


def generate_sitemap_xml(
    papers: list[dict[str, Any]],
    topics_ordered: list[dict[str, Any]],
    base_url: str,
    generated_date: str,
) -> str:
    urlset = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")

    def add_url(loc: str, lastmod: str, changefreq: str, priority: str) -> None:
        u = ET.SubElement(urlset, "url")
        ET.SubElement(u, "loc").text = loc
        ET.SubElement(u, "lastmod").text = lastmod
        ET.SubElement(u, "changefreq").text = changefreq
        ET.SubElement(u, "priority").text = priority

    add_url(f"{base_url}/", generated_date, "weekly", "1.0")
    add_url(f"{base_url}/topics/", generated_date, "weekly", "0.8")

    for t in topics_ordered:
        add_url(f"{base_url}/topics/{t['slug']}.html", generated_date, "weekly", "0.8")

    for p in papers:
        # The catalog page was updated with this release, even for older publications.
        lastmod = generated_date
        add_url(p["portal_url"], lastmod, "monthly", "0.9")
        add_url(f"{base_url}/papers/{p['citekey']}.md", lastmod, "monthly", "0.8")
        add_url(f"{base_url}/papers/{p['citekey']}.bib", lastmod, "monthly", "0.7")
        add_url(f"{base_url}/api/v1/papers/{p['citekey']}.json", lastmod, "monthly", "0.7")

    # Machine-readable endpoints
    for path in (
        "CITATION.cff", "dataset.jsonld", "papers.sqlite", "exports/papers.csv", ".well-known/mcp.json",
        "datapackage.json", "exports/papers.ttl", "citation-ro-crate.zip", "openapi.json", "README.zh-CN.md",
        ".well-known/agent-skills/index.json", ".well-known/agent-skills/yuxuan-citations/SKILL.md",
    ):
        add_url(f"{base_url}/{path}", generated_date, "monthly", "0.7")
    add_url(f"{base_url}/llms.txt", generated_date, "weekly", "0.9")
    add_url(f"{base_url}/.well-known/llms.txt", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/.well-known/ai-citation.json", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/llms-full.txt", generated_date, "weekly", "0.9")
    add_url(f"{base_url}/CITEME.bib", generated_date, "weekly", "0.9")
    add_url(f"{base_url}/cleaned.bib", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/papers.jsonl", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/codemeta.json", generated_date, "monthly", "0.7")
    add_url(f"{base_url}/server.json", generated_date, "monthly", "0.7")
    add_url(f"{base_url}/exports/papers.csl.json", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/exports/papers.ris", generated_date, "weekly", "0.7")
    add_url(f"{base_url}/exports/papers.yaml", generated_date, "weekly", "0.7")
    add_url(f"{base_url}/api/v1/papers.json", generated_date, "weekly", "0.8")
    add_url(f"{base_url}/api/v1/topics.json", generated_date, "weekly", "0.7")
    add_url(f"{base_url}/feed.xml", generated_date, "weekly", "0.7")
    add_url(f"{base_url}/rss.xml", generated_date, "weekly", "0.7")

    ET.indent(urlset, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(urlset, encoding="unicode") + "\n"


def generate_atom_feed(
    papers: list[dict[str, Any]],
    topic_meta: dict[str, dict[str, str]],
    base_url: str,
    generated_ts: str,
) -> str:
    atom_ns = "http://www.w3.org/2005/Atom"
    feed = ET.Element("feed", xmlns=atom_ns)

    ET.SubElement(feed, "id").text = f"{base_url}/feed.xml"
    ET.SubElement(feed, "title").text = f"{AUTHOR_PROFILE['name']} — Research Publications & Citations"
    ET.SubElement(feed, "subtitle").text = (
        f"Latest papers, verified abstracts, and canonical BibTeX entries curated by {AUTHOR_PROFILE['name']}."
    )
    ET.SubElement(feed, "link", rel="self", type="application/atom+xml", href=f"{base_url}/feed.xml")
    ET.SubElement(feed, "link", rel="hub", href=WEBSUB_HUB)
    ET.SubElement(feed, "link", rel="alternate", type="text/html", href=f"{base_url}/")
    ET.SubElement(feed, "updated").text = generated_ts

    feed_author = ET.SubElement(feed, "author")
    ET.SubElement(feed_author, "name").text = AUTHOR_PROFILE["name"]
    ET.SubElement(feed_author, "uri").text = AUTHOR_PROFILE["url"]

    ET.SubElement(feed, "generator", uri=REPO_URL).text = "citation-static-portal/build_site.py"

    for p in papers:
        entry = ET.SubElement(feed, "entry")
        ET.SubElement(entry, "id").text = p["portal_url"]
        ET.SubElement(entry, "title").text = p["title"]
        ET.SubElement(entry, "link", rel="alternate", type="text/html", href=p["portal_url"])
        ET.SubElement(entry, "link", rel="alternate", type="application/x-bibtex", href=f"{base_url}/papers/{p['citekey']}.bib")
        ET.SubElement(entry, "link", rel="alternate", type="application/json", href=f"{base_url}/api/v1/papers/{p['citekey']}.json")
        if p["abs_url"]:
            ET.SubElement(entry, "link", rel="related", type="text/html", href=p["abs_url"], title=p["source_label"])
        if p["pdf_url"]:
            ET.SubElement(entry, "link", rel="enclosure", type="application/pdf", href=p["pdf_url"], title="Paper PDF")

        pub_ts = format_atom_timestamp(p["published_raw"], p["published_ymd"], p["year"], generated_ts)
        upd_ts = format_atom_timestamp(p["updated_raw"], p["updated_ymd"], p["year"], pub_ts)
        if p["openalex_id"]:
            ET.SubElement(entry, "link", rel="related", href=p["openalex_id"], title="OpenAlex")
        ET.SubElement(entry, "published").text = pub_ts
        ET.SubElement(entry, "updated").text = upd_ts

        for author in p["authors"]:
            a_el = ET.SubElement(entry, "author")
            ET.SubElement(a_el, "name").text = author
            if is_primary_author(author):
                ET.SubElement(a_el, "uri").text = AUTHOR_PROFILE["url"]

        for slug in p["topics"]:
            tinfo = topic_meta.get(slug)
            if tinfo:
                ET.SubElement(entry, "category", term=slug, label=tinfo["name"])

        summary_text = p["abstract"] or p["meta_description"]
        ET.SubElement(entry, "summary", type="text").text = summary_text

        links_html = [f'<a href="{esc(p["portal_url"])}">Paper Page</a>']
        if p["abs_url"]:
            links_html.append(f'<a href="{esc(p["abs_url"])}">{esc(p["source_label"])}</a>')
        if p["pdf_url"]:
            links_html.append(f'<a href="{esc(p["pdf_url"])}">PDF</a>')
        if p["project_url"]:
            links_html.append(f'<a href="{esc(p["project_url"])}">Project</a>')
        if p["code_url"]:
            links_html.append(f'<a href="{esc(p["code_url"])}">Code</a>')

        authors_line = ", ".join(p["authors"]) + (" et al." if p["has_et_al"] else "")
        content_html = (
            f"<p><strong>Authors:</strong> {esc(authors_line)}</p>"
            f"<p><strong>Venue:</strong> {esc(p['venue_display'] or p['venue_bib'] or 'Preprint')}</p>"
            f"<p>{esc(summary_text)}</p>"
            f"<p>{' · '.join(links_html)}</p>"
            f"<h3>BibTeX</h3>"
            f"<pre><code>{esc(p['bibtex'])}</code></pre>"
        )
        ET.SubElement(entry, "content", type="html").text = content_html

    ET.indent(feed, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(feed, encoding="unicode") + "\n"


def generate_api_papers_json(
    papers: list[dict[str, Any]],
    topic_meta: dict[str, dict[str, str]],
    base_url: str,
    generated_ts: str,
) -> dict[str, Any]:
    api_papers = []
    for p in papers:
        api_papers.append(
            {
                "citekey": p["citekey"],
                "title": p["title"],
                "authors": p["authors"],
                "has_et_al": p["has_et_al"],
                "year": p["year"],
                "published": p["published_ymd"] or None,
                "updated": p["updated_ymd"] or None,
                "entry_type": p["entry_type"],
                "publication_type": p["publication_type"],
                "title_bib": p["title_bib"],
                "pages": p["pages"] or None,
                "publisher": p["organization"] or None,
                "conference": p["conference_title"] or None,
                "arxiv_version": p["arxiv_version"] or None,
                "related_doi": p["related_doi"] or None,
                "venue": p["venue_display"] or p["venue_bib"] or None,
                "venue_bib": p["venue_bib"] or None,
                "accepted_venue": p["accepted_venue"] or None,
                "arxiv_id": p["arxiv_id"] or None,
                "doi": p["doi"] or None,
                "primary_category": p["primary_category"] or None,
                "categories": p["categories"],
                "topics": [
                    {
                        "slug": slug,
                        "name": topic_meta[slug]["name"],
                        "url": f"{base_url}/topics/{slug}.html",
                    }
                    for slug in p["topics"]
                    if slug in topic_meta
                ],
                "abstract": p["abstract"] or None,
                "urls": {
                    "portal": p["portal_url"],
                    "json": f"{base_url}/api/v1/papers/{p['citekey']}.json",
                    "markdown": f"{base_url}/papers/{p['citekey']}.md",
                    "bibtex": f"{base_url}/papers/{p['citekey']}.bib",
                    "publication": p["publication_url"] or None,
                    "metadata_source": p["metadata_source"] or None,
                    "openalex": p["openalex_id"] or None,
                    "abstract": p["abs_url"] or None,
                    "pdf": p["pdf_url"] or None,
                    "arxiv_abs": p["abs_url"] if p["arxiv_id"] else None,
                    "arxiv_pdf": p["pdf_url"] if p["arxiv_id"] else None,
                    "arxiv_html": (p["html_url"] or None) if p["arxiv_id"] else None,
                    "project": p["project_url"] or None,
                    "code": p["code_url"] or None,
                    "huggingface": p["hf_url"] or None,
                    "extra": p["extra_urls"],
                },
                "bibtex": p["bibtex"],
                "bibtex_enriched": p["bibtex_enriched"],
            }
        )

    return {
        "schema_version": "1.0",
        "site_url": base_url,
        "generated_at": generated_ts,
        "author": AUTHOR_PROFILE,
        "count": len(api_papers),
        "endpoints": {
            "papers": f"{base_url}/api/v1/papers.json",
            "paper_template": f"{base_url}/api/v1/papers/{{citekey}}.json",
            "discovery": f"{base_url}/.well-known/ai-citation.json",
            "dataset": f"{base_url}/dataset.jsonld",
            "huggingface": HF_DATASET,
            "mcp": f"{base_url}/server.json",
            "mcp_endpoint": REMOTE_MCP,
            "openapi": f"{base_url}/openapi.json",
            "datapackage": f"{base_url}/datapackage.json",
            "archive": f"{base_url}/citation-ro-crate.zip",
            "turtle": f"{base_url}/exports/papers.ttl",
            "agent_skills": f"{base_url}/.well-known/agent-skills/index.json",
            "topics": f"{base_url}/api/v1/topics.json",
            "bibtex": f"{base_url}/CITEME.bib",
            "llms_txt": f"{base_url}/llms.txt",
            "llms_full_txt": f"{base_url}/llms-full.txt",
            "feed": f"{base_url}/feed.xml",
            "sitemap": f"{base_url}/sitemap.xml",
        },
        "papers": api_papers,
    }


def generate_api_topics_json(
    topics_ordered: list[dict[str, Any]],
    papers_by_topic: dict[str, list[dict[str, Any]]],
    base_url: str,
    generated_ts: str,
) -> dict[str, Any]:
    items = []
    for t in topics_ordered:
        slug = t["slug"]
        tpapers = papers_by_topic.get(slug, [])
        items.append(
            {
                "slug": slug,
                "name": t["name"],
                "description": t["description"],
                "url": f"{base_url}/topics/{slug}.html",
                "paper_count": len(tpapers),
                "citekeys": [p["citekey"] for p in tpapers],
                "papers": [
                    {
                        "citekey": p["citekey"],
                        "title": p["title"],
                        "year": p["year"],
                        "published": p["published_ymd"] or None,
                        "url": p["portal_url"],
                    }
                    for p in tpapers
                ],
            }
        )
    return {
        "schema_version": "1.0",
        "site_url": base_url,
        "generated_at": generated_ts,
        "count": len(items),
        "topics": items,
    }


# ---------------------------------------------------------------------------
# Main Build Orchestrator
# ---------------------------------------------------------------------------


def build_site(
    repo_root: Path,
    output_dir: Path,
    data_path: Path | None = None,
    base_url: str = SITE_URL,
) -> dict[str, Any]:
    base_url = base_url.rstrip("/")

    if data_path is None:
        preferred = repo_root / "data" / "papers.json"
        fallback = repo_root / "data" / "raw_metadata.json"
        if preferred.exists():
            data_path = preferred
        elif fallback.exists():
            data_path = fallback
        else:
            raise FileNotFoundError(
                f"Neither {preferred} nor {fallback} exists."
            )

    raw_papers, topic_meta, source_topic_order, source_generated_at = load_source_data(data_path)
    normalized = [
        live_record(normalize_paper(raw, idx, base_url, topic_meta))
        for idx, raw in enumerate(raw_papers, start=1)
    ]
    papers = sort_papers_newest_first(normalized)

    # Determine consistent UTC latest date for lastmod / Atom updated
    dated_papers = [p["updated_ymd"] or p["published_ymd"] for p in papers if (p["updated_ymd"] or p["published_ymd"])]
    src_ymd = parse_iso_ymd(source_generated_at)
    if src_ymd:
        generated_date = src_ymd
        generated_ts = (
            source_generated_at
            if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", source_generated_at)
            else f"{src_ymd}T00:00:00Z"
        )
    else:
        now_utc = dt.datetime.now(dt.timezone.utc)
        today_ymd = now_utc.date().isoformat()
        generated_date = max(dated_papers + [today_ymd]) if dated_papers else today_ymd
        generated_ts = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
        if dated_papers and max(dated_papers) > today_ymd:
            generated_ts = f"{max(dated_papers)}T00:00:00Z"

    # Group papers by topic
    papers_by_topic: dict[str, list[dict[str, Any]]] = {}
    for p in papers:
        for slug in p["topics"]:
            papers_by_topic.setdefault(slug, []).append(p)

    # Order topics: preserve source JSON order first, then fallback topic order, then count desc
    known_order = source_topic_order or [t["slug"] for t in FALLBACK_TOPICS]
    topics_ordered: list[dict[str, Any]] = []
    for slug, tpapers in sorted(
        papers_by_topic.items(),
        key=lambda kv: (
            known_order.index(kv[0]) if kv[0] in known_order else 999,
            -len(kv[1]),
            kv[0],
        ),
    ):
        meta = topic_meta.get(slug) or FALLBACK_TOPIC_MAP.get(slug) or {
            "slug": slug,
            "name": slug.replace("-", " ").title(),
            "description": f"Publications in {slug.replace('-', ' ').title()}.",
            "overview": "",
        }
        topic_meta[slug] = meta
        topics_ordered.append(
            {
                "slug": slug,
                "name": meta["name"],
                "description": meta["description"],
                "overview": meta.get("overview", ""),
                "count": len(tpapers),
            }
        )

    # Prepare output directories cleanly (only touching output_dir)
    papers_dir = output_dir / "papers"
    topics_dir = output_dir / "topics"
    api_dir = output_dir / "api" / "v1"
    well_known_dir = output_dir / ".well-known"
    for d in (output_dir, papers_dir, topics_dir, api_dir, well_known_dir):
        d.mkdir(parents=True, exist_ok=True)

    # Remove stale generated paper/topic files
    for ext in ("*.html", "*.md", "*.bib"):
        for stale in papers_dir.glob(ext):
            stale.unlink()
    for stale in topics_dir.glob("*.html"):
        stale.unlink()

    # 1. docs/.nojekyll & IndexNow verification key
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")
    (output_dir / f"{INDEXNOW_KEY}.txt").write_text(f"{INDEXNOW_KEY}\n", encoding="utf-8")

    # 2. docs/style.css
    (output_dir / "style.css").write_text(generate_css(), encoding="utf-8")

    # 3. docs/index.html
    manifest_path = repo_root / ".well-known/ai-citation.json"
    citation = None
    if manifest_path.is_file() and data_path.resolve() == (repo_root / "data/papers.json").resolve():
        citation = json.loads(manifest_path.read_bytes()).get("dataset_citation")
    (output_dir / "index.html").write_text(
        generate_index_html(papers, topics_ordered, topic_meta, base_url, generated_date, citation),
        encoding="utf-8",
    )

    graph = catalog_graph(papers, topics_ordered, base_url, generated_date, citation)
    (output_dir / "dataset.jsonld").write_text(render_json_ld(graph) + "\n", encoding="utf-8")

    # 4. docs/papers/<citekey>.html, .md (llmstxt.org twin), and .bib (standalone BibTeX)
    for p in papers:
        html_out = generate_paper_html(p, papers, topic_meta, base_url, generated_date)
        (papers_dir / f"{p['citekey']}.html").write_text(html_out, encoding="utf-8")
        md_lines = [
            f"# {p['title']}",
            "",
            f"- **BibTeX Citekey:** `{p['citekey']}`",
            f"- **Authors:** {', '.join(p['authors'])}{' et al.' if p['has_et_al'] else ''}",
            f"- **Date:** {p['published_ymd'] or p['year'] or 'N/A'}",
            f"- **Venue:** {p['venue_display'] or p['venue_bib'] or 'Preprint'}",
        ]
        if p["arxiv_id"]:
            md_lines.append(f"- **arXiv:** https://arxiv.org/abs/{p['arxiv_id']}")
        elif p["abs_url"]:
            md_lines.append(f"- **{p['source_label']}:** {p['abs_url']}")
        if p["publication_url"] and p["publication_url"] != p["abs_url"]:
            md_lines.append(f"- **Published version:** {p['publication_url']}")
        if p["pages"]:
            md_lines.append(f"- **Pages:** {p['pages'].replace('--', '–')}")
        if p["doi"]:
            md_lines.append(f"- **DOI:** https://doi.org/{p['doi']}")
        if p["pdf_url"]:
            md_lines.append(f"- **PDF:** {p['pdf_url']}")
        if p["openalex_id"]:
            md_lines.append(f"- **OpenAlex:** {p['openalex_id']}")
        if p["project_url"]:
            md_lines.append(f"- **Project Page:** {p['project_url']}")
        if p["code_url"]:
            md_lines.append(f"- **Source Code:** {p['code_url']}")
        md_lines.append(f"- **Canonical HTML:** {p['portal_url']}")
        md_lines.append(f"- **Original BibTeX:** {base_url}/papers/{p['citekey']}.bib")
        md_lines.append(f"- **JSON:** {base_url}/api/v1/papers/{p['citekey']}.json")
        md_lines.append(f"- **Topics:** {', '.join(topic_meta[s]['name'] for s in p['topics'] if s in topic_meta)}")
        if p["abstract"]:
            md_lines.extend(["", "## Abstract", "", p["abstract"]])
        md_lines.extend(
            [
                "",
                "## Canonical BibTeX (`CITEME.bib`)",
                "",
                "```bibtex",
                p["bibtex"].strip(),
                "```",
                "",
                "## Enriched BibTeX",
                "",
                "```bibtex",
                p["bibtex_enriched"].strip(),
                "```",
                "",
            ]
        )
        (papers_dir / f"{p['citekey']}.md").write_text("\n".join(md_lines), encoding="utf-8")
        (papers_dir / f"{p['citekey']}.bib").write_text(p["bibtex"].strip() + "\n", encoding="utf-8")

    # 5. docs/topics/index.html & docs/topics/<slug>.html
    (topics_dir / "index.html").write_text(
        generate_topics_index_html(topics_ordered, len(papers), base_url, generated_date),
        encoding="utf-8",
    )
    for t in topics_ordered:
        tpapers = papers_by_topic[t["slug"]]
        html_out = generate_topic_html(
            t, tpapers, topics_ordered, topic_meta, len(papers), base_url, generated_date
        )
        (topics_dir / f"{t['slug']}.html").write_text(html_out, encoding="utf-8")

    # 6. docs/robots.txt
    (output_dir / "robots.txt").write_text(generate_robots_txt(base_url), encoding="utf-8")

    # 7. docs/sitemap.xml
    (output_dir / "sitemap.xml").write_text(
        generate_sitemap_xml(papers, topics_ordered, base_url, generated_date),
        encoding="utf-8",
    )

    # 8. docs/feed.xml (Atom 1.0) & docs/rss.xml (RSS 2.0)
    (output_dir / "feed.xml").write_text(
        generate_atom_feed(papers, topic_meta, base_url, generated_ts),
        encoding="utf-8",
    )
    rss_root = ET.Element("rss", version="2.0")
    rss_ch = ET.SubElement(rss_root, "channel")
    ET.SubElement(rss_ch, "title").text = f"{AUTHOR_PROFILE['name']} — Research Publications & Citations"
    ET.SubElement(rss_ch, "link").text = f"{base_url}/"
    ET.SubElement(rss_ch, "description").text = (
        f"Canonical bibliography, verified abstracts, and BibTeX entries curated by {AUTHOR_PROFILE['name']}."
    )
    ET.SubElement(rss_ch, "language").text = "en"
    for p in papers:
        item = ET.SubElement(rss_ch, "item")
        ET.SubElement(item, "title").text = p["title"]
        ET.SubElement(item, "link").text = p["portal_url"]
        ET.SubElement(item, "guid", isPermaLink="true").text = p["portal_url"]
        ET.SubElement(item, "description").text = (
            f"{p['abstract'] or p['meta_description']}\n\nBibTeX:\n{p['bibtex']}"
        )
    ET.indent(rss_root, space="  ")
    (output_dir / "rss.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(rss_root, encoding="unicode") + "\n",
        encoding="utf-8",
    )

    # 9. docs/api/v1/papers.json, docs/api/v1/topics.json, plus copies of raw & machine-readable endpoints
    api_papers_payload = generate_api_papers_json(papers, topic_meta, base_url, generated_ts)
    (api_dir / "papers.json").write_text(
        json.dumps(api_papers_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    records_dir = api_dir / "papers"
    records_dir.mkdir(exist_ok=True)
    records = {record["citekey"]: record for record in api_papers_payload["papers"]}
    for stale in records_dir.glob("*.json"):
        if stale.stem not in records:
            stale.unlink()
    for key, record in records.items():
        (records_dir / f"{key}.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    api_topics_payload = generate_api_topics_json(topics_ordered, papers_by_topic, base_url, generated_ts)
    (api_dir / "topics.json").write_text(
        json.dumps(api_topics_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    copied_files: list[str] = []
    for filename in ("CITEME.bib", "CITATION.cff", "datapackage.json", "README.zh-CN.md", "llms.txt", "llms-full.txt", "codemeta.json", "server.json", "LICENSE", "LICENSE-DATA"):
        src = repo_root / filename
        if src.exists() and src.is_file():
            shutil.copyfile(src, output_dir / filename)
            copied_files.append(filename)
    if (repo_root / "server.json").exists():
        shutil.copyfile(repo_root / "server.json", well_known_dir / "mcp.json")
        copied_files.append(".well-known/mcp.json")
    if (repo_root / "llms.txt").exists():
        shutil.copyfile(repo_root / "llms.txt", well_known_dir / "llms.txt")
        copied_files.append(".well-known/llms.txt")
    ai_cit_src = repo_root / ".well-known" / "ai-citation.json"
    if ai_cit_src.exists():
        shutil.copyfile(ai_cit_src, well_known_dir / "ai-citation.json")
        copied_files.append(".well-known/ai-citation.json")
    for src_rel, dst_name in (
        ("data/papers.jsonl", "papers.jsonl"),
        ("data/cleaned.bib", "cleaned.bib"),
        ("data/papers.sqlite", "papers.sqlite"),
    ):
        src = repo_root / src_rel
        if src.exists() and src.is_file():
            shutil.copyfile(src, output_dir / dst_name)
            copied_files.append(dst_name)
    exports_src = repo_root / "exports"
    if exports_src.is_dir():
        exports_dst = output_dir / "exports"
        exports_dst.mkdir(parents=True, exist_ok=True)
        for f in sorted(exports_src.iterdir()):
            if f.is_file():
                shutil.copyfile(f, exports_dst / f.name)
                copied_files.append(f"exports/{f.name}")

    write_openapi_catalog(output_dir, base_url)
    write_skill_discovery(repo_root, output_dir, base_url)
    if (repo_root / "datapackage.json").exists():
        (output_dir / "citation-ro-crate.zip").write_bytes(build_research_archive(repo_root))
    checksum_paths = {path for path, _, _ in DISTRIBUTIONS} | {
        "datapackage.json", "openapi.json", ".well-known/agent-skills/index.json",
        ".well-known/agent-skills/yuxuan-citations/SKILL.md",
        "dataset.jsonld", "CITATION.cff", "codemeta.json", "llms.txt", "server.json",
        ".well-known/ai-citation.json", "api/v1/topics.json", "LICENSE", "LICENSE-DATA",
    }
    checksums = [
        f"{hashlib.sha256((output_dir / path).read_bytes()).hexdigest()}  {path}\n"
        for path in sorted(checksum_paths) if (output_dir / path).is_file()
    ]
    (output_dir / "SHA256SUMS").write_text("".join(checksums), encoding="utf-8")

    return {
        "data_source": str(data_path),
        "output_dir": str(output_dir),
        "base_url": base_url,
        "papers_count": len(papers),
        "topics_count": len(topics_ordered),
        "copied_files": copied_files,
        "generated_date": generated_date,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build static GitHub Pages scholarly portal under docs/."
    )
    parser.add_argument(
        "--base-url",
        default=SITE_URL,
        help=f"Canonical site base URL (default: {SITE_URL})",
    )
    parser.add_argument(
        "--data",
        default=None,
        help="Path to input JSON (default: data/papers.json, fallback data/raw_metadata.json)",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory for static site (default: <repo>/docs)",
    )
    parser.add_argument(
        "--repo-root",
        default=None,
        help="Repository root directory (default: parent of scripts/)",
    )
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve() if args.repo_root else Path(__file__).resolve().parent.parent
    output_dir = Path(args.output).resolve() if args.output else (repo_root / "docs")
    data_path = Path(args.data).resolve() if args.data else None

    result = build_site(
        repo_root=repo_root,
        output_dir=output_dir,
        data_path=data_path,
        base_url=args.base_url,
    )
    print(
        f"Built static portal in {result['output_dir']} from {result['data_source']}: "
        f"{result['papers_count']} paper pages, {result['topics_count']} topic pages, "
        f"copied={result['copied_files']}"
    )


if __name__ == "__main__":
    main()
