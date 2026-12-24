#!/usr/bin/env python3
"""Prepare the Hugging Face Datasets Hub export for Yuxuan Zhang's citation corpus.

Zero external dependencies (Python 3 standard library only).
Reads ``data/papers.json`` when present, falling back cleanly to
``data/raw_metadata.json``, and emits flat JSONL records at
``hf_dataset/data/train.jsonl``. If ``pyarrow`` is installed in the active
Python environment, also emits ``hf_dataset/data/train.parquet``; otherwise
skips Parquet export gracefully.

This script NEVER uploads anything automatically — it only prepares local files
and prints the exact ``huggingface-cli upload`` command for manual execution.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PAPERS_JSON = REPO_ROOT / "data" / "papers.json"
DEFAULT_RAW_JSON = REPO_ROOT / "data" / "raw_metadata.json"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "hf_dataset" / "data"
DEFAULT_HF_REPO_ID = "reacher-z/agentic-ai-citations"
CATALOG_BASE_URL = "https://reacher-z.github.io/citation/"
GITHUB_REPO_URL = "https://github.com/reacher-z/citation"

CODE_HOST_MARKERS = (
    "github.com/",
    "gitlab.com/",
    "huggingface.co/",
    "bitbucket.org/",
    "codeberg.org/",
)

ARXIV_CATEGORY_NAMES = {
    "cs.AI": "Artificial Intelligence",
    "cs.CL": "Computation and Language",
    "cs.CV": "Computer Vision",
    "cs.IR": "Information Retrieval",
    "cs.LG": "Machine Learning",
    "cs.SE": "Software Engineering",
    "cs.HC": "Human-Computer Interaction",
    "cs.RO": "Robotics",
    "cs.GR": "Graphics",
}

TOPIC_RULES: list[tuple[str, tuple[str, ...]]] = [
    (
        "Self-Evolving Agents & RSI",
        (
            r"\bself-evolv\w*",
            r"\bself-improv\w*",
            r"\brecursive self-improvement\b",
            r"\brsi\b",
            r"\bharnessdev\b",
            r"\baspire\b",
            r"\bs3gym\b",
            r"\bopenskill\b",
            r"\bmodularrsi\b",
            r"\bevomemstate\b",
            r"\bexperience synthesis\b",
            r"\btool-space optimization\b",
            r"\bself-developing\b",
            r"\bself-future\b",
            r"\bself-distillation\b",
            r"\bself-testing\b",
        ),
    ),
    (
        "GUI, Web & Computer-Use Agents",
        (
            r"\bwebsitebench\b",
            r"\bclawbench\b",
            r"\bwebharbor\b",
            r"\bwebworld\b",
            r"\bworkflow-gym\b",
            r"\bbrowser\b",
            r"\bgui\b",
            r"\brebuild websites?\b",
            r"\breal websites?\b",
            r"\bweb agent\w*",
            r"\bcomputer-use\b",
            r"\beveryday online\b",
            r"\bagentic cli\b",
        ),
    ),
    (
        "AI Agents & Benchmarks",
        (
            r"\bagent\w*",
            r"\bbenchmark\w*",
            r"\bharness\w*",
            r"\bstoploss\b",
            r"\bstartupbench\b",
            r"\bxdailybench\b",
            r"\bdr\.\s*bench\b",
            r"\bstructeval\b",
            r"\biquest-q1\b",
            r"\bmedclaw\b",
            r"\bdr\.\s*claw\b",
            r"\bplaicraft\b",
        ),
    ),
    (
        "LLM Post-Training & Reward Modeling",
        (
            r"\breward\w*",
            r"\bpost-training\b",
            r"\brlhf\b",
            r"\bgrpo\b",
            r"\bhuman preference\w*",
            r"\blp-sft\b",
            r"\bsupervised fine-tuning\b",
            r"\bself-distillation\b",
            r"\bmid-training\b",
            r"\bmira\b",
            r"\bfunction-aware fill-in-the-middle\b",
            r"\brubric anchoring\b",
        ),
    ),
    (
        "Multimodal, Image & Video Generation",
        (
            r"\bvideo\b",
            r"\bimage synthesis\b",
            r"\bimage editing\b",
            r"\btext-to-image\b",
            r"\bmultimodal\b",
            r"\bomni-modal\b",
            r"\bvision-language\b",
            r"\bvisually grounded\b",
            r"\bvgi-bench\b",
            r"\bvideoscore\w*",
            r"\blongbanana\b",
            r"\bemoreward\b",
            r"\bvector quantization\b",
            r"\bplaicraft\b",
            r"\b3d neural graphics\b",
        ),
    ),
    (
        "Retrieval, Memory & Embeddings",
        (
            r"\bretrieval\b",
            r"\bembedding\w*",
            r"\bomni2vec\b",
            r"\brerank\w*",
            r"\bcomprank\b",
            r"\bmemory\b",
            r"\bevomemstate\b",
            r"\bretri3d\b",
        ),
    ),
    (
        "AI for Science & Academic Research",
        (
            r"\bpeer review\w*",
            r"\bpremisecheck\b",
            r"\bscholarcopilot\b",
            r"\bacademic writing\b",
            r"\bcitation\w*",
            r"\bai scientist\b",
            r"\bvibe research\b",
            r"\bdr\.\s*claw\b",
            r"\bdeep research\b",
            r"\bwikigap\b",
            r"\bepistemic equity\b",
        ),
    ),
    (
        "Foundation Models, Efficiency & Decision Models",
        (
            r"\bfoundation model\w*",
            r"\bmid-training\b",
            r"\bdecision model\w*",
            r"\bloop(?:ed)? decision\b",
            r"\btoken-level compression\b",
            r"\bdecoding-free\b",
            r"\bstop early\b",
            r"\bwhat does it cost\b",
            r"\bdllm\w*",
            r"\bvector quantization\b",
            r"\bdistributional matching\b",
        ),
    ),
    (
        "Safety, Alignment & Interpretability",
        (
            r"\bsafeguard\w*",
            r"\bintentionreasoner\b",
            r"\bactivation steering\b",
            r"\bpersona dosing\b",
            r"\bharmful content\b",
            r"\bhuman preference\w*",
            r"\bepistemic equity\b",
        ),
    ),
    (
        "Medical, 3D & Applied Computer Vision",
        (
            r"\bmedical image\w*",
            r"\bsurgical video\b",
            r"\bmedclaw\b",
            r"\b3d neural\b",
            r"\bretri3d\b",
            r"\bcelebhair\b",
            r"\bhairstyle\b",
        ),
    ),
]

KEYWORD_PATTERNS: list[tuple[str, str]] = [
    (r"\bself-evolv\w*", "self-evolving agents"),
    (r"\brecursive self-improvement\b|\brsi\b", "recursive self-improvement"),
    (r"\bagent harness\w*|\bharness\w*", "agent harness"),
    (r"\bbrowser\b|\bweb agent\w*", "browser agents"),
    (r"\bgui\b", "GUI agents"),
    (r"\bcomputer-use\b", "computer-use agents"),
    (r"\bpost-training\b", "post-training"),
    (r"\bmid-training\b", "mid-training"),
    (r"\breward\b", "reward modeling"),
    (r"\bgrpo\b|\breinforcement learning\b|\brl\b", "reinforcement learning"),
    (r"\bbenchmark\w*", "benchmark"),
    (r"\bmultimodal\b|\bomni-modal\b", "multimodal"),
    (r"\bvideo generation\b|\btext-to-video\b", "video generation"),
    (r"\bimage synthesis\b|\btext-to-image\b|\bimage editing\b", "image generation"),
    (r"\bembedding\w*", "embeddings"),
    (r"\bretrieval\b", "retrieval"),
    (r"\brerank\w*", "reranking"),
    (r"\bmemory\b", "agent memory"),
    (r"\bpeer review\b|\bfact-checking\b", "peer review verification"),
    (r"\bcitation\w*|\bacademic writing\b", "scientific writing"),
    (r"\bdeep research\b", "deep research agents"),
    (r"\bstructured output\w*|\bstructural output\w*", "structured output"),
    (r"\bvector quantization\b", "vector quantization"),
    (r"\bactivation steering\b", "activation steering"),
    (r"\bsafeguard\w*", "LLM safety"),
    (r"\bself-distillation\b|\bdllm\w*", "diffusion language models"),
    (r"\bcoding agent\w*|\bcli\b", "coding agents"),
    (r"\bembodied\b", "embodied AI"),
    (r"\bmedical image\b|\bsurgical\b", "medical AI"),
    (r"\b3d\b", "3D vision"),
]


def normalize_whitespace(text: str | None) -> str:
    if not text:
        return ""
    return re.sub(r"\s+", " ", str(text)).strip()


def clean_url(url: str | None) -> str:
    if not url:
        return ""
    u = str(url).strip()
    while u and u[-1] in ".,;:)]}>\"'":
        u = u[:-1]
    if u.endswith(".git"):
        u = u[:-4]
    return u


def is_code_url(url: str) -> bool:
    lower = url.lower()
    if ".github.io" in lower:
        return False
    return any(marker in lower for marker in CODE_HOST_MARKERS)


def format_bib_author(raw: str) -> str:
    raw = normalize_whitespace(raw)
    if not raw:
        return ""
    if raw.lower() == "others":
        return "et al."
    if "," in raw:
        parts = [p.strip() for p in raw.split(",", 1)]
        if len(parts) == 2 and parts[1]:
            return f"{parts[1]} {parts[0]}"
    return raw


def parse_authors(paper: dict[str, Any]) -> list[str]:
    arxiv = paper.get("arxiv") or {}
    for candidate in (
        paper.get("authors"),
        paper.get("authors_full"),
        arxiv.get("authors_full"),
    ):
        if isinstance(candidate, list) and candidate:
            return [normalize_whitespace(a) for a in candidate if normalize_whitespace(a)]
        if isinstance(candidate, str) and candidate.strip():
            sep = " and " if " and " in candidate else ","
            return [
                format_bib_author(part)
                for part in candidate.split(sep)
                if format_bib_author(part)
            ]

    authors_bib = paper.get("authors_bib") or ""
    if authors_bib:
        parsed = [format_bib_author(part) for part in authors_bib.split(" and ")]
        return [a for a in parsed if a]
    return []


def infer_year(paper: dict[str, Any], published: str, venue: str) -> int:
    year = paper.get("year")
    if isinstance(year, int) and year > 0:
        return year
    if isinstance(year, str) and year.isdigit():
        return int(year)
    if published and len(published) >= 4 and published[:4].isdigit():
        return int(published[:4])
    if "third conference on language modeling" in venue.lower():
        return 2026
    citekey = str(paper.get("citekey") or "")
    m = re.search(r"(20\d{2})", citekey)
    if m:
        return int(m.group(1))
    return 0


def extract_venue(paper: dict[str, Any]) -> str:
    direct = normalize_whitespace(paper.get("venue"))
    if direct:
        return direct

    arxiv = paper.get("arxiv") or {}
    jref = normalize_whitespace(arxiv.get("journal_ref"))
    if jref:
        return jref

    comment = normalize_whitespace(arxiv.get("comment"))
    venue_bib = normalize_whitespace(paper.get("venue_bib"))

    if comment:
        for pattern in (
            r"(NeurIPS\s+20\d{2}\s+Evaluations and Datasets Track)",
            r"(EMNLP\s+20\d{2}\s+System Demonstrations)",
            r"(EMNLP(?:\s+20\d{2})?\s+Main Conference)",
            r"Accepted\s+(?:to|by|at)\s+([A-Za-z0-9\- ]+20\d{2}[^.,;]*)",
        ):
            m = re.search(pattern, comment, re.IGNORECASE)
            if m:
                extracted = normalize_whitespace(m.group(1))
                if extracted.lower() == "emnlp main conference" and paper.get("year"):
                    return f"EMNLP {paper['year']} Main Conference"
                return extracted

    if venue_bib:
        if venue_bib.lower() == "third conference on language modeling":
            return "COLM 2026 (Third Conference on Language Modeling)"
        if venue_bib.lower() == "international conference on learning representations":
            yr = paper.get("year")
            return f"ICLR {yr}" if yr else venue_bib
        return venue_bib

    arxiv_id = normalize_whitespace(paper.get("arxiv_id") or arxiv.get("arxiv_id"))
    if arxiv_id:
        return f"arXiv preprint arXiv:{arxiv_id}"
    return ""


def extract_urls(paper: dict[str, Any]) -> tuple[str, str]:
    links = paper.get("links") if isinstance(paper.get("links"), dict) else {}
    project_url = clean_url(paper.get("project_url") or links.get("project"))
    code_url = clean_url(paper.get("code_url") or links.get("code"))

    arxiv = paper.get("arxiv") or {}
    raw_urls: list[str] = []
    for key in ("extracted_urls",):
        vals = arxiv.get(key) or paper.get(key) or []
        if isinstance(vals, list):
            raw_urls.extend(str(u) for u in vals)

    blob = " ".join(
        str(x or "")
        for x in (
            arxiv.get("comment"),
            arxiv.get("abstract"),
            paper.get("abstract"),
        )
    )
    raw_urls.extend(re.findall(r"https?://[^\s\)\],;<>\"'\}]+", blob))

    deduped: list[str] = []
    seen_norm: set[str] = set()
    for raw in raw_urls:
        u = clean_url(raw)
        if not u:
            continue
        norm = u.rstrip("/").lower()
        if norm in seen_norm:
            continue
        seen_norm.add(norm)
        deduped.append(u)

    for u in deduped:
        if is_code_url(u):
            if not code_url:
                code_url = u
        else:
            if not project_url:
                project_url = u

    return project_url, code_url


def infer_primary_category(paper: dict[str, Any], title: str, venue: str) -> str:
    arxiv = paper.get("arxiv") or {}
    cat = normalize_whitespace(paper.get("primary_category") or arxiv.get("primary_category"))
    if cat:
        return cat

    haystack = f"{title} {venue}".lower()
    if any(k in haystack for k in ("3d", "medical image", "hairstyle", "image editing")):
        return "cs.CV"
    if any(k in haystack for k in ("language modeling", "llm", "agent")):
        return "cs.AI"
    return "cs.AI"


def classify_topics(
    paper: dict[str, Any], title: str, abstract: str, primary_category: str
) -> list[str]:
    existing = paper.get("topics")
    if isinstance(existing, list) and existing:
        return [normalize_whitespace(t) for t in existing if normalize_whitespace(t)]

    title_matches: list[str] = []
    abstract_matches: list[str] = []
    for topic, triggers in TOPIC_RULES:
        if any(re.search(pattern, title, re.IGNORECASE) for pattern in triggers):
            title_matches.append(topic)
        elif abstract and any(re.search(pattern, abstract, re.IGNORECASE) for pattern in triggers):
            abstract_matches.append(topic)

    topics = title_matches + abstract_matches

    if not topics:
        fallback_map = {
            "cs.AI": "AI Agents & Benchmarks",
            "cs.CL": "Foundation Models, Efficiency & Decision Models",
            "cs.CV": "Multimodal, Image & Video Generation",
            "cs.IR": "Retrieval, Memory & Embeddings",
            "cs.LG": "Foundation Models, Efficiency & Decision Models",
            "cs.SE": "AI Agents & Benchmarks",
            "cs.HC": "AI for Science & Academic Research",
        }
        topics.append(fallback_map.get(primary_category, "AI Agents & Benchmarks"))

    return topics[:4]


def extract_keywords(
    paper: dict[str, Any],
    title: str,
    abstract: str,
    primary_category: str,
    categories: list[str],
) -> list[str]:
    existing = paper.get("keywords")
    if isinstance(existing, list) and existing:
        return [normalize_whitespace(k) for k in existing if normalize_whitespace(k)]

    keywords: list[str] = []
    seen: set[str] = set()

    def add_kw(kw: str) -> None:
        cleaned = normalize_whitespace(kw)
        if not cleaned:
            return
        low = cleaned.lower()
        if low not in seen:
            seen.add(low)
            keywords.append(cleaned)

    # Extract benchmark / system name before colon when concise
    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 32 and len(prefix.split()) <= 4:
            add_kw(prefix)

    haystack = f"{title} {abstract}"
    for pattern, label in KEYWORD_PATTERNS:
        if re.search(pattern, haystack, re.IGNORECASE):
            add_kw(label)

    for cat in [primary_category, *categories]:
        if cat in ARXIV_CATEGORY_NAMES:
            add_kw(ARXIV_CATEGORY_NAMES[cat])

    return keywords[:10]


def split_sentences(text: str) -> list[str]:
    # Protect common abbreviations like "Dr.", "e.g.", "i.e.", "vs.", "et al.", "Fig."
    protected = re.sub(
        r"\b(Dr|Mr|Ms|Prof|Fig|Eq|Sec|vs|al|i\.e|e\.g)\.",
        r"\1<DOT>",
        text,
    )
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", protected)
    return [p.replace("<DOT>", ".").strip() for p in parts if p.strip()]


def build_tldr(paper: dict[str, Any], title: str, abstract: str, venue: str) -> str:
    existing = normalize_whitespace(paper.get("tldr"))
    if existing:
        return existing

    if abstract:
        sentences = split_sentences(abstract)
        intro_markers = (
            "we introduce",
            "we present",
            "we propose",
            "in this paper, we",
            "in this work, we",
            "this paper introduces",
            "this paper presents",
            "this paper proposes",
            "we develop",
            "we design",
            "we build",
            "we formulate",
            "we study",
        )
        for sent in sentences:
            low = sent.lower()
            if any(m in low for m in intro_markers):
                if len(sent) <= 360:
                    return sent
                return sent[:357].rsplit(" ", 1)[0] + "..."
        if sentences:
            lead = sentences[0]
            if len(lead) < 110 and len(sentences) > 1:
                lead = f"{lead} {sentences[1]}"
            if len(lead) > 360:
                lead = lead[:357].rsplit(" ", 1)[0] + "..."
            return lead

    venue_suffix = f" (published in {venue})" if venue else ""
    return f"{title}{venue_suffix}."


def format_authors_for_bibtex(authors: list[str]) -> str:
    cleaned = [a for a in authors if a.lower() not in ("et al.", "others")]
    if not cleaned:
        return ""
    return " and ".join(cleaned)


def build_bibtex_enriched(
    paper: dict[str, Any],
    bibtex_raw: str,
    authors: list[str],
    year: int,
    venue: str,
    arxiv_id: str,
    doi: str,
    abs_url: str,
    project_url: str,
    code_url: str,
    primary_category: str,
) -> str:
    existing = str(paper.get("bibtex_enriched") or "").strip()
    if existing:
        return existing

    if not bibtex_raw:
        return ""

    # Parse existing BibTeX header and fields cleanly
    text = bibtex_raw.strip()
    lines = text.splitlines()
    if len(lines) < 2 or not lines[-1].strip().endswith("}"):
        return text

    header = lines[0].rstrip()
    body_lines = list(lines[1:-1])

    # Replace truncated "and others" author line with full author list when available
    full_author_str = format_authors_for_bibtex(authors)
    if full_author_str:
        replaced_body: list[str] = []
        for line in body_lines:
            if re.match(r"^\s*author\s*=", line, re.IGNORECASE) and "and others" in line:
                replaced_body.append(f"  author={{{full_author_str}}},")
            else:
                replaced_body.append(line)
        body_lines = replaced_body

    # Determine which fields already exist
    existing_fields = set()
    for line in body_lines:
        m = re.match(r"^\s*([a-zA-Z0-9_\-]+)\s*=", line)
        if m:
            existing_fields.add(m.group(1).lower())

    extra_fields: list[tuple[str, str]] = []
    if year and "year" not in existing_fields:
        extra_fields.append(("year", str(year)))
    if arxiv_id and "eprint" not in existing_fields:
        extra_fields.append(("eprint", arxiv_id))
    if arxiv_id and "archiveprefix" not in existing_fields:
        extra_fields.append(("archivePrefix", "arXiv"))
    if arxiv_id and primary_category and "primaryclass" not in existing_fields:
        extra_fields.append(("primaryClass", primary_category))
    if doi and "doi" not in existing_fields:
        extra_fields.append(("doi", doi))

    primary_url = abs_url or project_url or code_url
    if primary_url and "url" not in existing_fields:
        extra_fields.append(("url", primary_url))

    note_parts: list[str] = []
    if venue and "arxiv preprint" not in venue.lower() and venue.lower() not in text.lower():
        note_parts.append(f"Venue: {venue}")
    if project_url:
        note_parts.append(f"Project: {project_url}")
    if code_url:
        note_parts.append(f"Code: {code_url}")
    if note_parts and "note" not in existing_fields:
        extra_fields.append(("note", "; ".join(note_parts)))

    if not extra_fields:
        return "\n".join([header, *body_lines, "}"])

    # Ensure last existing line ends with a comma
    for idx in range(len(body_lines) - 1, -1, -1):
        stripped = body_lines[idx].rstrip()
        if stripped:
            if not stripped.endswith(","):
                body_lines[idx] = stripped + ","
            break

    for i, (k, v) in enumerate(extra_fields):
        comma = "," if i < len(extra_fields) - 1 else ""
        body_lines.append(f"  {k}={{{v}}}{comma}")

    return "\n".join([header, *body_lines, "}"])


def build_full_text_markdown(record: dict[str, Any]) -> str:
    citekey = record["citekey"]
    title = record["title"]
    authors_str = ", ".join(record["authors"]) if record["authors"] else "Yuxuan Zhang et al."
    topics_str = ", ".join(record["topics"])
    keywords_str = ", ".join(record["keywords"])
    catalog_url = f"{CATALOG_BASE_URL}#{citekey}"

    lines = [
        f"# {title}",
        "",
        "## Metadata",
        f"- **Citekey**: `{citekey}`",
        f"- **Authors**: {authors_str}",
        f"- **Year**: {record['year'] or 'N/A'}",
    ]
    if record["published"]:
        lines.append(f"- **Published**: {record['published']}")
    if record["venue"]:
        lines.append(f"- **Venue**: {record['venue']}")
    if record["arxiv_id"]:
        lines.append(f"- **arXiv ID**: `{record['arxiv_id']}`")
    if record["doi"]:
        lines.append(f"- **DOI**: `https://doi.org/{record['doi']}`")
    if record["primary_category"]:
        lines.append(f"- **Primary Category**: `{record['primary_category']}`")
    if topics_str:
        lines.append(f"- **Topics**: {topics_str}")
    if keywords_str:
        lines.append(f"- **Keywords**: {keywords_str}")

    link_items: list[str] = [f"[Citation Hub]({catalog_url})"]
    if record["abs_url"]:
        link_items.append(f"[arXiv Abstract]({record['abs_url']})")
    if record["pdf_url"]:
        link_items.append(f"[PDF]({record['pdf_url']})")
    if record["project_url"]:
        link_items.append(f"[Project Page]({record['project_url']})")
    if record["code_url"]:
        link_items.append(f"[Code Repository]({record['code_url']})")
    lines.append(f"- **Links**: {' | '.join(link_items)}")

    lines.extend(
        [
            "",
            "## TL;DR",
            record["tldr"],
        ]
    )

    if record["abstract"]:
        lines.extend(
            [
                "",
                "## Abstract",
                record["abstract"],
            ]
        )

    bib_block = record["bibtex_enriched"] or record["bibtex"]
    if bib_block:
        lines.extend(
            [
                "",
                "## BibTeX",
                "```bibtex",
                bib_block,
                "```",
            ]
        )

    lines.extend(
        [
            "",
            "---",
            (
                "Source: [Yuxuan Zhang Research Citation Corpus]"
                f"({CATALOG_BASE_URL}) · [GitHub Repository]({GITHUB_REPO_URL})"
            ),
        ]
    )
    return "\n".join(lines)


def transform_paper(paper: dict[str, Any]) -> dict[str, Any]:
    arxiv = paper.get("arxiv") or {}
    citekey = normalize_whitespace(paper.get("citekey"))
    title = normalize_whitespace(paper.get("title") or arxiv.get("title_arxiv"))
    authors = parse_authors(paper)

    arxiv_id = normalize_whitespace(paper.get("arxiv_id") or arxiv.get("arxiv_id"))
    raw_published = normalize_whitespace(paper.get("published") or arxiv.get("published"))
    published = raw_published[:10] if len(raw_published) >= 10 else raw_published

    venue = extract_venue(paper)
    year = infer_year(paper, published, venue)
    if not published and year:
        published = str(year)

    raw_doi = normalize_whitespace(paper.get("doi") or arxiv.get("doi"))
    doi = raw_doi or (f"10.48550/arXiv.{arxiv_id}" if arxiv_id else "")

    abs_url = clean_url(
        paper.get("abs_url")
        or arxiv.get("abs_url")
        or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "")
    )
    pdf_url = clean_url(
        paper.get("pdf_url")
        or arxiv.get("pdf_url")
        or (f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else "")
    )
    project_url, code_url = extract_urls(paper)

    primary_category = infer_primary_category(paper, title, venue)
    categories = [
        normalize_whitespace(c)
        for c in (paper.get("categories") or arxiv.get("categories") or [])
        if normalize_whitespace(c)
    ]

    abstract = normalize_whitespace(paper.get("abstract") or arxiv.get("abstract"))
    topics = classify_topics(paper, title, abstract, primary_category)
    keywords = extract_keywords(paper, title, abstract, primary_category, categories)
    tldr = build_tldr(paper, title, abstract, venue)

    bibtex = str(paper.get("bibtex") or "").strip()
    bibtex_enriched = build_bibtex_enriched(
        paper=paper,
        bibtex_raw=bibtex,
        authors=authors,
        year=year,
        venue=venue,
        arxiv_id=arxiv_id,
        doi=doi,
        abs_url=abs_url,
        project_url=project_url,
        code_url=code_url,
        primary_category=primary_category,
    )

    record: dict[str, Any] = {
        "citekey": citekey,
        "title": title,
        "authors": authors,
        "year": year,
        "published": published,
        "venue": venue,
        "arxiv_id": arxiv_id,
        "doi": doi,
        "abs_url": abs_url,
        "pdf_url": pdf_url,
        "project_url": project_url,
        "code_url": code_url,
        "primary_category": primary_category,
        "topics": topics,
        "keywords": keywords,
        "tldr": tldr,
        "abstract": abstract,
        "bibtex": bibtex,
        "bibtex_enriched": bibtex_enriched,
    }
    record["full_text_markdown"] = (
        str(paper.get("full_text_markdown")).strip()
        if paper.get("full_text_markdown")
        else build_full_text_markdown(record)
    )
    return record


def load_source_papers(input_path: Path | None) -> tuple[Path, list[dict[str, Any]]]:
    if input_path is not None:
        chosen = input_path
        if not chosen.exists():
            raise FileNotFoundError(f"Specified input file not found: {chosen}")
    elif DEFAULT_PAPERS_JSON.exists():
        chosen = DEFAULT_PAPERS_JSON
    elif DEFAULT_RAW_JSON.exists():
        chosen = DEFAULT_RAW_JSON
    else:
        raise FileNotFoundError(
            f"Neither {DEFAULT_PAPERS_JSON} nor {DEFAULT_RAW_JSON} exists."
        )

    with chosen.open("r", encoding="utf-8") as fh:
        payload = json.load(fh)

    if isinstance(payload, list):
        papers = payload
    elif isinstance(payload, dict) and isinstance(payload.get("papers"), list):
        papers = payload["papers"]
    else:
        raise ValueError(f"Unsupported JSON structure in {chosen}")

    return chosen, papers


def write_jsonl(records: list[dict[str, Any]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def try_write_parquet(records: list[dict[str, Any]], out_path: Path) -> bool:
    try:
        import pyarrow as pa  # type: ignore[import-not-found]
        import pyarrow.parquet as pq  # type: ignore[import-not-found]
    except ImportError:
        return False

    schema = pa.schema(
        [
            ("citekey", pa.string()),
            ("title", pa.string()),
            ("authors", pa.list_(pa.string())),
            ("year", pa.int64()),
            ("published", pa.string()),
            ("venue", pa.string()),
            ("arxiv_id", pa.string()),
            ("doi", pa.string()),
            ("abs_url", pa.string()),
            ("pdf_url", pa.string()),
            ("project_url", pa.string()),
            ("code_url", pa.string()),
            ("primary_category", pa.string()),
            ("topics", pa.list_(pa.string())),
            ("keywords", pa.list_(pa.string())),
            ("tldr", pa.string()),
            ("abstract", pa.string()),
            ("bibtex", pa.string()),
            ("bibtex_enriched", pa.string()),
            ("full_text_markdown", pa.string()),
        ]
    )
    table = pa.Table.from_pylist(records, schema=schema)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(table, out_path, compression="snappy")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build Hugging Face dataset files (train.jsonl and optional train.parquet)."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Path to papers.json or raw_metadata.json (auto-detected by default).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help=f"Output directory for dataset splits (default: {DEFAULT_OUTPUT_DIR}).",
    )
    parser.add_argument(
        "--repo-id",
        default=DEFAULT_HF_REPO_ID,
        help=f"Target Hugging Face dataset repo ID for printed upload command (default: {DEFAULT_HF_REPO_ID}).",
    )
    parser.add_argument(
        "--no-parquet",
        action="store_true",
        help="Skip Parquet export even if pyarrow is installed.",
    )
    args = parser.parse_args(argv)

    source_path, raw_papers = load_source_papers(args.input)
    records = [transform_paper(p) for p in raw_papers]

    jsonl_path = args.output_dir / "train.jsonl"
    write_jsonl(records, jsonl_path)

    parquet_path = args.output_dir / "train.parquet"
    parquet_written = False
    if not args.no_parquet:
        parquet_written = try_write_parquet(records, parquet_path)

    # Summary statistics
    n_total = len(records)
    n_arxiv = sum(1 for r in records if r["arxiv_id"])
    n_doi = sum(1 for r in records if r["doi"])
    n_abstract = sum(1 for r in records if r["abstract"])
    n_project = sum(1 for r in records if r["project_url"])
    n_code = sum(1 for r in records if r["code_url"])
    topic_counts = Counter(t for r in records for t in r["topics"])
    year_counts = Counter(r["year"] for r in records)

    print(f"Source:        {source_path}")
    print(f"Records:       {n_total} (arXiv: {n_arxiv}, DOI: {n_doi}, abstracts: {n_abstract})")
    print(f"External URLs: {n_project} project pages, {n_code} code repositories")
    print(f"Years:         {dict(sorted(year_counts.items()))}")
    print(f"JSONL written: {jsonl_path} ({jsonl_path.stat().st_size:,} bytes)")
    if parquet_written:
        print(f"Parquet built: {parquet_path} ({parquet_path.stat().st_size:,} bytes)")
    else:
        print(
            "Parquet skip:  pyarrow not installed (optional — Hugging Face Hub "
            "auto-converts JSONL to Parquet; install pyarrow to emit local Parquet)."
        )

    print("\nTop Topics:")
    for topic, count in topic_counts.most_common():
        print(f"  - {topic}: {count}")

    print("\nNext steps (manual — NOT executed automatically):")
    print("  1. Authenticate with Hugging Face Hub:")
    print("       hf auth login")
    print("  2. Create the dataset repository (first time only):")
    print(
        f"       hf repo create {args.repo_id.split('/')[-1]} "
        "--repo-type dataset"
    )
    print("  3. Upload the dataset card and data files:")
    print(
        f"       hf upload {args.repo_id} hf_dataset/ . \\\n"
        "         --repo-type dataset \\\n"
        '         --include "README.md" "data/*" \\\n'
        f'         --commit-message "Publish Agentic AI & Multimodal Research Citation Corpus ({n_total} papers)"'
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
