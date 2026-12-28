"""Zero-dependency corpus loader, BibTeX parser, and BM25 search engine.

Loads Yuxuan Zhang's citation corpus from:
1. Explicit ``--data-path`` or ``YUXUAN_CITATION_DATA`` environment variable.
2. Bundled or local repository files (``data/papers.json`` -> ``docs/api/v1/papers.json``
   -> ``data/raw_metadata.json`` -> ``CITEME.bib``).
3. Local cache (``~/.cache/yuxuan-citation-hub/papers.json``).
4. Remote canonical endpoints (``https://yuxuan.world/citation/api/v1/papers.json``
   with GitHub raw fallbacks).
"""

from __future__ import annotations

import difflib
import json
import math
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional, Union

REMOTE_PAPERS_URLS: tuple[str, ...] = (
    "https://yuxuan.world/citation/api/v1/papers.json",
    "https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.json",
    "https://raw.githubusercontent.com/reacher-z/citation/main/data/raw_metadata.json",
    "https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib",
)

DEFAULT_CACHE_PATH = Path.home() / ".cache" / "yuxuan-citation-hub" / "papers.json"

_ARXIV_ID_RE = re.compile(r"arXiv\s*[: ]\s*([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)", re.IGNORECASE)
_TOKEN_RE = re.compile(r"[a-z0-9]+(?:[._-][a-z0-9]+)*", re.IGNORECASE)

_STOPWORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "are",
        "as",
        "at",
        "be",
        "by",
        "can",
        "for",
        "from",
        "how",
        "in",
        "into",
        "is",
        "it",
        "its",
        "of",
        "on",
        "or",
        "our",
        "that",
        "the",
        "their",
        "this",
        "through",
        "to",
        "towards",
        "using",
        "via",
        "we",
        "what",
        "when",
        "where",
        "why",
        "with",
        "yet",
    }
)

# Deterministic fallback topic taxonomy used when data/papers.json topics are absent.
# Patterns use regex word boundaries on title/citekey/venue to avoid spurious matches.
_TOPIC_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "Agent Benchmarks & Evaluation",
        re.compile(
            r"(bench|benchmark|workflow-gym|structeval|dr\.\s*bench|videoscore|probing visual intelligence|fact-checking)",
            re.IGNORECASE,
        ),
    ),
    (
        "Self-Evolving Agents & Harnesses",
        re.compile(
            r"(self-evolv|self-improv|self-testing|harness|\brsi\b|openskill|\baspire\b|s3gym|\brege\b|stoploss|evomemstate|experience synthesis|tool-space)",
            re.IGNORECASE,
        ),
    ),
    (
        "GUI, Web & Computer-Use Agents",
        re.compile(
            r"(website|browser|\bgui\b|webharbor|webworld|clawbench|computer-use|everyday online|web code)",
            re.IGNORECASE,
        ),
    ),
    (
        "Coding & CLI Agents",
        re.compile(
            r"(coding agent|\bcli\b|iquest|fill-in-the-middle|dr\.\s*claw|vibe research|workflow-gym|structeval|stoploss)",
            re.IGNORECASE,
        ),
    ),
    (
        "Multimodal & Video Generation / Evaluation",
        re.compile(
            r"(\bvideo\b|\bimage\b|visual|multimodal|\bvlm\b|text-to-image|longbanana|emoreward|vgi-bench|plaicraft|vector quantization|retri3d|3d neural|omni-modal)",
            re.IGNORECASE,
        ),
    ),
    (
        "Retrieval, Embeddings & Academic AI",
        re.compile(
            r"(retrieval|embedding|omni2vec|rerank|comprank|citation|scholarcopilot|academic writing|peer review|premisecheck|wikipedia|wikigap|deep research|retri3d)",
            re.IGNORECASE,
        ),
    ),
    (
        "Post-Training, RL & Model Optimization",
        re.compile(
            r"(post-training|mid-training|fine-tuning|lp-sft|self-distillation|\bdllms?\b|\brl\b|reward|rubric anchoring|\bmira\b|looped decision|distributional matching)",
            re.IGNORECASE,
        ),
    ),
    (
        "Safety, Steering & Alignment",
        re.compile(
            r"(safeguard|safety|intentionreasoner|persona|steering|human preferences|epistemic equity)",
            re.IGNORECASE,
        ),
    ),
    (
        "Medical & Domain-Specific AI",
        re.compile(
            r"(medical|surgical|medclaw|bioinformatics|biomedicine|hairstyle|celebhair)",
            re.IGNORECASE,
        ),
    ),
)


@dataclass
class Paper:
    """Normalized representation of a single paper in the citation corpus."""

    citekey: str
    title: str
    authors: list[str] = field(default_factory=list)
    authors_bib: str = ""
    year: Optional[int] = None
    venue: str = ""
    entry_type: str = "article"
    abstract: str = ""
    tldr: str = ""
    arxiv_id: str = ""
    abs_url: str = ""
    pdf_url: str = ""
    html_url: str = ""
    project_urls: list[str] = field(default_factory=list)
    doi: str = ""
    related_doi: str = ""
    paper_url: str = ""
    page_url: str = ""
    title_bib: str = ""
    published: str = ""
    updated: str = ""
    primary_category: str = ""
    categories: list[str] = field(default_factory=list)
    topics: list[str] = field(default_factory=list)
    keywords: list[str] = field(default_factory=list)
    bibtex: str = ""
    bibtex_enriched: str = ""
    is_first_author: bool = False

    @property
    def abstract_label(self) -> str:
        """Identify the abstract host independently of the publication venue."""
        host = urllib.parse.urlsplit(self.abs_url).hostname
        return {
            "arxiv.org": "arXiv",
            "www.arxiv.org": "arXiv",
            "openreview.net": "OpenReview",
            "proceedings.iclr.cc": "Proceedings",
        }.get(host, "Paper")

    def to_dict(
        self,
        include_bibtex: bool = True,
        include_abstract: bool = True,
    ) -> dict[str, Any]:
        """Serialize paper metadata to a JSON-compatible dictionary."""
        data: dict[str, Any] = {
            "citekey": self.citekey,
            "title": self.title,
            "authors": self.authors,
            "authors_bib": self.authors_bib,
            "year": self.year,
            "venue": self.venue,
            "entry_type": self.entry_type,
            "tldr": self.tldr,
            "arxiv_id": self.arxiv_id or None,
            "abs_url": self.abs_url or None,
            "pdf_url": self.pdf_url or None,
            "html_url": self.html_url or None,
            "project_urls": self.project_urls,
            "doi": self.doi or None,
            "related_doi": self.related_doi or None,
            "paper_url": self.paper_url or None,
            "page_url": self.page_url or None,
            "title_bib": self.title_bib or self.title,
            "published": self.published or None,
            "primary_category": self.primary_category or None,
            "categories": self.categories,
            "topics": self.topics,
            "keywords": self.keywords,
            "is_first_author": self.is_first_author,
        }
        if include_abstract:
            data["abstract"] = self.abstract
        if include_bibtex:
            data["bibtex"] = self.bibtex
            data["bibtex_enriched"] = self.bibtex_enriched
        return data


def _clean_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _clean_url(url: str) -> str:
    cleaned = (url or "").strip()
    while cleaned and cleaned[-1] in ".,;:!?'\"":
        cleaned = cleaned[:-1]
    while cleaned.endswith(")") and cleaned.count(")") > cleaned.count("("):
        cleaned = cleaned[:-1]
    while cleaned.endswith("]") and cleaned.count("]") > cleaned.count("["):
        cleaned = cleaned[:-1]
    return cleaned


def _dedupe_urls(urls: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for raw in urls:
        u = _clean_url(raw)
        if not u or not (u.startswith("http://") or u.startswith("https://")):
            continue
        key = u.rstrip("/")
        if key not in seen:
            seen.add(key)
            result.append(u)
    return result


def _parse_year(value: Any) -> Optional[int]:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value if 1900 <= value <= 2100 else None
    text = str(value).strip()
    match = re.search(r"\b(19\d{2}|20\d{2})\b", text)
    return int(match.group(1)) if match else None


def _extract_arxiv_id(*candidates: Optional[str]) -> str:
    for text in candidates:
        if not text:
            continue
        match = _ARXIV_ID_RE.search(text)
        if match:
            return re.sub(r"v\d+$", "", match.group(1))
        plain = re.fullmatch(r"\s*([0-9]{4}\.[0-9]{4,5})(?:v\d+)?\s*", text)
        if plain:
            return plain.group(1)
    return ""


def _parse_bib_authors(authors_bib: str) -> list[str]:
    if not authors_bib:
        return []
    parts = re.split(r"\s+and\s+", _clean_whitespace(authors_bib))
    names: list[str] = []
    for part in parts:
        part = part.strip().strip("{}")
        if not part:
            continue
        if part.lower() == "others":
            names.append("et al.")
            continue
        if "," in part:
            chunks = [c.strip() for c in part.split(",") if c.strip()]
            if len(chunks) >= 2:
                names.append(f"{' '.join(chunks[1:])} {chunks[0]}")
                continue
        names.append(part)
    return names


def _is_yuxuan_first_author(authors: list[str], authors_bib: str) -> bool:
    candidates: list[str] = []
    if authors:
        candidates.append(authors[0])
    if authors_bib:
        candidates.append(re.split(r"\s+and\s+", authors_bib, maxsplit=1)[0])
    for cand in candidates:
        norm = re.sub(r"[^a-z]+", " ", cand.lower()).strip()
        if norm in {"yuxuan zhang", "zhang yuxuan"}:
            return True
    return False


def _first_sentence(text: str, max_len: int = 240) -> str:
    clean = _clean_whitespace(text)
    if not clean:
        return ""
    match = re.search(r"^(.+?[.!?])(?:\s+[A-Z0-9]|$)", clean)
    sent = match.group(1) if match else clean
    if len(sent) > max_len:
        return sent[: max_len - 1].rstrip() + "…"
    return sent


def _infer_topics(
    title: str,
    abstract: str,
    venue: str,
    categories: list[str],
    citekey: str,
) -> list[str]:
    primary_text = f"{citekey} {title} {venue}"
    topics: list[str] = []
    for topic_name, pattern in _TOPIC_RULES:
        if pattern.search(primary_text):
            topics.append(topic_name)
    if not topics and abstract:
        for topic_name, pattern in _TOPIC_RULES:
            if pattern.search(abstract):
                topics.append(topic_name)
    if not topics:
        cat_set = set(categories)
        if "cs.CV" in cat_set:
            topics.append("Multimodal & Video Generation / Evaluation")
        elif "cs.IR" in cat_set:
            topics.append("Retrieval, Embeddings & Academic AI")
        elif "cs.SE" in cat_set:
            topics.append("Coding & CLI Agents")
        else:
            topics.append("Agentic AI & LLMs")
    return topics


def _infer_keywords(
    title: str,
    topics: list[str],
    categories: list[str],
    citekey: str,
) -> list[str]:
    keywords: list[str] = []
    seen: set[str] = set()

    def _add(item: str) -> None:
        val = item.strip()
        low = val.lower()
        if val and low not in seen and low not in _STOPWORDS and len(val) >= 2:
            seen.add(low)
            keywords.append(val)

    # Extract paper short name / acronym before colon if present
    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 40:
            _add(prefix)

    for tok in re.findall(r"[A-Za-z0-9][A-Za-z0-9._-]{1,}", title):
        if tok.lower() not in _STOPWORDS and len(tok) >= 3:
            _add(tok)

    for cat in categories:
        _add(cat)

    for topic in topics:
        for word in re.findall(r"[A-Za-z][A-Za-z0-9-]+", topic):
            if word.lower() not in _STOPWORDS and len(word) >= 3:
                _add(word)

    _add(citekey)
    return keywords[:20]


def _build_bibtex(
    citekey: str,
    entry_type: str,
    title: str,
    authors_bib: str,
    venue: str,
    year: Optional[int],
    pages: Optional[str] = None,
    volume: Optional[str] = None,
    organization: Optional[str] = None,
) -> str:
    venue_field = "booktitle" if entry_type == "inproceedings" else "journal"
    lines = [f"@{entry_type}{{{citekey},"]
    lines.append(f"  title={{{title}}},")
    if authors_bib:
        lines.append(f"  author={{{authors_bib}}},")
    if venue:
        lines.append(f"  {venue_field}={{{venue}}},")
    if volume:
        lines.append(f"  volume={{{volume}}},")
    if pages:
        lines.append(f"  pages={{{pages}}},")
    if year is not None:
        lines.append(f"  year={{{year}}},")
    if organization:
        lines.append(f"  organization={{{organization}}},")
    # Remove trailing comma on final field
    if len(lines) > 1 and lines[-1].endswith(","):
        lines[-1] = lines[-1][:-1]
    lines.append("}")
    return "\n".join(lines)


def _enrich_bibtex(
    raw_bib: str,
    *,
    arxiv_id: str,
    abs_url: str,
    primary_category: str,
    doi: str,
    project_urls: list[str],
) -> str:
    """Add url/eprint/archivePrefix/primaryClass/doi/note fields without duplication."""
    bib = (raw_bib or "").strip()
    if not bib:
        return ""

    existing_fields = {
        m.group(1).lower()
        for m in re.finditer(r"^\s*([a-zA-Z0-9_-]+)\s*=", bib, re.MULTILINE)
    }

    extras: list[tuple[str, str]] = []
    if arxiv_id:
        if "eprint" not in existing_fields:
            extras.append(("eprint", arxiv_id))
        if "archiveprefix" not in existing_fields:
            extras.append(("archivePrefix", "arXiv"))
        if primary_category and "primaryclass" not in existing_fields:
            extras.append(("primaryClass", primary_category))
    preferred_url = abs_url or (project_urls[0] if project_urls else "")
    if preferred_url and "url" not in existing_fields:
        extras.append(("url", preferred_url))
    if doi and "doi" not in existing_fields:
        extras.append(("doi", doi))
    if project_urls and "note" not in existing_fields:
        if project_urls[0] != preferred_url:
            extras.append(("note", f"Project/Code: {project_urls[0]}"))

    if not extras:
        return bib

    close_idx = bib.rfind("}")
    if close_idx == -1:
        return bib

    prefix = bib[:close_idx].rstrip()
    if prefix and not prefix.endswith(",") and not prefix.endswith("{"):
        prefix += ","
    extra_lines = "\n".join(f"  {k}={{{v}}}," for k, v in extras)
    if extra_lines.endswith(","):
        extra_lines = extra_lines[:-1]
    return f"{prefix}\n{extra_lines}\n}}"


def parse_bibtex_text(bib_text: str) -> list[dict[str, Any]]:
    """Parse a BibTeX document into a list of raw entry dictionaries."""
    entries: list[dict[str, Any]] = []
    text = bib_text or ""
    n = len(text)
    i = 0

    while i < n:
        at_idx = text.find("@", i)
        if at_idx == -1:
            break
        m_type = re.match(r"@([a-zA-Z]+)\s*([{(])", text[at_idx:])
        if not m_type:
            i = at_idx + 1
            continue

        entry_type = m_type.group(1).lower()
        open_delim = m_type.group(2)
        close_delim = "}" if open_delim == "{" else ")"
        start_body = at_idx + m_type.end()

        # Find balanced closing delimiter for the full entry
        depth = 1
        j = start_body
        in_quotes = False
        while j < n and depth > 0:
            ch = text[j]
            if ch == '"' and (j == 0 or text[j - 1] != "\\"):
                in_quotes = not in_quotes
            elif not in_quotes:
                if ch == open_delim:
                    depth += 1
                elif ch == close_delim:
                    depth -= 1
            j += 1

        if depth != 0:
            break

        raw_entry = text[at_idx:j].strip()
        body = text[start_body : j - 1].strip()
        i = j

        if entry_type in {"comment", "preamble", "string"}:
            continue

        comma_idx = body.find(",")
        if comma_idx == -1:
            continue
        citekey = body[:comma_idx].strip()
        fields_str = body[comma_idx + 1 :]
        fields: dict[str, str] = {}

        # Parse key = value pairs inside fields_str
        k = 0
        m_len = len(fields_str)
        while k < m_len:
            while k < m_len and fields_str[k] in " \t\r\n,":
                k += 1
            if k >= m_len:
                break
            m_key = re.match(r"([a-zA-Z0-9_-]+)\s*=\s*", fields_str[k:])
            if not m_key:
                break
            field_name = m_key.group(1).lower()
            k += m_key.end()
            if k >= m_len:
                break

            ch = fields_str[k]
            if ch == "{":
                d = 1
                k += 1
                v_start = k
                while k < m_len and d > 0:
                    if fields_str[k] == "{":
                        d += 1
                    elif fields_str[k] == "}":
                        d -= 1
                    k += 1
                val = fields_str[v_start : k - 1]
            elif ch == '"':
                k += 1
                v_start = k
                while k < m_len:
                    if fields_str[k] == '"' and fields_str[k - 1] != "\\":
                        break
                    k += 1
                val = fields_str[v_start:k]
                k += 1
            else:
                v_start = k
                while k < m_len and fields_str[k] not in ",\r\n":
                    k += 1
                val = fields_str[v_start:k]

            fields[field_name] = _clean_whitespace(val)

        venue = fields.get("journal") or fields.get("booktitle") or ""
        arxiv_id = _extract_arxiv_id(fields.get("eprint"), venue, fields.get("url"))
        entries.append(
            {
                "citekey": citekey,
                "entry_type": entry_type,
                "title": fields.get("title", ""),
                "authors_bib": fields.get("author", ""),
                "venue_bib": venue,
                "year": _parse_year(fields.get("year")),
                "pages": fields.get("pages"),
                "volume": fields.get("volume"),
                "organization": fields.get("organization"),
                "doi": fields.get("doi", ""),
                "url": fields.get("url", ""),
                "arxiv_id": arxiv_id,
                "bibtex": raw_entry,
            }
        )

    return entries


def _coerce_str_list(value: Any) -> list[str]:
    if not value:
        return []
    if isinstance(value, str):
        return [v.strip() for v in re.split(r"[,;]", value) if v.strip()]
    if isinstance(value, list):
        out: list[str] = []
        for item in value:
            if isinstance(item, str) and item.strip():
                out.append(item.strip())
            elif isinstance(item, dict) and item.get("name"):
                out.append(str(item["name"]).strip())
        return out
    return []


def normalize_paper(raw: dict[str, Any]) -> Paper:
    """Normalize any supported JSON or BibTeX paper record into a ``Paper``."""
    arxiv = raw.get("arxiv") if isinstance(raw.get("arxiv"), dict) else {}

    citekey = str(raw.get("citekey") or raw.get("key") or raw.get("id") or "").strip()
    entry_type = str(raw.get("entry_type") or raw.get("type") or "article").strip().lower()
    title = _clean_whitespace(str(raw.get("title") or arxiv.get("title_arxiv") or ""))

    authors_bib = _clean_whitespace(
        str(raw.get("authors_bib") or raw.get("author") or "")
    )
    raw_authors = (
        raw.get("authors_full")
        or raw.get("authors_list")
        or raw.get("authors")
        or arxiv.get("authors_full")
    )
    if isinstance(raw_authors, list) and raw_authors:
        authors = _coerce_str_list(raw_authors)
    elif isinstance(raw_authors, str) and raw_authors.strip():
        if " and " in raw_authors:
            authors = _parse_bib_authors(raw_authors)
            if not authors_bib:
                authors_bib = _clean_whitespace(raw_authors)
        else:
            authors = [a.strip() for a in raw_authors.split(",") if a.strip()]
    else:
        authors = _parse_bib_authors(authors_bib)

    if not authors_bib and authors:
        authors_bib = " and ".join(authors)

    venue = _clean_whitespace(
        str(
            raw.get("venue")
            or raw.get("venue_bib")
            or raw.get("journal")
            or raw.get("booktitle")
            or arxiv.get("journal_ref")
            or ""
        )
    )

    year = _parse_year(raw.get("year"))
    if year is None:
        year = _parse_year(raw.get("published") or arxiv.get("published"))

    abstract = _clean_whitespace(str(raw.get("abstract") or arxiv.get("abstract") or ""))
    tldr = _clean_whitespace(
        str(raw.get("tldr") or raw.get("summary") or raw.get("one_liner") or "")
    )
    if not tldr and abstract:
        tldr = _first_sentence(abstract)

    urls_dict = raw.get("urls") if isinstance(raw.get("urls"), dict) else {}

    bibtex_raw = str(raw.get("bibtex") or raw.get("bibtex_raw") or "").strip()
    arxiv_id = _extract_arxiv_id(
        str(raw.get("arxiv_id") or ""),
        str(arxiv.get("arxiv_id") or ""),
        venue,
        str(
            raw.get("abs_url")
            or raw.get("arxiv_url")
            or urls_dict.get("abstract")
            or urls_dict.get("arxiv_abs")
            or raw.get("url")
            or ""
        ),
        bibtex_raw,
    )

    abs_url = _clean_url(
        str(
            raw.get("abs_url")
            or raw.get("arxiv_url")
            or urls_dict.get("abstract")
            or urls_dict.get("arxiv_abs")
            or arxiv.get("abs_url")
            or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "")
        )
    )
    pdf_url = _clean_url(
        str(
            raw.get("pdf_url")
            or urls_dict.get("pdf")
            or urls_dict.get("arxiv_pdf")
            or arxiv.get("pdf_url")
            or (f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else "")
        )
    )
    html_url = _clean_url(
        str(
            raw.get("html_url")
            or urls_dict.get("arxiv_html")
            or arxiv.get("html_url")
            or (f"https://arxiv.org/html/{arxiv_id}" if arxiv_id else "")
        )
    )

    project_candidates: list[str] = []
    for key in (
        "project_urls",
        "extracted_urls",
        "urls",
        "code_urls",
    ):
        val = raw.get(key)
        if isinstance(val, list):
            project_candidates.extend(str(v) for v in val if v)
        elif isinstance(val, str):
            project_candidates.append(val)
    if urls_dict:
        for ukey in ("project", "code", "huggingface"):
            uval = urls_dict.get(ukey)
            if isinstance(uval, str) and uval:
                project_candidates.append(uval)
        extra_urls = urls_dict.get("extra")
        if isinstance(extra_urls, list):
            project_candidates.extend(str(v) for v in extra_urls if v)
    for key in ("project_url", "code_url", "github_url", "homepage", "url"):
        val = raw.get(key)
        if isinstance(val, str) and val and val != abs_url and val != pdf_url:
            project_candidates.append(val)
    if isinstance(arxiv.get("extracted_urls"), list):
        project_candidates.extend(str(v) for v in arxiv["extracted_urls"] if v)
    excluded_urls = {
        u.rstrip("/") for u in (abs_url, pdf_url, html_url) if u
    }
    project_urls = _dedupe_urls(
        u for u in project_candidates if u.rstrip("/") not in excluded_urls
    )

    doi = str(raw.get("doi") or arxiv.get("doi") or "").strip()
    published = str(raw.get("published") or arxiv.get("published") or "").strip()
    updated = str(raw.get("updated") or arxiv.get("updated") or "").strip()

    categories = _coerce_str_list(raw.get("categories") or arxiv.get("categories"))
    primary_category = str(
        raw.get("primary_category")
        or arxiv.get("primary_category")
        or (categories[0] if categories else "")
    ).strip()
    if primary_category and primary_category not in categories:
        categories = [primary_category, *categories]

    topics = _coerce_str_list(
        raw.get("topics") or raw.get("topic") or raw.get("tags")
    )
    primary_topic = str(raw.get("primary_topic") or "").strip()
    if primary_topic and primary_topic not in topics:
        topics = [primary_topic, *topics]
    if not topics:
        topics = _infer_topics(title, abstract, venue, categories, citekey)

    keywords = _coerce_str_list(raw.get("keywords"))
    if not keywords:
        keywords = _infer_keywords(title, topics, categories, citekey)

    if not bibtex_raw:
        bibtex_raw = _build_bibtex(
            citekey=citekey,
            entry_type=entry_type,
            title=title,
            authors_bib=authors_bib,
            venue=venue,
            year=year,
            pages=raw.get("pages"),
            volume=raw.get("volume"),
            organization=raw.get("organization"),
        )

    bibtex_enriched = str(
        raw.get("bibtex_enriched") or raw.get("enriched_bibtex") or ""
    ).strip()
    if not bibtex_enriched:
        bibtex_enriched = _enrich_bibtex(
            bibtex_raw,
            arxiv_id=arxiv_id,
            abs_url=abs_url,
            primary_category=primary_category,
            doi=doi,
            project_urls=project_urls,
        )

    if isinstance(raw.get("is_first_author"), bool):
        is_first = raw["is_first_author"]
    else:
        is_first = _is_yuxuan_first_author(authors, authors_bib)

    return Paper(
        citekey=citekey,
        title=title,
        authors=authors,
        authors_bib=authors_bib,
        year=year,
        venue=venue,
        entry_type=entry_type,
        abstract=abstract,
        tldr=tldr,
        arxiv_id=arxiv_id,
        abs_url=abs_url,
        pdf_url=pdf_url,
        html_url=html_url,
        project_urls=project_urls,
        doi=doi,
        related_doi=str(raw.get("related_doi") or "").strip(),
        paper_url=_clean_url(str(raw.get("paper_url") or urls_dict.get("publication") or abs_url)),
        page_url=_clean_url(str(raw.get("page_url") or urls_dict.get("portal") or "")),
        title_bib=str(raw.get("title_bib") or title),
        published=published,
        updated=updated,
        primary_category=primary_category,
        categories=categories,
        topics=topics,
        keywords=keywords,
        bibtex=bibtex_raw,
        bibtex_enriched=bibtex_enriched,
        is_first_author=is_first,
    )


def _tokenize(text: str) -> list[str]:
    """Tokenize text while preserving compound identifiers and their sub-tokens."""
    if not text:
        return []
    tokens: list[str] = []
    for raw in _TOKEN_RE.findall(text.lower()):
        tokens.append(raw)
        if any(sep in raw for sep in ("-", "_", ".")):
            for part in re.split(r"[-_.]+", raw):
                if len(part) >= 2 and part != raw:
                    tokens.append(part)
    return tokens


class CitationCorpus:
    """In-memory citation corpus with field-weighted BM25 search and exports."""

    FIELD_WEIGHTS: dict[str, float] = {
        "citekey": 4.5,
        "title": 4.0,
        "topics": 3.0,
        "keywords": 2.8,
        "authors": 2.2,
        "venue": 1.8,
        "abstract": 1.5,
    }

    def __init__(
        self,
        papers: list[Paper],
        source: str = "unknown",
        repo_root: Optional[Path] = None,
    ) -> None:
        self.papers: list[Paper] = papers
        self.source: str = source
        self.repo_root: Optional[Path] = repo_root
        self._by_key: dict[str, Paper] = {p.citekey.lower(): p for p in papers}
        self._build_index()

    def _paper_fields(self, paper: Paper) -> dict[str, str]:
        return {
            "citekey": f"{paper.citekey} {paper.arxiv_id}",
            "title": paper.title,
            "topics": " ".join(paper.topics),
            "keywords": " ".join(paper.keywords + paper.categories),
            "authors": " ".join(paper.authors) + " " + paper.authors_bib,
            "venue": f"{paper.venue} {paper.year or ''}",
            "abstract": paper.abstract,
        }

    def _build_index(self) -> None:
        self._by_author: dict[str, list[Paper]] = defaultdict(list)
        self._doc_field_tf: list[dict[str, Counter[str]]] = []
        self._doc_field_len: list[dict[str, int]] = []
        self._avg_field_len: dict[str, float] = {}
        df: Counter[str] = Counter()

        field_totals: dict[str, int] = defaultdict(int)
        for paper in self.papers:
            # Keep the published byline intact. A repeated name on one paper
            # still counts as a single search hit for that paper.
            for name in {_clean_whitespace(a).casefold() for a in paper.authors}:
                if name not in ("", "others", "et al."):
                    self._by_author[name].append(paper)
            fields = self._paper_fields(paper)
            tf_map: dict[str, Counter[str]] = {}
            len_map: dict[str, int] = {}
            doc_terms: set[str] = set()
            for fname, text in fields.items():
                toks = _tokenize(text)
                tf_map[fname] = Counter(toks)
                len_map[fname] = len(toks)
                field_totals[fname] += len(toks)
                doc_terms.update(toks)
            self._doc_field_tf.append(tf_map)
            self._doc_field_len.append(len_map)
            for term in doc_terms:
                df[term] += 1

        n_docs = max(len(self.papers), 1)
        for fname in self.FIELD_WEIGHTS:
            self._avg_field_len[fname] = max(field_totals[fname] / n_docs, 1.0)

        self._idf: dict[str, float] = {
            term: math.log((n_docs - freq + 0.5) / (freq + 0.5) + 1.0)
            for term, freq in df.items()
        }

    def _matches_filters(self, paper: Paper, topic: str, year: int) -> bool:
        if year and year > 0 and paper.year != year:
            return False
        if topic and topic.strip():
            needle = topic.strip().lower()
            hay = " ".join(paper.topics + paper.keywords + paper.categories).lower()
            if needle not in hay:
                return False
        return True

    def search(
        self,
        query: str = "",
        topic: str = "",
        year: int = 0,
        limit: int = 10,
    ) -> list[tuple[Paper, float]]:
        """Search papers with field-weighted BM25 scoring and optional filters."""
        limit = max(1, min(int(limit or 10), max(len(self.papers), 1)))
        clean_query = _clean_whitespace(query)

        if not clean_query:
            filtered = [
                (p, 1.0) for p in self.papers if self._matches_filters(p, topic, year)
            ]
            filtered.sort(key=lambda item: item[0].citekey)
            filtered.sort(
                key=lambda item: (item[0].year or 0, item[0].published or ""),
                reverse=True,
            )
            return filtered[:limit]

        q_lower = clean_query.lower()
        # Treat identifiers as lookups. A missing DOI must never match unrelated
        # papers merely because their identifiers share a publisher prefix.
        doi_url = re.match(r"https?://(?:dx\.)?doi\.org/([^?#]+)", q_lower)
        key = doi_url[1] if doi_url else re.sub(r"^doi:\s*", "", q_lower)
        arxiv = re.fullmatch(
            r"(?:arxiv:\s*|https?://(?:www\.)?arxiv\.org/(?:abs|pdf|html)/|10\.48550/arxiv\.)?"
            r"(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?(?:[?#]\S*)?", key
        )
        if arxiv:
            exact = [p for p in self.papers if p.arxiv_id == arxiv[1]]
        elif re.fullmatch(r"10\.\d{4,9}/\S+", key):
            exact = [p for p in self.papers if key in (p.doi.lower(), p.related_doi.lower())]
        elif q_lower.startswith(("http://", "https://")):
            exact = [p for p in self.papers if clean_query in (
                p.paper_url, p.page_url, p.abs_url, p.pdf_url, p.html_url, *p.project_urls
            )]
        elif q_lower in self._by_key:
            exact = [self._by_key[q_lower]]
        else:
            exact = [p for p in self.papers if q_lower in (p.title.lower(), p.title_bib.lower())]
            if not exact:
                exact = self._by_author.get(clean_query.casefold())
        if exact is not None:
            return [(p, 100.0) for p in exact if self._matches_filters(p, topic, year)][:limit]

        raw_terms = _tokenize(clean_query)
        q_terms = [t for t in raw_terms if t not in _STOPWORDS] or raw_terms
        unique_q_terms = list(dict.fromkeys(q_terms))

        k1 = 1.5
        b = 0.75
        scored: list[tuple[Paper, float]] = []

        for idx, paper in enumerate(self.papers):
            if not self._matches_filters(paper, topic, year):
                continue

            score = 0.0
            title_lower = paper.title.lower()
            if len(q_lower) >= 3 and q_lower in title_lower:
                score += 8.0
            elif len(q_lower) >= 4 and q_lower in paper.abstract.lower():
                score += 2.5

            tf_map = self._doc_field_tf[idx]
            len_map = self._doc_field_len[idx]

            matched_terms = 0
            for term in unique_q_terms:
                idf = self._idf.get(term, 0.0)
                term_hit = False
                if idf > 0.0:
                    for fname, weight in self.FIELD_WEIGHTS.items():
                        tf = tf_map[fname].get(term, 0)
                        if tf > 0:
                            term_hit = True
                            dl = len_map[fname]
                            avgdl = self._avg_field_len[fname]
                            denom = tf + k1 * (1.0 - b + b * (dl / avgdl))
                            score += weight * idf * ((tf * (k1 + 1.0)) / denom)

                # Helpful substring fallback for compound names (e.g., "website" -> "WebsiteBench")
                if not term_hit and len(term) >= 4:
                    if term in paper.citekey.lower():
                        score += 3.2
                        term_hit = True
                    elif term in title_lower:
                        score += 2.6
                        term_hit = True
                    elif any(term in tp.lower() for tp in paper.topics):
                        score += 1.6
                        term_hit = True
                    elif term in paper.abstract.lower():
                        score += 0.8
                        term_hit = True

                if term_hit:
                    matched_terms += 1

            # Mild coverage bonus when multiple query terms co-occur
            if len(unique_q_terms) > 1 and matched_terms > 1:
                score *= 1.0 + 0.12 * (matched_terms / len(unique_q_terms))

            if score > 0.0:
                scored.append((paper, round(score, 4)))

        scored.sort(
            key=lambda item: (item[1], item[0].year or 0, item[0].published or ""),
            reverse=True,
        )
        return scored[:limit]

    def get_paper(self, citekey: str) -> Optional[Paper]:
        """Look up a paper by citekey (case-insensitive)."""
        return self._by_key.get((citekey or "").strip().lower())

    def suggest_citekeys(self, citekey: str, n: int = 5) -> list[str]:
        """Return close citekey suggestions for a typo or partial key."""
        needle = (citekey or "").strip().lower()
        all_keys = [p.citekey for p in self.papers]
        if not needle:
            return all_keys[:n]
        substr = [k for k in all_keys if needle in k.lower()]
        if substr:
            return substr[:n]
        return difflib.get_close_matches(needle, all_keys, n=n, cutoff=0.4)

    def get_bibtex(
        self,
        citekeys: list[str],
        enriched: bool = False,
    ) -> tuple[str, list[str]]:
        """Fetch BibTeX entries for one or more citekeys.

        Returns ``(combined_bibtex, missing_citekeys)``.
        """
        entries: list[str] = []
        missing: list[str] = []
        seen: set[str] = set()
        for key in citekeys:
            k_clean = (key or "").strip()
            if not k_clean:
                continue
            paper = self.get_paper(k_clean)
            if paper is None:
                missing.append(k_clean)
                continue
            if paper.citekey in seen:
                continue
            seen.add(paper.citekey)
            entries.append(paper.bibtex_enriched if enriched else paper.bibtex)
        return "\n\n".join(entries), missing

    def list_topics(self) -> list[dict[str, Any]]:
        """List all corpus topics sorted by paper count descending."""
        by_topic: dict[str, list[str]] = defaultdict(list)
        for paper in self.papers:
            for topic in paper.topics:
                by_topic[topic].append(paper.citekey)
        result = [
            {
                "topic": topic,
                "count": len(keys),
                "sample_citekeys": keys[:8],
            }
            for topic, keys in by_topic.items()
        ]
        result.sort(key=lambda item: (-item["count"], item["topic"]))
        return result

    def get_corpus_stats(self) -> dict[str, Any]:
        """Return aggregate corpus statistics."""
        by_year: Counter[str] = Counter()
        by_type: Counter[str] = Counter()
        by_category: Counter[str] = Counter()
        by_topic: Counter[str] = Counter()
        first_author_keys: list[str] = []
        arxiv_count = 0
        with_project_urls = 0

        for p in self.papers:
            by_year[str(p.year) if p.year is not None else "unspecified"] += 1
            by_type[p.entry_type] += 1
            if p.primary_category:
                by_category[p.primary_category] += 1
            for t in p.topics:
                by_topic[t] += 1
            if p.is_first_author:
                first_author_keys.append(p.citekey)
            if p.arxiv_id:
                arxiv_count += 1
            if p.project_urls:
                with_project_urls += 1

        numeric_years = sorted(p.year for p in self.papers if p.year is not None)
        latest = sorted(
            self.papers,
            key=lambda p: (p.year or 0, p.published or ""),
            reverse=True,
        )[:5]

        return {
            "total_papers": len(self.papers),
            "year_range": {
                "min": numeric_years[0] if numeric_years else None,
                "max": numeric_years[-1] if numeric_years else None,
            },
            "papers_by_year": dict(sorted(by_year.items(), reverse=True)),
            "papers_by_entry_type": dict(by_type.most_common()),
            "papers_by_topic": dict(by_topic.most_common()),
            "papers_by_primary_category": dict(by_category.most_common()),
            "arxiv_matched": arxiv_count,
            "with_project_or_code_urls": with_project_urls,
            "first_author_count": len(first_author_keys),
            "first_author_citekeys": first_author_keys,
            "latest_papers": [
                {"citekey": p.citekey, "year": p.year, "title": p.title} for p in latest
            ],
            "source": self.source,
        }

    def get_raw_bib(self) -> str:
        """Return raw CITEME.bib text from disk if present, else joined entries."""
        if self.repo_root is not None:
            bib_path = self.repo_root / "CITEME.bib"
            if bib_path.is_file():
                return bib_path.read_bytes().decode("utf-8")
        return "\n\n".join(p.bibtex for p in self.papers) + "\n"

    def get_llms_full(self) -> str:
        """Return local llms-full.txt if available, else synthesize markdown catalog."""
        if self.repo_root is not None:
            for rel in ("llms-full.txt", "docs/llms-full.txt"):
                path = self.repo_root / rel
                if path.is_file():
                    return path.read_bytes().decode("utf-8")
        return self.export_markdown()

    def get_papers_json(self) -> str:
        """Return the full structured JSON payload of the normalized corpus."""
        payload = {
            "name": "yuxuan-citation-hub",
            "version": "1.0.1",
            "homepage": "https://yuxuan.world/citation/",
            "repository": "https://github.com/reacher-z/citation",
            "source": self.source,
            "count": len(self.papers),
            "papers": [p.to_dict(include_bibtex=True, include_abstract=True) for p in self.papers],
        }
        return json.dumps(payload, indent=2, ensure_ascii=False)

    def export_bibtex(self, enriched: bool = False) -> str:
        """Export every paper in the corpus as BibTeX."""
        if not enriched:
            return self.get_raw_bib()
        return "\n\n".join(p.bibtex_enriched for p in self.papers) + "\n"

    def export_markdown(self) -> str:
        """Synthesize an LLM-friendly Markdown catalog of the entire corpus."""
        stats = self.get_corpus_stats()
        lines: list[str] = [
            "# Yuxuan Zhang, Frontier Lab Research Scientist — Research Citation Corpus",
            "",
            "> Canonical BibTeX & metadata catalog from `reacher-z/citation`.",
            f"> Total papers: **{stats['total_papers']}** | "
            f"First-author papers: **{stats['first_author_count']}** | "
            f"Homepage: https://yuxuan.world/citation/",
            "",
            "## Topics",
            "",
        ]
        for t in self.list_topics():
            lines.append(f"- **{t['topic']}** ({t['count']}): {', '.join(f'`{k}`' for k in t['sample_citekeys'])}")
        lines.append("")
        lines.append("## Papers")
        lines.append("")
        for idx, p in enumerate(self.papers, start=1):
            yr = str(p.year) if p.year is not None else "n.d."
            lines.append(f"### {idx}. {p.title} (`{p.citekey}`, {yr})")
            lines.append("")
            if p.authors:
                author_preview = ", ".join(p.authors[:10])
                if len(p.authors) > 10:
                    author_preview += f", … ({len(p.authors)} authors)"
                lines.append(f"- **Authors**: {author_preview}")
            if p.venue:
                lines.append(f"- **Venue**: {p.venue}")
            if p.abs_url:
                lines.append(f"- **{p.abstract_label}**: {p.abs_url}")
            if p.project_urls:
                lines.append(f"- **Project/Code**: {', '.join(p.project_urls)}")
            if p.topics:
                lines.append(f"- **Topics**: {', '.join(p.topics)}")
            if p.abstract:
                lines.append(f"- **Abstract**: {p.abstract}")
            lines.append("")
            lines.append("```bibtex")
            lines.append(p.bibtex)
            lines.append("```")
            lines.append("")
        return "\n".join(lines)


def _extract_records_from_json(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        if payload.get("citekey") and payload.get("bibtex"):
            return [payload]
        for key in ("papers", "items", "entries", "records"):
            val = payload.get(key)
            if isinstance(val, list):
                return [item for item in val if isinstance(item, dict)]
    raise ValueError("Unsupported JSON corpus structure; expected a list or {'papers': [...]}")


def _load_from_path(path: Path) -> tuple[list[Paper], str, Optional[Path]]:
    resolved = path.resolve()
    text = resolved.read_text(encoding="utf-8")
    if resolved.suffix.lower() == ".bib":
        records = parse_bibtex_text(text)
    else:
        records = _extract_records_from_json(json.loads(text))
    papers = [normalize_paper(rec) for rec in records if rec.get("citekey") or rec.get("key") or rec.get("id")]
    # Only serve companion files belonging to this catalog. A custom source
    # or a remote query must never serve the installed snapshot's raw BibTeX.
    root = None
    if resolved.name == "CITEME.bib":
        root = resolved.parent
    elif resolved.match("data/papers.json") or resolved.match("data/raw_metadata.json"):
        root = resolved.parents[1]
    elif resolved.match("docs/api/v1/papers.json"):
        root = resolved.parents[2]
    return papers, f"local:{resolved}", root


def _fetch_remote(
    timeout: float = 15.0,
    cache_path: Optional[Path] = DEFAULT_CACHE_PATH,
) -> tuple[list[Paper], str]:
    last_err: Optional[Exception] = None
    headers = {"User-Agent": "yuxuan-citation-hub/1.0.1 (+https://github.com/reacher-z/citation)"}
    for url in REMOTE_PAPERS_URLS:
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw_text = resp.read().decode("utf-8")
            if url.endswith(".bib"):
                records = parse_bibtex_text(raw_text)
            else:
                records = _extract_records_from_json(json.loads(raw_text))
                if cache_path is not None:
                    try:
                        cache_path.parent.mkdir(parents=True, exist_ok=True)
                        cache_path.write_text(raw_text, encoding="utf-8")
                    except OSError:
                        pass
            papers = [
                normalize_paper(rec)
                for rec in records
                if rec.get("citekey") or rec.get("key") or rec.get("id")
            ]
            if papers:
                return papers, f"remote:{url}"
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, json.JSONDecodeError) as exc:
            last_err = exc
            continue
    raise RuntimeError(f"Failed to fetch remote citation corpus: {last_err}")


def _discover_local_file() -> Optional[Path]:
    # Wheels store the files inside mcp_server. A checkout (including an
    # editable install) keeps them one level up. Never use an MCP client's
    # working directory as an implicit source of citations.
    package = Path(__file__).resolve().parent
    base = package if (package / "data/papers.json").is_file() else package.parent
    relative_candidates = (
        Path("data/papers.json"),
        Path("docs/api/v1/papers.json"),
        Path("data/raw_metadata.json"),
        Path("CITEME.bib"),
    )
    for rel in relative_candidates:
        cand = base / rel
        if cand.is_file():
            return cand
    return None


def load_corpus(
    data_path: Union[str, Path, None] = None,
    *,
    remote: bool = False,
    cache_path: Optional[Path] = DEFAULT_CACHE_PATH,
    timeout: float = 15.0,
) -> CitationCorpus:
    """Load and index the citation corpus using local-first or remote-first resolution."""
    env_path = os.environ.get("YUXUAN_CITATION_DATA", "").strip()
    explicit = data_path or (env_path if env_path else None)

    if explicit is not None:
        papers, source, root = _load_from_path(Path(explicit))
        return CitationCorpus(papers=papers, source=source, repo_root=root)

    if remote:
        try:
            papers, source = _fetch_remote(timeout=timeout, cache_path=cache_path)
            return CitationCorpus(papers=papers, source=source, repo_root=None)
        except RuntimeError:
            # Graceful fallback to local files or cache when offline
            local_file = _discover_local_file()
            if local_file is not None:
                papers, source, root = _load_from_path(local_file)
                return CitationCorpus(papers=papers, source=f"{source} (offline-fallback)", repo_root=root)
            if cache_path is not None and cache_path.is_file():
                papers, source, root = _load_from_path(cache_path)
                return CitationCorpus(papers=papers, source=f"cache:{cache_path}", repo_root=root)
            raise

    local_file = _discover_local_file()
    if local_file is not None:
        papers, source, root = _load_from_path(local_file)
        return CitationCorpus(papers=papers, source=source, repo_root=root)

    if cache_path is not None and cache_path.is_file():
        papers, source, root = _load_from_path(cache_path)
        return CitationCorpus(papers=papers, source=f"cache:{cache_path}", repo_root=root)

    papers, source = _fetch_remote(timeout=timeout, cache_path=cache_path)
    return CitationCorpus(papers=papers, source=source, repo_root=None)
