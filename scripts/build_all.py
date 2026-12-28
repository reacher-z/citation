#!/usr/bin/env python3
"""Canonical build pipeline for the reacher-z/citation research bibliography.

Zero external dependencies (Python 3 standard library only).

Reads:
  - CITEME.bib                      (required; never modified)
  - data/raw_metadata.json          (optional; verified arXiv metadata)
  - data/enrichment_overrides.json  (optional; curated manual overrides)
  - data/publication_metadata.json  (optional; version-specific publication records)

Generates deterministically:
  - data/papers.json
  - data/papers.jsonl
  - data/papers.csv
  - data/papers.sqlite              (tables: metadata, papers, topics, paper_topics, papers_fts [FTS5])
  - data/cleaned.bib
  - topics/<slug>.md                (annotated bibliography per topic)
  - README.md                       (flagship repository landing page)
  - llms.txt                        (llmstxt.org compliant index)
  - llms-full.txt                   (complete single-file dump of all papers)

Optionally invokes downstream builders (unless skipped):
  - scripts/build_site.py           (skip with --skip-site)
  - hf_dataset/prepare_hf_dataset.py (skip with --skip-hf)
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import urllib.parse
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

if __package__:
    from .data_package import write_data_package
    from .linked_data import write_linked_data
    from .public_links import live_record
else:
    from data_package import write_data_package
    from linked_data import write_linked_data
    from public_links import live_record

# ---------------------------------------------------------------------------
# Repository & Author Constants (grounded in CITEME.bib, CITATION.cff, AGENTS.md)
# ---------------------------------------------------------------------------

SCHEMA_VERSION = "1.0.0"
REPO_OWNER = "reacher-z"
REPO_NAME = "citation"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"
BLOB_BASE_URL = f"{REPO_URL}/blob/main"
RAW_BASE_URL = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main"
SITE_URL = "https://yuxuan.world/citation"

AUTHOR_NAME = "Yuxuan Zhang"
AUTHOR_TITLE = "Yuxuan Zhang, Frontier Lab Research Scientist"
AUTHOR_HANDLE = "reacher-z"
AUTHOR_WEBSITE = "https://yuxuan.world"
AUTHOR_TWITTER = "https://x.com/ReacherZhang"
AUTHOR_HF = "https://huggingface.co/AgPerry"
HF_DATASET = "https://huggingface.co/datasets/AgPerry/agentic-ai-citations"
HF_SPACE = "https://huggingface.co/spaces/AgPerry/agentic-ai-citations-hub"
HF_MCP = "https://huggingface.co/spaces/AgPerry/citation-mcp"
REMOTE_MCP = "https://agperry-citation-mcp.hf.space/mcp"
REGISTRY_URL = "https://registry.modelcontextprotocol.io/v0.1/servers/io.github.reacher-z%2Fcitation/versions/latest"
# File-specific archive proof. Do not point an updated bibliography at an older snapshot.
ARCHIVED_SHA256 = "b32dce5018943c629007756e5552a4209d94a16aff1d181bbca10bb8d2d3dec3"
ARCHIVED_BIB = "https://archive.softwareheritage.org/api/1/content/sha1_git:ef8aaf0bb2affaedfd1cd552ee1ee3bf3d1aa2ff/raw/"

HF_COLLECTION = (
    "https://huggingface.co/collections/AgPerry/"
    "agentic-ai-and-multimodal-research-citations-6b2fb1777e784c03580e57f4"
)
AUTHOR_AFFILIATION = (
    "University of British Columbia (UBC) · "
    "Natural and Artificial Intelligence Lab · Tiger Lab @ Waterloo"
)

CODE_HOSTS = frozenset(
    {
        "github.com",
        "www.github.com",
        "gitlab.com",
        "www.gitlab.com",
        "huggingface.co",
        "www.huggingface.co",
        "bitbucket.org",
        "www.bitbucket.org",
        "codeberg.org",
    }
)

# ---------------------------------------------------------------------------
# Canonical Topic Taxonomy (8 clean slugs)
# ---------------------------------------------------------------------------

TOPIC_DEFINITIONS: list[dict[str, str]] = [
    {
        "slug": "agent-benchmarks",
        "name": "Agent Benchmarks & Real-World Evaluation",
        "short_name": "Agent Benchmarks",
        "description": (
            "Benchmarks and evaluation frameworks measuring real-world end-to-end "
            "agent workflows, structured output fidelity, everyday consultation, "
            "deep research reporting, and self-improvement capabilities."
        ),
        "overview": (
            "Evaluating large language model (LLM) agents requires moving beyond static "
            "question answering toward realistic, verifiable, long-horizon tasks. "
            "Research in this theme introduces expert-reviewed and market-validated "
            "benchmarks spanning browser-based website reconstruction, everyday online "
            "tasks across live web platforms, professional computer-use workflows, "
            "structured format generation, real-life consultation, deep research report "
            "synthesis, and interactive evaluation of agent harness creation and self-evolution.\n\n"
            "Across these evaluations, a recurring empirical finding emerges: frontier models "
            "frequently achieve strong partial progress on isolated sub-steps yet struggle "
            "with end-to-end state persistence, implicit user constraints, complex multi-step "
            "execution, and reliable self-correction. Together, these benchmarks provide "
            "rigorous, auditable testbeds for tracking practical agent reliability."
        ),
    },
    {
        "slug": "self-evolving-agents",
        "name": "Self-Evolving Agents & Agent Harnesses",
        "short_name": "Self-Evolving Agents",
        "description": (
            "Recursive self-improvement, agent harness engineering and cost theory, "
            "tool-space optimization, experience synthesis, early failure prediction, "
            "and agentic CLI foundation models."
        ),
        "overview": (
            "Modern agent performance depends not only on model weights, but also on the "
            "surrounding execution infrastructure—the agent harness—that coordinates context "
            "windows, tools, memory, verification, and iterative retries. Papers in this theme "
            "investigate how agents can recursively construct, optimize, and generalize their "
            "own harnesses, skills, and tool spaces from accumulated behavioral experience.\n\n"
            "Complementing empirical frameworks for open-world skill acquisition, modular "
            "recursive self-improvement, experience synthesis, and trajectory failure monitoring, "
            "this line of work also formalizes the computational resource costs of agent "
            "harnesses (communication, memory access, recomputation, and checkpointing) and "
            "develops foundation models tailored to long-horizon agentic CLI execution."
        ),
    },
    {
        "slug": "gui-web-agents",
        "name": "GUI, Browser & Web Agent Environments",
        "short_name": "GUI & Web Agents",
        "description": (
            "Executable dockerized website sandboxes, browser-as-world-model "
            "self-improvement, website rebuilding via exploration, everyday online "
            "workflows, and long-horizon GUI computer-use evaluation."
        ),
        "overview": (
            "Operating graphical user interfaces and live web applications is a central "
            "frontier for general-purpose AI agents. Research in this area addresses both "
            "sides of the web-agent stack: building faithful, deterministic, interactive "
            "environments and evaluating whether agents can reliably explore, understand, "
            "and act within real-world browser and desktop software.\n\n"
            "Key contributions include docking real websites into reproducible containerized "
            "environments for GUI agent training and evaluation, using the browser itself as "
            "an executable world model to verify self-improving web code, measuring full-stack "
            "website reconstruction purely through browser interaction, and benchmarking "
            "everyday online workflows and specialized professional software tasks."
        ),
    },
    {
        "slug": "post-training-reasoning",
        "name": "Post-Training, Reward Modeling & Reasoning",
        "short_name": "Post-Training & Reasoning",
        "description": (
            "Self-evolving agentic reward calibration, local-preserving SFT, "
            "function-aware coding mid-training, on-policy self-distillation for "
            "diffusion LLMs, looped decision models, activation steering, and "
            "intent-reasoning safeguards."
        ),
        "overview": (
            "Strengthening foundation models after pre-training requires objectives and "
            "feedback mechanisms that improve specialized reasoning without eroding "
            "general capabilities or inviting reward hacking. This research theme spans "
            "mid-training, supervised fine-tuning, reinforcement learning, test-time "
            "computation, and controllable alignment.\n\n"
            "Contributions include reframing reward modeling as training-free agentic "
            "context evolution, calibrating multi-reward RL for subjective generative tasks, "
            "preserving plausible pretrained alternatives during SFT, exploiting function-call "
            "isomorphism in fill-in-the-middle coding mid-training, adapting on-policy "
            "self-distillation to diffusion LLMs, looping decision-model layers for adaptive "
            "compute, calibrating activation steering intensity, and balancing safety against "
            "over-refusal via intent reasoning."
        ),
    },
    {
        "slug": "multimodal-video-image",
        "name": "Multimodal Video, Image Synthesis & Visual Evaluation",
        "short_name": "Multimodal Video & Image",
        "description": (
            "Long-context multi-reference image synthesis, structured text-to-image "
            "defect grounding, generative video evaluation and visual intelligence "
            "probing, visually grounded video post-training, and embodied multimodal data."
        ),
        "overview": (
            "As multimodal generative and vision-language models scale across images, video, "
            "and audio, faithful grounding and interpretable evaluation become critical "
            "bottlenecks. Papers in this theme study how to evaluate, diagnose, and post-train "
            "multimodal systems so outputs remain visually consistent, temporally grounded, "
            "and aligned with fine-grained human preferences.\n\n"
            "Specific efforts include expert-verified graph-grounded benchmarks for long-context "
            "multi-reference image synthesis, structured defect grounding for text-to-image "
            "feedback, chain-of-thought and visual-reasoning benchmarks for generative video "
            "models, self-evolving reward calibration for video RL, visually grounded video "
            "post-training that eliminates text-only shortcuts, and large-scale time-aligned "
            "vision-speech-action datasets for embodied agents."
        ),
    },
    {
        "slug": "retrieval-memory-data",
        "name": "Retrieval, Embeddings, Agent Memory & Data Curation",
        "short_name": "Retrieval, Memory & Data",
        "description": (
            "Omni-modal unified embeddings, evolving relational and reasoning memory "
            "states for personal agents, token-compressed LLM reranking, mid-training "
            "rubric data selection, and cross-lingual knowledge equity."
        ),
        "overview": (
            "Effective knowledge access—whether retrieving cross-modal documents, maintaining "
            "coherent long-term user memory, reranking long candidate sets efficiently, or "
            "selecting high-value mid-training corpora—underpins reliable AI systems. This "
            "theme unifies representation learning, retrieval efficiency, stateful agent "
            "memory, and principled data curation.\n\n"
            "Featured work introduces open training recipes for omni-modal any-to-any "
            "embeddings across text, images, video, and audio; state-centric personal agent "
            "memory tracking evolving relational validity; token-compressed decoding-free LLM "
            "reranking; source-aware mid-training rubric anchoring for data filtering; 3D "
            "neural representation retrieval; and surfacing cross-lingual knowledge gaps across "
            "Wikipedia editions."
        ),
    },
    {
        "slug": "scientific-academic-ai",
        "name": "Scientific AI, Peer Review & Academic Workflows",
        "short_name": "Scientific & Academic AI",
        "description": (
            "Human-in-the-loop AI scientist workspaces, factual verification of human "
            "and AI peer reviews, citation-grounded academic writing, deep research "
            "evaluation, and epistemic equity across knowledge bases."
        ),
        "overview": (
            "Scientific discovery and scholarly communication demand rigorous factual "
            "grounding, transparent provenance, and verifiable citations. Research in this "
            "theme builds tools, models, and benchmarks specifically designed for academic "
            "researchers and scientific workflows.\n\n"
            "Key contributions include controllable, auditable human-in-the-loop workspaces "
            "that unify coding agents across research tasks; efficient fact-checking benchmarks "
            "and verifiers for human and AI-written peer reviews; language models trained to "
            "draft scholarly text with accurate literature citations; multidimensional evaluation "
            "of deep research agents from short answers to long-form reports; and systems "
            "promoting epistemic equity across multilingual encyclopedic knowledge."
        ),
    },
    {
        "slug": "vision-medical-3d",
        "name": "Medical Imaging, Surgical Video, 3D Graphics & Visual Representation",
        "short_name": "Medical, 3D & Vision",
        "description": (
            "Long-horizon surgical video reasoning harnesses, multimodal medical image "
            "fusion architectures, 3D neural graphics representation retrieval, "
            "distributional vector quantization theory, and visual datasets."
        ),
        "overview": (
            "Beyond general web and language domains, visual representation learning and "
            "domain-grounded reasoning enable high-impact applications in clinical imaging, "
            "surgical video analysis, 3D neural graphics, and discrete visual tokenization. "
            "This theme brings together foundational visual representation theory and "
            "specialized medical and 3D computer vision systems.\n\n"
            "Papers span heuristic agent harnesses for tens-of-minutes surgical video temporal "
            "reasoning, dilated residual and multi-scale attention networks for multimodal "
            "medical image fusion, retrieval over 3D neural graphics representations, "
            "distributional matching frameworks solving codebook collapse in vector "
            "quantization, and large-scale attribute-grounded visual recommendation datasets."
        ),
    },
]

TOPIC_BY_SLUG: dict[str, dict[str, str]] = {t["slug"]: t for t in TOPIC_DEFINITIONS}
TOPIC_ORDER: list[str] = [t["slug"] for t in TOPIC_DEFINITIONS]

# Weighted regex classification rules: (pattern, title_weight, body_weight)
# Strictly deterministic, domain-general rules (no hardcoded citekeys).
TOPIC_RULES: dict[str, list[tuple[str, int, int]]] = {
    "agent-benchmarks": [
        (r"\bwebsitebench\b|\bclawbench\b|\bstartupbench\b|\bxdailybench\b|\bstructeval\b", 12, 4),
        (r"\bdr\.?\s*bench\b|\bworkflow-gym\b|\bharnessdev\b|\bs3gym\b|\baspire\b", 10, 4),
        (r"\bbenchmark(?:ing|s)?\b", 5, 2),
        (r"\bevaluation\s+(?:framework|of|for)\b|\bmultidimensional\s+evaluation\b", 5, 2),
        (r"\breal-world\s+(?:tasks|workflows|problems)\b|\bmarket-validated\b|\beveryday\s+online\b", 4, 2),
        (r"\bstructural\s+outputs?\b|\bstructured\s+outputs?\b|\bprofessional\s+consultation\b", 6, 3),
    ],
    "self-evolving-agents": [
        (r"\bself-evolv\w*|\brecursive\s+(?:harness\s+)?self-improvement\b|\bmodularrsi\b|\brsi-master\b", 12, 5),
        (r"\bharnessdev\b|\bopenskill\b|\bs3gym\b|\baspire\b|\brege\b|\bstoploss\b|\biquest-q1\b", 11, 4),
        (r"\bagent\s+harness(?:es)?\b|\bharnessing\b", 8, 3),
        (r"\btool-space\s+optimization\b|\bexperience\s+synthesis\b|\bstop\s+early\b|\bfailure\s+recognition\b", 9, 4),
        (r"\bself-improvement\b|\bautonomous\s+model\s+improvement\b|\bagentic\s+cli\b", 8, 3),
        (r"\blanguage\s+model\s+agent\s+machine\b|\brewardharness\b", 8, 3),
    ],
    "gui-web-agents": [
        (r"\bwebsitebench\b|\bwebharbor\b|\bwebworld\b|\bclawbench\b|\bworkflow-gym\b", 12, 5),
        (r"\bgui\s+(?:agent|web|benchmark|tasks)\b|\bcomputer-use\b", 11, 5),
        (r"\bbrowser\s+(?:exploration|as\s+a\s+world\s+model)\b|\brebuild\s+websites?\b|\bdocking\s+real\s+websites?\b", 11, 5),
        (r"\bweb\s+code\b|\bweb\s+agents?\b|\bwebsite\s+environments?\b|\beveryday\s+online\s+tasks?\b", 9, 4),
        (r"\bgraphical\s+user\s+interfaces?\b|\bembodied\s+ai\b|\bplaicraft\b", 6, 3),
    ],
    "post-training-reasoning": [
        (r"\bpost-training\b|\bmid-training\b|\bsupervised\s+fine-tuning\b|\blp-sft\b", 10, 4),
        (r"\breward\s+(?:calibration|harness|modeling)\b|\bemoreward\b|\brewardharness\b|\bgrpo\b|\brlhf\b", 11, 4),
        (r"\bself-distillation\b|\bdllms?\b|\bdiffusion\s+llms?\b|\bfill-in-the-middle\b", 10, 5),
        (r"\bloop(?:ed)?\s+decision\s+models?\b|\bpersona\s+dosing\b|\bactivation\s+steering\b", 11, 5),
        (r"\bintentionreasoner\b|\badaptive\s+llm\s+safeguards?\b|\bintent\s+reasoning\b", 11, 5),
        (r"\bhuman\s+preferences\b|\brubric\s+anchoring\b|\biquest-q1\b|\bgeneration\s+rl\b", 6, 3),
    ],
    "multimodal-video-image": [
        (r"\blongbanana\b|\bvgi-bench\b|\bvideoscore2?\b|\bemoreward\b|\bplaicraft\b", 12, 5),
        (r"\bvideo\s+(?:generation|evaluation|understanding|reasoning)\b|\btext-to-video\b", 9, 4),
        (r"\bimage\s+(?:synthesis|editing)\b|\btext-to-image\b|\bdefect\s+grounding\b", 10, 5),
        (r"\bvisually\s+grounded\b|\bvisual\s+intelligence\b|\bvision-language\b|\bvision-speech-action\b", 8, 3),
        (r"\bmulti-reference\s+image\b|\bgenerative\s+video\b|\bemotional\s+video\b", 10, 4),
    ],
    "retrieval-memory-data": [
        (r"\bomni2vec\b|\bevomemstate\b|\bcomprank\b|\bmira\b", 12, 5),
        (r"\bunified\s+embeddings?\b|\bomni-modal\s+embeddings?\b|\brerank(?:ing|ers?)\b", 10, 5),
        (r"\bevolving\s+memory\s+state\b|\blong-term\s+memory\b|\bpersonal\s+agents?\b", 10, 4),
        (r"\bdata\s+selection\b|\brubric\s+anchoring\b|\bsource-aware\s+data\b", 10, 4),
        (r"\bmultimodal\s+retrieval\b|\brepresentation\s+retrieval\b|\bknowledge\s+gaps?\b", 7, 3),
    ],
    "scientific-academic-ai": [
        (r"\bpremisecheck\b|\bdr\.?\s*claw\b|\bscholarcopilot\b|\bdr\.?\s*bench\b|\bwikigap\b", 12, 5),
        (r"\bpeer\s+reviews?\b|\bai\s+scientist\b|\bvibe\s+research\b|\bacademic\s+writing\b", 11, 5),
        (r"\baccurate\s+citations?\b|\bdeep\s+research\s+agents?\b|\bepistemic\s+equity\b|\bwikipedia\b", 10, 4),
        (r"\bfact-checking\b|\breviewfact\b|\bscholarly\b", 7, 3),
    ],
    "vision-medical-3d": [
        (r"\bmedclaw\b|\bretri3d\b|\bcelebhair\b", 12, 5),
        (r"\bmedical\s+image\s+fusion\b|\bsurgical\s+video\b|\bneurosurgery\b|\bclinical\s+applications?\b", 12, 5),
        (r"\b3d\s+neural\s+graphics\b|\bhairstyle\s+recommendation\b|\bceleba\b", 12, 5),
        (r"\bvector\s+quantization\b|\bcodebook\s+collapse\b|\bdistributional\s+matching\b", 10, 5),
        (r"\bdilated\s+residual\s+attention\b|\bmulti-scale\s+feature\s+learning\b", 10, 4),
    ],
}

# Verified technical keywords — only attached when regex matches paper text/categories
KEYWORD_PATTERNS: list[tuple[str, str]] = [
    (r"\bself-evolv\w*", "self-evolving agents"),
    (r"\brecursive\s+(?:harness\s+)?self-improvement\b|\brsi\b", "recursive self-improvement"),
    (r"\bagent\s+harness\w*|\bharnessdev\b|\brewardharness\b", "agent harness"),
    (r"\bbrowser\b|\bweb\s+agent\w*|\bwebsite\w*", "web agents"),
    (r"\bgui\b|\bgraphical\s+user\s+interface", "GUI agents"),
    (r"\bcomputer-use\b", "computer-use agents"),
    (r"\bpost-training\b", "post-training"),
    (r"\bmid-training\b", "mid-training"),
    (r"\breward\s+(?:model\w*|calibrat\w*|harness|gating)", "reward modeling"),
    (r"\bgrpo\b|\breinforcement\s+learning\b|\brlhf\b", "reinforcement learning"),
    (r"\bsupervised\s+fine-tuning\b|\blp-sft\b", "supervised fine-tuning"),
    (r"\bself-distillation\b|\bdllm\w*|\bdiffusion\s+llm", "diffusion LLMs"),
    (r"\bbenchmark\w*", "benchmark"),
    (r"\bomni-modal\b|\bmultimodal\b", "multimodal"),
    (r"\bvideo\s+(?:generation|understanding|evaluation|reasoning)\b|\btext-to-video\b", "video AI"),
    (r"\bimage\s+(?:synthesis|editing|fusion)\b|\btext-to-image\b", "image synthesis"),
    (r"\bembedding\w*", "embeddings"),
    (r"\bretrieval\b", "retrieval"),
    (r"\brerank\w*", "reranking"),
    (r"\bmemory\b", "agent memory"),
    (r"\bdata\s+selection\b|\brubric\s+anchoring\b", "data curation"),
    (r"\bpeer\s+review\w*|\bfact-checking\b", "peer review"),
    (r"\bacademic\s+writing\b|\bcitation\w*", "academic writing"),
    (r"\bai\s+scientist\b|\bdeep\s+research\b", "AI scientist"),
    (r"\bstructured\s+output\w*|\bstructural\s+output\w*", "structured outputs"),
    (r"\bvector\s+quantization\b", "vector quantization"),
    (r"\bactivation\s+steering\b|\bpersona\b", "activation steering"),
    (r"\bsafeguard\w*|\bintent\s+reasoning\b", "LLM safety"),
    (r"\bdecision\s+model\w*", "decision models"),
    (r"\bcoding\s+agent\w*|\bagentic\s+cli\b", "coding agents"),
    (r"\bexperience\s+synthesis\b|\btool-space\b", "agent self-improvement"),
    (r"\bembodied\b", "embodied AI"),
    (r"\bmedical\s+image\b|\bsurgical\b", "medical AI"),
    (r"\b3d\b", "3D vision"),
    (r"\bwikipedia\b|\bepistemic\s+equity\b", "knowledge equity"),
]

ARXIV_CATEGORY_LABELS: dict[str, str] = {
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


# ---------------------------------------------------------------------------
# BibTeX Parser (stdlib only, balanced-brace safe)
# ---------------------------------------------------------------------------


def parse_bibtex_file(path: Path) -> list[dict[str, Any]]:
    """Parse a BibTeX file preserving exact citekeys, entry types, fields, and raw text."""
    text = path.read_text(encoding="utf-8")
    entries: list[dict[str, Any]] = []
    n = len(text)
    pos = 0
    idx = 0

    while pos < n:
        at = text.find("@", pos)
        if at == -1:
            break
        # Read entry type
        m_head = re.match(r"@([A-Za-z][A-Za-z0-9_-]*)\s*([{(])", text[at:])
        if not m_head:
            pos = at + 1
            continue
        entry_type = m_head.group(1).lower()
        open_delim = m_head.group(2)
        close_delim = "}" if open_delim == "{" else ")"
        body_start = at + m_head.end()

        # Find matching closing delimiter with balanced braces
        depth = 1
        i = body_start
        in_quotes = False
        while i < n and depth > 0:
            ch = text[i]
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == '"' and depth == 1:
                in_quotes = not in_quotes
            elif not in_quotes:
                if ch == open_delim:
                    depth += 1
                elif ch == close_delim:
                    depth -= 1
            i += 1
        if depth != 0:
            break

        raw_entry = text[at:i].strip()
        body = text[body_start : i - 1].strip()
        pos = i

        if entry_type in {"comment", "preamble", "string"}:
            continue

        comma_pos = body.find(",")
        if comma_pos == -1:
            continue
        citekey = body[:comma_pos].strip()
        fields_str = body[comma_pos + 1 :]
        fields = _parse_bibtex_fields(fields_str)

        idx += 1
        entries.append(
            {
                "index": idx,
                "citekey": citekey,
                "entry_type": entry_type,
                "fields": fields,
                "bibtex": raw_entry,
            }
        )

    return entries


def _parse_bibtex_fields(fields_str: str) -> dict[str, str]:
    """Parse key={value} / key="value" / key=bare fields from a BibTeX body."""
    fields: dict[str, str] = {}
    n = len(fields_str)
    i = 0

    while i < n:
        while i < n and fields_str[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break

        m_key = re.match(r"([A-Za-z][A-Za-z0-9_:-]*)\s*=\s*", fields_str[i:])
        if not m_key:
            # Skip to next comma or end
            nxt = fields_str.find(",", i)
            if nxt == -1:
                break
            i = nxt + 1
            continue

        key = m_key.group(1).lower()
        i += m_key.end()
        if i >= n:
            break

        if fields_str[i] == "{":
            depth = 1
            start = i + 1
            i += 1
            while i < n and depth > 0:
                if fields_str[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if fields_str[i] == "{":
                    depth += 1
                elif fields_str[i] == "}":
                    depth -= 1
                i += 1
            val = fields_str[start : i - 1]
        elif fields_str[i] == '"':
            start = i + 1
            i += 1
            while i < n:
                if fields_str[i] == "\\" and i + 1 < n:
                    i += 2
                    continue
                if fields_str[i] == '"':
                    i += 1
                    break
                i += 1
            val = fields_str[start : i - 1]
        else:
            start = i
            while i < n and fields_str[i] not in ",\r\n}":
                i += 1
            val = fields_str[start:i]

        fields[key] = re.sub(r"\s+", " ", val).strip()

    return fields


# ---------------------------------------------------------------------------
# Cleaning, URL, Author, Venue, TL;DR & BibTeX Helpers
# ---------------------------------------------------------------------------


def norm_ws(value: Any) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def clean_latex_text(text: str) -> str:
    """Clean lightweight LaTeX formatting from arXiv abstracts without altering facts."""
    if not text:
        return ""
    s = norm_ws(text)
    s = s.replace("\\%", "%").replace("\\&", "&").replace("\\_", "_")
    # Unwrap common formatting macros (twice to handle nested macros like \textbf{S\textsuperscript{3}Gym})
    for _ in range(2):
        s = re.sub(r"\\text(?:bf|it|tt|rm|sf|sc)\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\emph\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\textsuperscript\{([^{}]*)\}", r"\1", s)
    s = s.replace("$^3$", "3")
    s = re.sub(r"\$(\d+(?:\.\d+)?)\\times\$", r"\1×", s)
    s = re.sub(r"\$([A-Za-z])\$", r"\1", s)
    s = s.replace("--", "–")
    return norm_ws(s)


def clean_url(url: str | None) -> str:
    """Clean trailing punctuation and .git suffix from extracted URLs."""
    if not url:
        return ""
    u = str(url).strip()
    # Strip wrapping quotes/brackets
    u = u.strip("<>\"'")
    # Iteratively strip trailing punctuation and `.git`
    changed = True
    while u and changed:
        changed = False
        while u and u[-1] in ".,;:)]}>\"'":
            u = u[:-1]
            changed = True
        if u.lower().endswith(".git"):
            u = u[:-4]
            changed = True
    if not re.match(r"^https?://", u, re.IGNORECASE):
        return ""
    return u


def is_code_host(url: str) -> bool:
    """Return True for code/model repository hosts (github.com/gitlab.com/huggingface.co)."""
    try:
        host = urllib.parse.urlparse(url).netloc.lower()
    except Exception:
        return False
    if host.endswith(".github.io") or (
        host in {"huggingface.co", "www.huggingface.co"}
        and urllib.parse.urlparse(url).path.startswith(("/collections/", "/datasets/", "/papers/"))
    ):
        return False
    return host in CODE_HOSTS


def split_and_clean_urls(
    raw_urls: list[str],
    override_code_url: str = "",
    override_project_url: str = "",
) -> tuple[str, str, list[str]]:
    """Deduplicate, clean, and split URLs into (code_url, project_url, all_urls)."""
    code_url = clean_url(override_code_url)
    project_url = clean_url(override_project_url)

    ordered_candidates: list[str] = []
    if code_url:
        ordered_candidates.append(code_url)
    if project_url:
        ordered_candidates.append(project_url)
    ordered_candidates.extend(raw_urls)

    deduped: list[str] = []
    seen_norm: set[str] = set()
    for candidate in ordered_candidates:
        cleaned = clean_url(candidate)
        if not cleaned:
            continue
        # Skip raw arXiv links here (those live in abs_url/pdf_url/html_url)
        host = urllib.parse.urlparse(cleaned).netloc.lower()
        if host in {"arxiv.org", "www.arxiv.org"}:
            continue
        norm_key = cleaned.rstrip("/").lower()
        if norm_key in seen_norm:
            continue
        seen_norm.add(norm_key)
        deduped.append(cleaned)

    for u in deduped:
        if u in {code_url, project_url}:
            continue
        if is_code_host(u):
            if not code_url:
                code_url = u
        else:
            if not project_url:
                project_url = u

    return code_url, project_url, deduped


def format_bib_author_name(raw: str) -> str:
    """Convert BibTeX 'Last, First' to 'First Last', preserving 'others' marker."""
    s = norm_ws(raw).strip("{}")
    if not s:
        return ""
    if s.lower() == "others":
        return "et al."
    if "," in s:
        parts = [p.strip() for p in s.split(",", 1)]
        if len(parts) == 2 and parts[1]:
            return f"{parts[1]} {parts[0]}"
    return s


def parse_bib_authors(authors_bib: str) -> tuple[list[str], bool]:
    """Return (author_names_without_et_al, truncated_with_others)."""
    if not authors_bib:
        return [], False
    parts = [p.strip() for p in re.split(r"\s+and\s+", authors_bib) if p.strip()]
    truncated = False
    names: list[str] = []
    for p in parts:
        if p.lower() == "others":
            truncated = True
            continue
        formatted = format_bib_author_name(p)
        if formatted:
            names.append(formatted)
    return names, truncated


def format_authors_display(authors: list[str], truncated: bool = False, max_shown: int = 5) -> str:
    """Human-readable concise author summary preserving full accuracy."""
    if not authors:
        return ""
    if len(authors) <= max_shown and not truncated:
        return ", ".join(authors)
    shown = ", ".join(authors[:max_shown])
    if truncated:
        return f"{shown}, et al."
    return f"{shown}, et al. ({len(authors)} authors)"


def extract_arxiv_id(fields: dict[str, str], raw_entry: dict[str, Any] | None) -> str:
    if raw_entry and raw_entry.get("arxiv_id"):
        return norm_ws(raw_entry["arxiv_id"])
    if fields.get("eprint"):
        return norm_ws(fields["eprint"])
    for key in ("journal", "url", "note"):
        val = fields.get(key, "")
        m = re.search(r"arXiv:(\d{4}\.\d{4,5}(?:v\d+)?)", val, re.IGNORECASE)
        if m:
            return re.sub(r"v\d+$", "", m.group(1))
        m2 = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", val, re.IGNORECASE)
        if m2:
            return m2.group(1)
    return ""


def infer_year(
    bib_year_raw: str,
    published_iso: str,
    venue_bib: str,
    citekey: str,
    override_year: Any = None,
) -> tuple[int, bool]:
    """Return (year, was_inferred)."""
    if override_year is not None and str(override_year).strip().isdigit():
        return int(str(override_year).strip()), False
    if bib_year_raw and str(bib_year_raw).strip().isdigit():
        return int(str(bib_year_raw).strip()), False
    if published_iso and len(published_iso) >= 4 and published_iso[:4].isdigit():
        return int(published_iso[:4]), True
    # Third Conference on Language Modeling (COLM 2026: 1st=2024, 2nd=2025, 3rd=2026)
    if "third conference on language modeling" in venue_bib.lower():
        return 2026, True
    m = re.search(r"(20\d{2})", citekey)
    if m:
        return int(m.group(1)), True
    return 0, True


def extract_venue(
    venue_bib: str,
    arxiv_id: str,
    journal_ref: str,
    comment: str,
    year: int,
    override_venue: str = "",
) -> str:
    """Resolve the cleanest factual publication venue string."""
    if norm_ws(override_venue):
        return norm_ws(override_venue)
    if norm_ws(journal_ref):
        return norm_ws(journal_ref)

    if comment:
        for pattern in (
            r"(NeurIPS\s+20\d{2}\s+Evaluations\s+and\s+Datasets\s+Track)",
            r"(EMNLP\s+20\d{2}\s+System\s+Demonstrations)",
            r"(EMNLP(?:\s+20\d{2})?\s+Main\s+Conference)",
            r"Accepted\s+(?:to|by|at)\s+([A-Za-z0-9\- ]+20\d{2}(?:\s+[A-Za-z\- ]+)?)",
        ):
            m = re.search(pattern, comment, re.IGNORECASE)
            if m:
                extracted = norm_ws(m.group(1)).rstrip(".,;")
                if extracted.lower() == "emnlp main conference" and year:
                    return f"EMNLP {year} Main Conference"
                return extracted

    if venue_bib and not venue_bib.lower().startswith("arxiv preprint"):
        if venue_bib.lower() == "third conference on language modeling":
            return f"COLM {year} (Third Conference on Language Modeling)" if year else venue_bib
        if venue_bib.lower() == "international conference on learning representations":
            return f"ICLR {year} ({venue_bib})" if year else venue_bib
        return venue_bib

    if arxiv_id:
        return f"arXiv:{arxiv_id}"
    return venue_bib


def split_sentences(text: str) -> list[str]:
    """Deterministically split cleaned abstract text into sentences."""
    if not text:
        return []
    protected = re.sub(
        r"\b(Dr|Prof|Mr|Mrs|Ms|Fig|Eq|Sec|vs|al|etc|No|St|cf|i\.e|e\.g)\.",
        r"\1<DOT>",
        text,
    )
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", protected)
    return [p.replace("<DOT>", ".").strip() for p in parts if p.strip()]


CONTRIBUTION_RE = re.compile(
    r"\b("
    r"we introduce|we present|we propose|we build|we develop|we construct|"
    r"we design|we formulate|we study|in this paper,\s*we|in this work,\s*we|"
    r"this paper introduces|this paper presents|this paper proposes|"
    r"to this end,\s*we|to address this,\s*we|to bridge this gap,\s*we|"
    r"motivated by this observation,\s*we|building on this observation,\s*we"
    r")\b",
    re.IGNORECASE,
)


def build_tldr(abstract: str, title: str, venue: str, year: int, override_tldr: str = "") -> str:
    """Generate a factual 1-sentence TL;DR strictly from verified abstract or override."""
    if norm_ws(override_tldr):
        return norm_ws(override_tldr)

    if abstract:
        sentences = split_sentences(abstract)
        if sentences:
            # Prefer the first clear contribution sentence when sentence 0 is background/rhetorical
            for sent in sentences[:6]:
                if CONTRIBUTION_RE.search(sent):
                    return sent
            for sent in sentences:
                if not sent.endswith("?"):
                    return sent
            return sentences[0]

    # Non-arXiv entry with no abstract override: strictly factual title + venue statement
    parts = [title.rstrip(".")]
    if venue:
        if year and str(year) not in venue:
            parts.append(f"({venue}, {year})")
        else:
            parts.append(f"({venue})")
    elif year:
        parts.append(f"({year})")
    return " ".join(parts) + "."


def classify_topics_fallback(
    title: str,
    abstract: str,
    venue: str,
    primary_category: str,
) -> list[str]:
    """Deterministic weighted rule-based topic classifier returning 1-2 topic slugs."""
    title_l = title.lower()
    body_l = f"{abstract} {venue}".lower()

    scores: dict[str, int] = {}
    for slug in TOPIC_ORDER:
        total = 0
        for pattern, w_title, w_body in TOPIC_RULES[slug]:
            if re.search(pattern, title_l, re.IGNORECASE):
                total += w_title
            elif re.search(pattern, body_l, re.IGNORECASE):
                total += w_body
        if total > 0:
            scores[slug] = total

    if not scores:
        cat_fallback = {
            "cs.AI": "self-evolving-agents",
            "cs.CL": "post-training-reasoning",
            "cs.CV": "multimodal-video-image",
            "cs.IR": "retrieval-memory-data",
            "cs.LG": "post-training-reasoning",
            "cs.SE": "agent-benchmarks",
            "cs.HC": "scientific-academic-ai",
        }
        return [cat_fallback.get(primary_category, "agent-benchmarks")]

    ranked = sorted(
        scores.items(),
        key=lambda kv: (-kv[1], TOPIC_ORDER.index(kv[0])),
    )
    selected = [ranked[0][0]]
    # Add secondary topic only when it represents a substantial cross-cutting match
    if len(ranked) > 1:
        top_score = ranked[0][1]
        sec_slug, sec_score = ranked[1]
        if sec_score >= 9 and sec_score >= int(top_score * 0.55):
            selected.append(sec_slug)
    return selected


def extract_keywords(
    title: str,
    abstract: str,
    primary_category: str,
    categories: list[str],
    override_keywords: list[str] | None = None,
) -> list[str]:
    """Extract factual domain keywords strictly present in paper text or arXiv categories."""
    if override_keywords:
        cleaned = [norm_ws(k) for k in override_keywords if norm_ws(k)]
        if cleaned:
            return cleaned

    keywords: list[str] = []
    seen: set[str] = set()

    def add(kw: str) -> None:
        c = norm_ws(kw)
        if c and c.lower() not in seen:
            seen.add(c.lower())
            keywords.append(c)

    if ":" in title:
        prefix = title.split(":", 1)[0].strip()
        if 2 <= len(prefix) <= 32 and len(prefix.split()) <= 4:
            add(prefix)

    haystack = f"{title} {abstract}"
    for pattern, label in KEYWORD_PATTERNS:
        if re.search(pattern, haystack, re.IGNORECASE):
            add(label)

    for cat in [primary_category, *categories]:
        if cat in ARXIV_CATEGORY_LABELS:
            add(ARXIV_CATEGORY_LABELS[cat])

    return keywords[:10]


def _escape_bibtex_value(val: str) -> str:
    """Safely escape unescaped % and & for valid BibTeX."""
    s = re.sub(r"(?<!\\)%", r"\%", val)
    s = re.sub(r"(?<!\\)&", r"\&", s)
    return s


def build_bibtex_enriched(
    entry_type: str,
    citekey: str,
    title: str,
    authors: list[str],
    authors_bib: str,
    authors_truncated: bool,
    venue_bib: str,
    year: int,
    pages: str,
    volume: str,
    organization: str,
    arxiv_id: str,
    primary_category: str,
    doi: str,
    url: str,
    extra_bib_fields: dict[str, str] | None = None,
) -> str:
    """Build a valid, enriched BibTeX entry preserving the exact original citekey."""
    # Use full verified author list when available and non-truncated; otherwise preserve authors_bib
    if authors and not authors_truncated:
        author_field = " and ".join(authors)
    else:
        author_field = authors_bib or " and ".join(authors)

    fields: list[tuple[str, str]] = [
        # Preserve case-sensitive benchmark and model names in BibTeX styles
        # that sentence-case titles. The original entries are never rewritten.
        ("title", "{" + title + "}"),
        ("author", author_field),
    ]

    if entry_type == "inproceedings":
        if venue_bib:
            fields.append(("booktitle", venue_bib))
    else:
        if venue_bib:
            fields.append(("journal", venue_bib))

    if volume:
        fields.append(("volume", volume))
    if pages:
        fields.append(("pages", pages))
    if year:
        fields.append(("year", str(year)))
    if organization:
        fields.append(("organization", organization))
    if arxiv_id:
        fields.append(("eprint", arxiv_id))
        fields.append(("archivePrefix", "arXiv"))
    if arxiv_id and primary_category:
        fields.append(("primaryClass", primary_category))
    if doi:
        fields.append(("doi", doi))
    if url:
        fields.append(("url", url))

    existing_keys = {k.lower() for k, _ in fields}
    if extra_bib_fields:
        for k in sorted(extra_bib_fields):
            v = norm_ws(extra_bib_fields[k])
            if v and k.lower() not in existing_keys:
                fields.append((k, v))
                existing_keys.add(k.lower())

    lines = [f"@{entry_type}{{{citekey},"]
    for idx, (k, v) in enumerate(fields):
        comma = "," if idx < len(fields) - 1 else ""
        lines.append(f"  {k}={{{_escape_bibtex_value(v)}}}{comma}")
    lines.append("}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Overrides Loader (defensive across partial or wrapped schemas)
# ---------------------------------------------------------------------------


def load_overrides(path: Path) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Load data/enrichment_overrides.json gracefully if present.

    Returns (paper_overrides_by_citekey, topic_overrides_by_slug).
    """
    if not path.is_file():
        return {}, {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"[warn] Could not parse {path}: {exc}", file=sys.stderr)
        return {}, {}

    if not isinstance(raw, dict):
        return {}, {}

    topic_overrides: dict[str, dict[str, Any]] = {}
    if isinstance(raw.get("topics"), dict):
        for slug, tval in raw["topics"].items():
            if isinstance(tval, dict):
                topic_overrides[str(slug)] = tval
    elif isinstance(raw.get("topics"), list):
        for tval in raw["topics"]:
            if isinstance(tval, dict) and tval.get("slug"):
                topic_overrides[str(tval["slug"])] = tval

    paper_overrides: dict[str, dict[str, Any]] = {}
    if isinstance(raw.get("papers"), dict):
        for k, v in raw["papers"].items():
            if isinstance(v, dict):
                paper_overrides[str(k)] = v
    elif isinstance(raw.get("papers"), list):
        for item in raw["papers"]:
            if isinstance(item, dict) and item.get("citekey"):
                paper_overrides[str(item["citekey"])] = item
    elif isinstance(raw.get("overrides"), dict):
        for k, v in raw["overrides"].items():
            if isinstance(v, dict):
                paper_overrides[str(k)] = v
    else:
        # Top-level dict keyed directly by citekey
        reserved = {"topics", "meta", "metadata", "schema_version", "generated_at", "author"}
        for k, v in raw.items():
            if k not in reserved and isinstance(v, dict):
                paper_overrides[str(k)] = v

    return paper_overrides, topic_overrides


def normalize_topic_slugs(raw_topics: Any) -> list[str]:
    """Normalize override topic values (slugs or names) to clean slugs."""
    if not isinstance(raw_topics, list):
        return []
    name_to_slug = {t["name"].lower(): t["slug"] for t in TOPIC_DEFINITIONS}
    name_to_slug.update({t["short_name"].lower(): t["slug"] for t in TOPIC_DEFINITIONS})

    result: list[str] = []
    seen: set[str] = set()
    for item in raw_topics:
        s = norm_ws(item)
        if not s:
            continue
        low = s.lower()
        if low in TOPIC_BY_SLUG:
            slug = low
        elif low in name_to_slug:
            slug = name_to_slug[low]
        else:
            slug = re.sub(r"[^a-z0-9]+", "-", low).strip("-")
        if slug and slug not in seen:
            seen.add(slug)
            result.append(slug)
    return result


# ---------------------------------------------------------------------------
# Core Merge & Canonical Dataset Construction
# ---------------------------------------------------------------------------


def build_canonical_dataset(
    root: Path,
    generated_at_override: str | None = None,
) -> dict[str, Any]:
    bib_path = root / "CITEME.bib"
    if not bib_path.is_file():
        raise FileNotFoundError(f"Canonical BibTeX file not found: {bib_path}")

    bib_entries = parse_bibtex_file(bib_path)
    if not bib_entries:
        raise ValueError(f"No BibTeX entries parsed from {bib_path}")

    keys = [entry["citekey"] for entry in bib_entries]
    duplicate_keys = [key for key, count in Counter(keys).items() if count > 1]
    if duplicate_keys:
        raise ValueError(f"Duplicate BibTeX citekeys: {duplicate_keys}")

    raw_meta_path = root / "data" / "raw_metadata.json"
    raw_by_key: dict[str, dict[str, Any]] = {}
    if raw_meta_path.is_file():
        raw_meta = json.loads(raw_meta_path.read_text(encoding="utf-8"))
        for item in raw_meta.get("papers", []):
            if isinstance(item, dict) and item.get("citekey"):
                raw_by_key[str(item["citekey"])] = item

    overrides_path = root / "data" / "enrichment_overrides.json"
    paper_overrides, topic_overrides = load_overrides(overrides_path)
    metadata_path = root / "data" / "publication_metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.is_file() else {}

    papers: list[dict[str, Any]] = []
    max_timestamp = ""

    for bib in bib_entries:
        citekey = bib["citekey"]
        entry_type = bib["entry_type"]
        fields = bib["fields"]
        raw = raw_by_key.get(citekey, {})
        arxiv = raw.get("arxiv") if isinstance(raw.get("arxiv"), dict) else {}
        ov = paper_overrides.get(citekey, {})
        proceedings = metadata.get("proceedings", {}).get(citekey, {})
        revision = metadata.get("arxiv_title_update", {}).get(citekey, {})
        preprint = metadata.get("preprint_doi", {}).get(citekey, {})
        publication_type = "inproceedings" if proceedings else entry_type

        # Title: respect override; fix pure capitalization from arXiv when exact words match
        bib_title = norm_ws(fields.get("title") or raw.get("title"))
        title_arxiv = norm_ws(arxiv.get("title_arxiv"))
        if revision:
            if title_arxiv != revision["title"]:
                raise ValueError(f"Check the revised arXiv title for {citekey} before publishing.")
            title = title_arxiv
        elif norm_ws(ov.get("title")):
            title = norm_ws(ov["title"])
        elif title_arxiv and title_arxiv.lower() == bib_title.lower():
            title = title_arxiv
        else:
            title = bib_title

        # Authors
        authors_bib = norm_ws(fields.get("author") or raw.get("authors_bib"))
        bib_authors_list, bib_truncated = parse_bib_authors(authors_bib)
        ov_authors_raw = proceedings.get("authors_full") or ov.get("authors") or ov.get("authors_full")
        if isinstance(ov_authors_raw, list) and ov_authors_raw:
            authors = [norm_ws(a) for a in ov_authors_raw if norm_ws(a)]
            authors_truncated = False
        elif isinstance(ov_authors_raw, str) and ov_authors_raw.strip():
            authors, authors_truncated = parse_bib_authors(ov_authors_raw)
        elif isinstance(arxiv.get("authors_full"), list) and arxiv["authors_full"]:
            authors = [norm_ws(a) for a in arxiv["authors_full"] if norm_ws(a)]
            authors_truncated = False
        else:
            authors = bib_authors_list
            authors_truncated = bib_truncated

        authors_display = format_authors_display(authors, truncated=authors_truncated)

        # Identifiers & Dates
        arxiv_id = norm_ws(ov.get("arxiv_id")) or extract_arxiv_id(fields, raw)
        if not arxiv_id and ov.get("abs_url"):
            m_ax = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", str(ov["abs_url"]), re.IGNORECASE)
            if m_ax:
                arxiv_id = m_ax.group(1)
        arxiv_version = norm_ws(arxiv.get("version"))

        ov_pub = norm_ws(
            ov.get("published_iso")
            or ov.get("published")
            or ov.get("published_date")
            or ov.get("date")
        )
        ax_pub = norm_ws(arxiv.get("published"))
        if ov_pub and ax_pub and len(ov_pub) == 10 and ax_pub.startswith(ov_pub):
            published_iso = ax_pub
        else:
            published_iso = ov_pub or ax_pub
        updated_iso = norm_ws(ov.get("updated") or arxiv.get("updated") or published_iso)
        published = published_iso[:10] if len(published_iso) >= 10 else published_iso
        updated = updated_iso[:10] if len(updated_iso) >= 10 else updated_iso

        for ts in (updated_iso, published_iso):
            if ts and len(ts) >= 10 and ts > max_timestamp:
                max_timestamp = ts

        venue_bib = norm_ws(fields.get("booktitle") or fields.get("journal") or raw.get("venue_bib"))
        year, year_inferred = infer_year(
            bib_year_raw=norm_ws(fields.get("year") or raw.get("year")),
            published_iso=published_iso,
            venue_bib=venue_bib,
            citekey=citekey,
            override_year=ov.get("year"),
        )

        journal_ref = norm_ws(ov.get("journal_ref") or arxiv.get("journal_ref"))
        comment = norm_ws(ov.get("comment") or arxiv.get("comment"))
        venue = extract_venue(
            venue_bib=venue_bib,
            arxiv_id=arxiv_id,
            journal_ref=journal_ref,
            comment=comment,
            year=year,
            override_venue=norm_ws(
                ov.get("venue") or ov.get("venue_display") or ov.get("published_venue")
            ),
        )

        # Categories
        primary_category = norm_ws(ov.get("primary_category") or arxiv.get("primary_category") or fields.get("primaryclass"))
        raw_cats = ov.get("categories") or arxiv.get("categories") or []
        categories: list[str] = []
        for c in ([primary_category] if primary_category else []) + (
            raw_cats if isinstance(raw_cats, list) else []
        ):
            cn = norm_ws(c)
            if cn and cn not in categories:
                categories.append(cn)
        if not primary_category and categories:
            primary_category = categories[0]

        # DOI (official DataCite arXiv DOI fallback when arXiv ID exists)
        doi = norm_ws(ov.get("doi") or arxiv.get("doi") or fields.get("doi"))
        if proceedings and (proceedings.get("doi", "").lower() != doi.lower() or proceedings["year"] != year):
            raise ValueError(f"Conflicting publication metadata for {citekey}")
        if preprint:
            if preprint["doi"].lower() != f"10.48550/arxiv.{arxiv_id}".lower():
                raise ValueError(f"Wrong preprint DOI for {citekey}")
            doi = preprint["doi"]
        if not doi and arxiv_id:
            doi = f"10.48550/arXiv.{arxiv_id}"

        # Abstract
        raw_abstract = norm_ws(ov.get("abstract") or arxiv.get("abstract"))
        abstract = clean_latex_text(raw_abstract)

        # URLs
        abs_url = clean_url(
            ov.get("abs_url")
            or arxiv.get("abs_url")
            or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "")
        )
        pdf_url = clean_url(
            ov.get("pdf_url")
            or arxiv.get("pdf_url")
            or (f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else "")
        )
        html_url = clean_url(
            ov.get("html_url")
            or arxiv.get("html_url")
            or (f"https://arxiv.org/html/{arxiv_id}" if arxiv_id else "")
        )

        extracted_urls: list[str] = []
        if isinstance(ov.get("urls"), list):
            extracted_urls.extend(str(u) for u in ov["urls"])
        for extra_k in ("dataset_url", "huggingface_url", "demo_url"):
            if ov.get(extra_k):
                extracted_urls.append(str(ov[extra_k]))
        if isinstance(arxiv.get("extracted_urls"), list):
            extracted_urls.extend(str(u) for u in arxiv["extracted_urls"])
        if fields.get("url"):
            extracted_urls.append(fields["url"])
        # Regex fallback scan over comment & abstract
        for blob in (comment, raw_abstract):
            if blob:
                extracted_urls.extend(re.findall(r"https?://[^\s\)\],;<>\"'\}]+", blob))

        override_code = norm_ws(ov.get("code_url") or ov.get("github_url") or ov.get("repo_url"))
        override_project = norm_ws(
            ov.get("project_url") or ov.get("homepage_url") or ov.get("website_url")
        )
        code_url, project_url, all_urls = split_and_clean_urls(
            extracted_urls,
            override_code_url=override_code,
            override_project_url=override_project,
        )

        paper_url = (
            clean_url(proceedings.get("url") or ov.get("paper_url") or ov.get("openreview_url") or ov.get("proceedings_url"))
            or abs_url
            or (f"https://doi.org/{doi}" if doi else "")
            or project_url
            or code_url
        )
        page_url = f"{SITE_URL}/papers/{citekey}.html"

        # Topics (override -> deterministic fallback)
        ov_topics = normalize_topic_slugs(ov.get("topics"))
        topics = (
            ov_topics
            if ov_topics
            else classify_topics_fallback(title, abstract, venue, primary_category)
        )
        primary_topic = topics[0]

        # Keywords & TL;DR
        ov_keywords = ov.get("keywords") or ov.get("tags")
        keywords = extract_keywords(
            title=title,
            abstract=abstract,
            primary_category=primary_category,
            categories=categories,
            override_keywords=ov_keywords if isinstance(ov_keywords, list) else None,
        )
        tldr = build_tldr(
            abstract=abstract,
            title=title,
            venue=venue,
            year=year,
            override_tldr=norm_ws(ov.get("tldr") or ov.get("summary")),
        )

        # Featured flag (curated override or deterministic flagship criteria)
        if "featured" in ov:
            featured = bool(ov["featured"])
        elif "flagship" in ov:
            featured = bool(ov["flagship"])
        else:
            is_first_author_yz = bool(authors and authors[0].lower() == AUTHOR_NAME.lower())
            has_top_venue = any(
                v in venue.lower()
                for v in ("neurips", "emnlp", "iclr", "colm", "language modeling")
            )
            has_public_artifact = bool(code_url or project_url)
            featured = is_first_author_yz or (year >= 2026 and has_top_venue) or (
                year >= 2026 and has_public_artifact and primary_topic in {"agent-benchmarks", "gui-web-agents", "retrieval-memory-data", "scientific-academic-ai"}
            )

        # Optional bibliometric metadata from overrides
        raw_cc = ov.get("citation_count")
        citation_count: int | None = int(raw_cc) if isinstance(raw_cc, int) else None
        openalex_id = clean_url(ov.get("openalex_id")) if ov.get("openalex_id") else ""

        # Pages, volume, organization
        pages = norm_ws(proceedings.get("pages") or ov.get("pages") or fields.get("pages") or raw.get("pages"))
        volume = norm_ws(ov.get("volume") or fields.get("volume") or raw.get("volume"))
        organization = norm_ws(
            ov.get("organization") or fields.get("organization") or raw.get("organization")
        )

        # Keep the original record and the publisher's record distinct. In particular,
        # a proceedings DOI must not turn an arXiv preprint into a journal article.
        booktitle = proceedings.get("booktitle") or (venue_bib if publication_type == "inproceedings" else "")
        extra_fields = dict(ov.get("bibtex_fields") or {})
        for field in ("publisher", "address", "series"):
            if field in proceedings:
                extra_fields[field] = proceedings[field]
        bibtex_enriched = build_bibtex_enriched(
            entry_type=publication_type,
            citekey=citekey,
            title=title,
            authors=authors,
            authors_bib=authors_bib,
            authors_truncated=authors_truncated,
            venue_bib=booktitle or venue_bib,
            year=year,
            pages=pages,
            volume=volume,
            organization="" if proceedings.get("publisher") else organization,
            arxiv_id=arxiv_id,
            primary_category=primary_category,
            doi=doi,
            url=paper_url,
            extra_bib_fields=extra_fields,
        )

        papers.append(
            {
                "bib_index": bib["index"],
                "publication_type": publication_type,
                "booktitle": booktitle,
                "publisher": proceedings.get("publisher", ""),
                "title_bib": bib_title,
                "metadata_source": (proceedings or revision or preprint).get("source_url") or abs_url,
                "related_doi": preprint.get("related_doi", ""),
                "citekey": citekey,
                "entry_type": entry_type,
                "title": title,
                "title_arxiv": title_arxiv if title_arxiv and title_arxiv != title else "",
                "authors": authors,
                "authors_display": authors_display,
                "authors_bib": authors_bib,
                "authors_truncated": authors_truncated,
                "author_count": len(authors),
                "year": year,
                "year_inferred": year_inferred,
                "published": published,
                "published_iso": published_iso,
                "updated": updated,
                "venue": venue,
                "venue_bib": venue_bib,
                "journal_ref": journal_ref,
                "comment": comment,
                "arxiv_id": arxiv_id,
                "arxiv_version": arxiv_version,
                "doi": doi,
                "primary_category": primary_category,
                "categories": categories,
                "abs_url": abs_url,
                "pdf_url": pdf_url,
                "html_url": html_url,
                "code_url": code_url,
                "project_url": project_url,
                "paper_url": paper_url,
                "urls": all_urls,
                "page_url": page_url,
                "abstract": abstract,
                "tldr": tldr,
                "topics": topics,
                "primary_topic": primary_topic,
                "keywords": keywords,
                "featured": featured,
                "citation_count": citation_count,
                "openalex_id": openalex_id,
                "pages": pages,
                "volume": volume,
                "organization": organization,
                "bibtex": bib["bibtex"],
                "bibtex_original": bib["bibtex"],
                "bibtex_enriched": bibtex_enriched,
            }
        )

    # Sort deterministically: newest year first, newest published date first, then original CITEME.bib index
    papers.sort(key=lambda p: p["bib_index"])
    papers.sort(key=lambda p: p["published"] or "", reverse=True)
    papers.sort(key=lambda p: p["year"] or 0, reverse=True)

    for rank, p in enumerate(papers, start=1):
        p["index"] = rank

    # Build topic catalog (preserving canonical order, plus any custom slugs from overrides)
    papers_by_topic: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for p in papers:
        for slug in p["topics"]:
            papers_by_topic[slug].append(p)

    all_slugs: list[str] = list(TOPIC_ORDER)
    for slug in sorted(papers_by_topic):
        if slug not in all_slugs:
            all_slugs.append(slug)

    topics_catalog: list[dict[str, Any]] = []
    for slug in all_slugs:
        base = TOPIC_BY_SLUG.get(
            slug,
            {
                "slug": slug,
                "name": slug.replace("-", " ").title(),
                "short_name": slug.replace("-", " ").title(),
                "description": f"Curated papers on {slug.replace('-', ' ')}.",
                "overview": f"Annotated bibliography of papers categorized under {slug.replace('-', ' ')}.",
            },
        )
        t_ov = topic_overrides.get(slug, {})
        t_papers = papers_by_topic.get(slug, [])
        topics_catalog.append(
            {
                "slug": slug,
                "name": norm_ws(t_ov.get("name")) or base["name"],
                "short_name": norm_ws(t_ov.get("short_name")) or base["short_name"],
                "description": norm_ws(t_ov.get("description")) or base["description"],
                "overview": norm_ws(t_ov.get("overview")) or base["overview"],
                "count": len(t_papers),
                "paper_citekeys": [p["citekey"] for p in t_papers],
                "doc_path": f"topics/{slug}.md",
                "doc_url": f"{BLOB_BASE_URL}/topics/{slug}.md",
                "raw_url": f"{RAW_BASE_URL}/topics/{slug}.md",
                "site_url": f"{SITE_URL}/topics/{slug}.html",
            }
        )

    # A release can correct metadata even when the most recent paper has not changed.
    # Keep rebuilds stable by using the catalog revision, never the checkout time.
    code_meta = root / "codemeta.json"
    if code_meta.is_file():
        revision_date = json.loads(code_meta.read_text(encoding="utf-8")).get("dateModified")
        if revision_date:
            date = dt.date.fromisoformat(revision_date)
            max_timestamp = max(max_timestamp, f"{date.isoformat()}T00:00:00Z")
    if generated_at_override:
        generated_at = generated_at_override
    elif os.environ.get("SOURCE_DATE_EPOCH", "").isdigit():
        generated_at = dt.datetime.fromtimestamp(
            int(os.environ["SOURCE_DATE_EPOCH"]), tz=dt.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
    elif max_timestamp:
        generated_at = (
            max_timestamp
            if "T" in max_timestamp
            else f"{max_timestamp}T00:00:00Z"
        )
    else:
        generated_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT00:00:00Z")

    year_counts = dict(sorted(Counter(str(p["year"]) for p in papers if p["year"]).items(), reverse=True))
    stats = {
        "total_papers": len(papers),
        "arxiv_papers": sum(1 for p in papers if p["arxiv_id"]),
        "with_abstract": sum(1 for p in papers if p["abstract"]),
        "with_doi": sum(1 for p in papers if p["doi"]),
        "with_code_url": sum(1 for p in papers if p["code_url"]),
        "with_project_url": sum(1 for p in papers if p["project_url"]),
        "years": year_counts,
        "year_min": min((p["year"] for p in papers if p["year"]), default=0),
        "year_max": max((p["year"] for p in papers if p["year"]), default=0),
        "topic_counts": {t["slug"]: t["count"] for t in topics_catalog},
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_at,
        "repository": REPO_URL,
        "site_url": SITE_URL,
        "author": AUTHOR_NAME,
        "author_handle": AUTHOR_HANDLE,
        "author_website": AUTHOR_WEBSITE,
        "author_affiliation": AUTHOR_AFFILIATION,
        "count": len(papers),
        "stats": stats,
        "topics": topics_catalog,
        "papers": papers,
    }


# ---------------------------------------------------------------------------
# Atomic File Writer Helper
# ---------------------------------------------------------------------------


def write_text_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    try:
        tmp_path.write_text(content, encoding="utf-8")
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


# ---------------------------------------------------------------------------
# Structured Data Outputs: JSON, JSONL, CSV, SQLite (with FTS5), cleaned.bib
# ---------------------------------------------------------------------------


def write_json_outputs(root: Path, dataset: dict[str, Any]) -> None:
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # 1. data/papers.json
    write_text_atomic(
        data_dir / "papers.json",
        json.dumps(dataset, indent=2, ensure_ascii=False) + "\n",
    )

    # 2. data/papers.jsonl
    jsonl_lines = [
        json.dumps(paper, ensure_ascii=False, separators=(",", ":"))
        for paper in dataset["papers"]
    ]
    write_text_atomic(data_dir / "papers.jsonl", "\n".join(jsonl_lines) + "\n")


def write_csv_output(root: Path, dataset: dict[str, Any]) -> None:
    path = root / "data" / "papers.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    columns = [
        "index",
        "citekey",
        "entry_type",
        "title",
        "authors",
        "author_count",
        "year",
        "published",
        "venue",
        "arxiv_id",
        "doi",
        "primary_category",
        "categories",
        "primary_topic",
        "topics",
        "keywords",
        "abs_url",
        "pdf_url",
        "code_url",
        "project_url",
        "page_url",
        "citation_count",
        "openalex_id",
        "tldr",
        "abstract",
    ]
    tmp_path = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    try:
        with tmp_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=columns, lineterminator="\n")
            writer.writeheader()
            for p in dataset["papers"]:
                writer.writerow(
                    {
                        "index": p["index"],
                        "citekey": p["citekey"],
                        "entry_type": p["entry_type"],
                        "title": p["title"],
                        "authors": "; ".join(p["authors"]),
                        "author_count": p["author_count"],
                        "year": p["year"] or "",
                        "published": p["published"],
                        "venue": p["venue"],
                        "arxiv_id": p["arxiv_id"],
                        "doi": p["doi"],
                        "primary_category": p["primary_category"],
                        "categories": "; ".join(p["categories"]),
                        "primary_topic": p["primary_topic"],
                        "topics": "; ".join(p["topics"]),
                        "keywords": "; ".join(p["keywords"]),
                        "abs_url": p["abs_url"],
                        "pdf_url": p["pdf_url"],
                        "code_url": p["code_url"],
                        "project_url": p["project_url"],
                        "page_url": p["page_url"],
                        "citation_count": "" if p["citation_count"] is None else p["citation_count"],
                        "openalex_id": p["openalex_id"],
                        "tldr": p["tldr"],
                        "abstract": p["abstract"],
                    }
                )
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def write_sqlite_output(root: Path, dataset: dict[str, Any]) -> None:
    db_path = root / "data" / "papers.sqlite"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = db_path.with_name(f".{db_path.name}.tmp.{os.getpid()}")
    if tmp_path.exists():
        tmp_path.unlink()

    try:
        con = sqlite3.connect(str(tmp_path))
        try:
            con.execute("PRAGMA foreign_keys = ON;")
            con.executescript(
                """
                CREATE TABLE metadata (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );

                CREATE TABLE topics (
                    slug TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    short_name TEXT NOT NULL,
                    description TEXT NOT NULL,
                    overview TEXT NOT NULL,
                    paper_count INTEGER NOT NULL,
                    doc_path TEXT NOT NULL,
                    doc_url TEXT NOT NULL,
                    site_url TEXT NOT NULL
                );

                CREATE TABLE papers (
                    citekey TEXT PRIMARY KEY,
                    paper_index INTEGER NOT NULL,
                    bib_index INTEGER NOT NULL,
                    entry_type TEXT NOT NULL,
                    title TEXT NOT NULL,
                    authors TEXT NOT NULL,
                    authors_json TEXT NOT NULL,
                    authors_display TEXT NOT NULL,
                    author_count INTEGER NOT NULL,
                    year INTEGER,
                    year_inferred INTEGER NOT NULL DEFAULT 0,
                    published TEXT NOT NULL,
                    updated TEXT NOT NULL,
                    venue TEXT NOT NULL,
                    venue_bib TEXT NOT NULL,
                    journal_ref TEXT NOT NULL,
                    comment TEXT NOT NULL,
                    arxiv_id TEXT NOT NULL,
                    doi TEXT NOT NULL,
                    primary_category TEXT NOT NULL,
                    categories TEXT NOT NULL,
                    primary_topic TEXT NOT NULL,
                    topics TEXT NOT NULL,
                    keywords TEXT NOT NULL,
                    abs_url TEXT NOT NULL,
                    pdf_url TEXT NOT NULL,
                    html_url TEXT NOT NULL,
                    code_url TEXT NOT NULL,
                    project_url TEXT NOT NULL,
                    paper_url TEXT NOT NULL,
                    page_url TEXT NOT NULL,
                    abstract TEXT NOT NULL,
                    tldr TEXT NOT NULL,
                    featured INTEGER NOT NULL DEFAULT 0,
                    citation_count INTEGER,
                    openalex_id TEXT NOT NULL,
                    bibtex_original TEXT NOT NULL,
                    bibtex_enriched TEXT NOT NULL
                );

                CREATE TABLE paper_topics (
                    citekey TEXT NOT NULL,
                    topic_slug TEXT NOT NULL,
                    is_primary INTEGER NOT NULL DEFAULT 0,
                    PRIMARY KEY (citekey, topic_slug),
                    FOREIGN KEY (citekey) REFERENCES papers(citekey) ON DELETE CASCADE,
                    FOREIGN KEY (topic_slug) REFERENCES topics(slug) ON DELETE CASCADE
                );

                CREATE INDEX idx_papers_year ON papers(year DESC);
                CREATE INDEX idx_papers_primary_topic ON papers(primary_topic);
                CREATE INDEX idx_papers_arxiv_id ON papers(arxiv_id);
                CREATE INDEX idx_paper_topics_slug ON paper_topics(topic_slug);

                CREATE VIRTUAL TABLE papers_fts USING fts5(
                    citekey,
                    title,
                    authors,
                    abstract,
                    venue,
                    topics,
                    keywords,
                    tokenize = 'porter unicode61'
                );
                """
            )

            meta_rows = [
                ("schema_version", dataset["schema_version"]),
                ("generated_at", dataset["generated_at"]),
                ("repository", dataset["repository"]),
                ("site_url", dataset["site_url"]),
                ("author", dataset["author"]),
                ("author_handle", dataset["author_handle"]),
                ("count", str(dataset["count"])),
            ]
            con.executemany("INSERT INTO metadata (key, value) VALUES (?, ?)", meta_rows)

            con.executemany(
                """
                INSERT INTO topics (
                    slug, name, short_name, description, overview,
                    paper_count, doc_path, doc_url, site_url
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        t["slug"],
                        t["name"],
                        t["short_name"],
                        t["description"],
                        t["overview"],
                        t["count"],
                        t["doc_path"],
                        t["doc_url"],
                        t["site_url"],
                    )
                    for t in dataset["topics"]
                ],
            )

            for p in dataset["papers"]:
                authors_joined = ", ".join(p["authors"])
                categories_joined = ", ".join(p["categories"])
                topics_joined = ", ".join(p["topics"])
                keywords_joined = ", ".join(p["keywords"])

                con.execute(
                    """
                    INSERT INTO papers (
                        citekey, paper_index, bib_index, entry_type, title,
                        authors, authors_json, authors_display, author_count,
                        year, year_inferred, published, updated, venue, venue_bib,
                        journal_ref, comment, arxiv_id, doi, primary_category,
                        categories, primary_topic, topics, keywords,
                        abs_url, pdf_url, html_url, code_url, project_url,
                        paper_url, page_url, abstract, tldr, featured,
                        citation_count, openalex_id,
                        bibtex_original, bibtex_enriched
                    ) VALUES (
                        ?, ?, ?, ?, ?,
                        ?, ?, ?, ?,
                        ?, ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?,
                        ?, ?, ?, ?,
                        ?, ?, ?, ?, ?,
                        ?, ?, ?, ?, ?,
                        ?, ?,
                        ?, ?
                    )
                    """,
                    (
                        p["citekey"],
                        p["index"],
                        p["bib_index"],
                        p["entry_type"],
                        p["title"],
                        authors_joined,
                        json.dumps(p["authors"], ensure_ascii=False),
                        p["authors_display"],
                        p["author_count"],
                        p["year"] or None,
                        1 if p["year_inferred"] else 0,
                        p["published"],
                        p["updated"],
                        p["venue"],
                        p["venue_bib"],
                        p["journal_ref"],
                        p["comment"],
                        p["arxiv_id"],
                        p["doi"],
                        p["primary_category"],
                        categories_joined,
                        p["primary_topic"],
                        topics_joined,
                        keywords_joined,
                        p["abs_url"],
                        p["pdf_url"],
                        p["html_url"],
                        p["code_url"],
                        p["project_url"],
                        p["paper_url"],
                        p["page_url"],
                        p["abstract"],
                        p["tldr"],
                        1 if p["featured"] else 0,
                        p["citation_count"],
                        p["openalex_id"],
                        p["bibtex_original"],
                        p["bibtex_enriched"],
                    ),
                )

                for i, slug in enumerate(p["topics"]):
                    con.execute(
                        "INSERT INTO paper_topics (citekey, topic_slug, is_primary) VALUES (?, ?, ?)",
                        (p["citekey"], slug, 1 if i == 0 else 0),
                    )

                con.execute(
                    """
                    INSERT INTO papers_fts (
                        citekey, title, authors, abstract, venue, topics, keywords
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        p["citekey"],
                        p["title"],
                        authors_joined,
                        p["abstract"],
                        p["venue"],
                        topics_joined,
                        keywords_joined,
                    ),
                )

            con.commit()
            con.execute("INSERT INTO papers_fts(papers_fts) VALUES('optimize');")
            con.commit()
            con.execute("VACUUM;")
        finally:
            con.close()

        os.replace(tmp_path, db_path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def write_cleaned_bib(root: Path, dataset: dict[str, Any]) -> None:
    header = "\n".join(
        [
            "% Enriched BibTeX Bibliography — Yuxuan Zhang (reacher-z)",
            f"% Canonical source: {REPO_URL}/blob/main/CITEME.bib (preserved verbatim)",
            f"% Generated deterministically by scripts/build_all.py | Papers: {dataset['count']}",
            f"% Timestamp: {dataset['generated_at']}",
            "% Exact citekeys from CITEME.bib are preserved; enriched with full authors, eprint, primaryClass, doi, url, and year.",
            "",
        ]
    )
    body = "\n\n".join(p["bibtex_enriched"] for p in dataset["papers"])
    write_text_atomic(root / "data" / "cleaned.bib", header + body + "\n")


# ---------------------------------------------------------------------------
# Markdown Formatting Helpers
# ---------------------------------------------------------------------------


def md_escape_cell(text: str) -> str:
    """Escape pipe characters and newlines for Markdown tables."""
    return norm_ws(text).replace("|", "\\|")


def abs_link_label(paper: dict[str, Any], include_id: bool = False) -> str:
    """Return an accurate human label for paper['abs_url'] based on its host."""
    url = paper.get("abs_url") or ""
    host = urllib.parse.urlparse(url).netloc.lower() if url else ""
    if "arxiv.org" in host:
        if include_id and paper.get("arxiv_id"):
            return f"arXiv:{paper['arxiv_id']}"
        return "arXiv"
    if "openreview.net" in host:
        return "OpenReview"
    if "proceedings" in host:
        return "Proceedings"
    return "Paper"


def format_paper_links_md(paper: dict[str, Any], include_page: bool = True) -> str:
    links: list[str] = []
    if paper["abs_url"]:
        links.append(f"[{abs_link_label(paper)}]({paper['abs_url']})")
    if paper["pdf_url"]:
        links.append(f"[PDF]({paper['pdf_url']})")
    if paper["code_url"]:
        links.append(f"[Code]({paper['code_url']})")
    if paper["project_url"]:
        links.append(f"[Project]({paper['project_url']})")
    if include_page:
        links.append(f"[Page]({paper['page_url']})")
    return " · ".join(links)


# ---------------------------------------------------------------------------
# Topic Annotated Bibliographies: topics/<slug>.md
# ---------------------------------------------------------------------------


def write_topic_markdowns(root: Path, dataset: dict[str, Any]) -> None:
    topics_dir = root / "topics"
    topics_dir.mkdir(parents=True, exist_ok=True)

    papers_by_key = {p["citekey"]: p for p in dataset["papers"]}
    topic_map = {t["slug"]: t for t in dataset["topics"]}
    active_files: set[str] = set()

    for topic in dataset["topics"]:
        slug = topic["slug"]
        filename = f"{slug}.md"
        active_files.add(filename)
        t_papers = [papers_by_key[k] for k in topic["paper_citekeys"] if k in papers_by_key]

        years = [p["year"] for p in t_papers if p["year"]]
        year_span = f"{min(years)}–{max(years)}" if years and min(years) != max(years) else (str(years[0]) if years else "N/A")

        lines: list[str] = [
            f"[← Back to Catalog](../README.md) · [Live Web Page]({topic['site_url']}) · [`llms.txt`](../llms.txt) · [`CITEME.bib`](../CITEME.bib)",
            "",
            f"# {topic['name']}",
            "",
            f"> {topic['description']}",
            "",
            (
                f"**Topic Slug:** `{slug}` · **Papers:** {len(t_papers)} · "
                f"**Year Span:** {year_span} · "
                f"**Machine-Readable:** [`papers.json`](../data/papers.json) | "
                f"[`papers.jsonl`](../data/papers.jsonl) | [`cleaned.bib`](../data/cleaned.bib)"
            ),
            "",
            "## Thematic Overview",
            "",
            topic["overview"],
            "",
            "## Comparative Summary Table",
            "",
            "| # | Paper | Date / Year | Venue / arXiv | Links | Summary (TL;DR) |",
            "|---:|---|---|---|---|---|",
        ]

        for i, p in enumerate(t_papers, start=1):
            date_str = p["published"] or (str(p["year"]) if p["year"] else "—")
            venue_str = md_escape_cell(p["venue"] or p["venue_bib"] or "—")
            title_link = f"[{md_escape_cell(p['title'])}](#{p['citekey']})"
            links_str = format_paper_links_md(p, include_page=True)
            tldr_str = md_escape_cell(p["tldr"])
            lines.append(
                f"| {i} | **{title_link}** (`{p['citekey']}`) | {date_str} | {venue_str} | {links_str} | {tldr_str} |"
            )

        lines.extend(["", "## Annotated Bibliography", ""])

        for p in t_papers:
            lines.append(f'<a id="{p["citekey"]}"></a>')
            lines.append(f"### {p['title']}")
            lines.append("")

            # Badges / Verified Links row
            badge_links: list[str] = [f"[Static Paper Page]({p['page_url']})"]
            if p["abs_url"]:
                badge_links.append(f"[{abs_link_label(p, include_id=True)}]({p['abs_url']})")
            if p["pdf_url"]:
                badge_links.append(f"[PDF]({p['pdf_url']})")
            if p["html_url"]:
                badge_links.append(f"[arXiv HTML]({p['html_url']})")
            if p["code_url"]:
                badge_links.append(f"[Code Repository]({p['code_url']})")
            if p["project_url"]:
                badge_links.append(f"[Project Page]({p['project_url']})")

            topic_links = ", ".join(
                f"[{topic_map[ts]['short_name']}](./{ts}.md)"
                for ts in p["topics"]
                if ts in topic_map
            )
            authors_full_str = ", ".join(p["authors"]) + (" et al." if p["authors_truncated"] else "")

            lines.append(f"- **Citekey:** `{p['citekey']}`")
            lines.append(f"- **Authors ({p['author_count']}{' +' if p['authors_truncated'] else ''}):** {authors_full_str}")
            lines.append(
                f"- **Published / Year:** {p['published'] or 'N/A'} ({p['year'] or 'N/A'}"
                + (" — inferred from venue" if p["year_inferred"] else "")
                + ")"
            )
            lines.append(f"- **Venue:** {p['venue'] or p['venue_bib']}")
            if p["categories"]:
                lines.append(f"- **arXiv Categories:** {', '.join(f'`{c}`' for c in p['categories'])}")
            if p["doi"]:
                lines.append(f"- **DOI:** [`{p['doi']}`](https://doi.org/{p['doi']})")
            if topic_links:
                lines.append(f"- **Topics:** {topic_links}")
            if p["keywords"]:
                lines.append(f"- **Keywords:** {', '.join(f'`{k}`' for k in p['keywords'])}")
            lines.append(f"- **Links:** {' · '.join(badge_links)}")
            lines.append("")
            lines.append(f"**TL;DR:** {p['tldr']}")
            lines.append("")
            if p["abstract"]:
                lines.append("**Abstract:**")
                lines.append("")
                lines.append(p["abstract"])
            else:
                lines.append(
                    "**Abstract:** *Full abstract is not archived on arXiv for this proceedings entry; "
                    "refer to the published venue record above for full bibliographic details.*"
                )
            lines.append("")
            lines.append("```bibtex")
            lines.append(p["bibtex_enriched"])
            lines.append("```")
            lines.append("")
            lines.append("---")
            lines.append("")

        # Cross-links to sibling topics
        lines.extend(["## Explore Other Research Themes", ""])
        for other in dataset["topics"]:
            if other["slug"] == slug:
                continue
            lines.append(
                f"- [{other['name']}](./{other['slug']}.md) ({other['count']} papers) — {other['description']}"
            )
        lines.append("")

        write_text_atomic(topics_dir / filename, "\n".join(lines))

    # Clean up stale topic files if taxonomy ever changes
    for existing in topics_dir.glob("*.md"):
        if existing.name not in active_files:
            existing.unlink()


# ---------------------------------------------------------------------------
# Flagship Repository Landing Page: README.md
# ---------------------------------------------------------------------------


def catalog_reference(root: Path) -> dict[str, Any]:
    """The DOI identifies one HF snapshot. A changed corpus needs a new citation decision."""
    record = json.loads((root / "data" / "catalog_citation.json").read_bytes())
    current = (root / "data" / "papers.jsonl").read_bytes()
    record["matches_catalog"] = hashlib.sha256(current).hexdigest() == record["records_sha256"]
    return record


def write_readme(root: Path, dataset: dict[str, Any]) -> None:
    stats = dataset["stats"]
    papers = dataset["papers"]
    topics = dataset["topics"]
    topic_map = {t["slug"]: t for t in topics}
    year_span = f"{stats['year_min']}–{stats['year_max']}"
    edition = catalog_reference(root)
    cite_label = "Cite the dataset" if edition["matches_catalog"] else "Previous dataset edition"

    lines: list[str] = [
        f"# {AUTHOR_NAME} · AI research bibliography",
        "",
        "[中文使用指南](README.zh-CN.md)",
        "",
        (
            f"[**Download CITEME.bib**]({RAW_BASE_URL}/CITEME.bib) · "
            f"[Search {stats['total_papers']} papers]({SITE_URL}/) · "
            f"[Hugging Face]({HF_DATASET}) · "
            f"[Agent index](llms.txt) · [Offline tools]({REPO_URL}/releases/latest)"
        ),
        "",
        (
            f"[{AUTHOR_TITLE}]({AUTHOR_WEBSITE}) curates this collection of {stats['total_papers']} papers "
            f"({year_span}). It includes work by collaborators. Check each paper’s author list before citing it."
        ),
        "",
        (
            "Use [`CITEME.bib`](CITEME.bib) for the original entries. "
            "The [enriched bibliography](data/cleaned.bib) keeps the same keys and adds full author lists, "
            "publication details and identifiers from the linked records. "
            f"Download [CSL-JSON]({SITE_URL}/exports/papers.csl.json), [RIS]({SITE_URL}/exports/papers.ris) "
            f"or [Parquet]({HF_DATASET}/resolve/main/data/train.parquet) for other tools."
        ),
        "",
        f"Code is [MIT](LICENSE) and catalog metadata is [CC0](LICENSE-DATA). See [CITATION.cff](CITATION.cff) to cite the dataset.",
        "",
        f"**{cite_label}** · {edition['creator']} ({edition['year']}). "
        f"*{edition['title']}*. {edition['publisher']}. [DOI {edition['doi']}](https://doi.org/{edition['doi']}) · "
        f"[Archived revision {edition['revision'][:7]}]({edition['url']}/tree/{edition['revision']}). "
        "Use the paper’s own citation when referring to a specific study.",
        "",
        "## Search, connect or download",
        "",
        f"- [Search by title, author, DOI or arXiv ID]({HF_MCP}). "
        f"Connect a read-only MCP client to `{REMOTE_MCP}` for `search` and `fetch`. "
        f"[MCP Registry]({REGISTRY_URL}) · [Client settings](hf_mcp/README.md)",
        f"- [Download a research archive]({SITE_URL}/citation-ro-crate.zip) with the original citations, "
        f"data tables and checksums. [Data Package](datapackage.json) · "
        f"[OpenAPI]({SITE_URL}/openapi.json) · [RDF Turtle]({SITE_URL}/exports/papers.ttl)",
        f"- Browse [MLCommons Croissant metadata]({HF_DATASET.replace('/datasets/', '/api/datasets/')}/croissant) "
        f"or [the Agent Skill](https://www.skills.sh/reacher-z/citation/yuxuan-citations).",
        "",
        "Use the original file with Typst, Quarto or Pandoc. For styles that require a year, "
        "the enriched file supplies the conference year for `zhangrewardharness`. "
        "The two RewardHarness entries represent different versions of one project.",
        "",
        "```sh",
        f"curl -fL {RAW_BASE_URL}/CITEME.bib -o CITEME.bib",
        "pandoc manuscript.md --citeproc --bibliography=CITEME.bib -o manuscript.html",
        "```",
        "",
        "To use the local server in Gemini CLI, first review the [extension manifest](gemini-extension.json). "
        "The extension runs Python locally and uses bundled data.",
        "",
        "```sh",
        f"gemini extensions install {REPO_URL} --ref=main",
        "gemini mcp list",
        "```",
        "",
        "---",
        "",
        "## Research Overview & Intellectual Themes",
        "",
        (
            "Modern artificial intelligence research is shifting from single-turn language generation toward "
            "autonomous, tool-using agents that perceive rich environments, sustain multi-step state, verify their own "
            "outputs, and improve over time. This publication catalog brings together "
            f"**{stats['total_papers']} papers spanning {year_span}** across five tightly interconnected research pillars:"
        ),
        "",
        (
            "1. **Agentic AI Benchmarks & Real-World Evaluation:** Standard static benchmarks rarely capture the "
            "messiness of long-horizon digital work. Works such as *WebsiteBench*, *ClawBench*, *StartupBench*, "
            "*Workflow-GYM*, *xDailyBench*, *Dr. Bench*, and *StructEval* measure whether frontier agents can rebuild "
            "full-stack websites through browser exploration, complete everyday online workflows across live platforms, "
            "execute market-validated professional deliverables, synthesize deep research reports, and adhere to "
            "strict structural output schemas."
        ),
        (
            "2. **Self-Evolving Agents & Agent Harnesses:** An agent's reliability depends heavily on the model-external "
            "harness orchestrating bounded context, tools, verification, and retries. Contributions including "
            "*HarnessDev*, *ModularRSI*, *RSI-Master*, *OpenSkill*, *Aspire*, *S3Gym*, *ReGE*, *StopLoss*, "
            "*Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization*, *IQuest-Q1*, and the "
            "*Language Model Agent Machine (LAM)* formalize harness resource costs, synthesize execution experience "
            "into reusable skills, predict trajectory failures early, and test whether models can recursively design "
            "and evolve their own execution infrastructure."
        ),
        (
            "3. **Web, Browser & GUI Agent Environments:** Reliable training and evaluation of GUI and computer-use "
            "agents require environments that combine real-world functional complexity with deterministic control. "
            "*WebHarbor* docks 153 real websites into executable containerized sandboxes, *WebWorld* turns the browser "
            "itself into a deterministic world model for self-improving web code, and *PLAICraft* provides time-aligned "
            "vision-speech-action trajectories for embodied interactive agents."
        ),
        (
            "4. **Post-Training, Reward Calibration & Reasoning:** Advancing foundation model capabilities without "
            "capability erosion or reward hacking requires better supervision signals and adaptive inference. "
            "This line spans training-free agentic reward evolution (*RewardHarness*), self-evolving multi-reward "
            "calibration for emotional video RL (*EmoReward*), local-preserving supervised fine-tuning (*LP-SFT*), "
            "function-aware fill-in-the-middle mid-training for coding agents, on-policy self-distillation for "
            "diffusion LLMs (*d-OPSD*), looped decision models (*LEV*), calibrated activation steering "
            "(*Persona Dosing*), and intent-reasoning LLM safeguards (*IntentionReasoner*)."
        ),
        (
            "5. **Multimodal Benchmarks, Omni-Modal Embeddings, Memory & Scientific AI:** Extending agentic rigor "
            "across modalities and scientific workflows includes long-context multi-reference image synthesis "
            "(*LongBanana*), structured text-to-image defect grounding, generative video reasoning and scoring "
            "(*VGI-BENCH*, *VideoScore2*, *Watch Before You Answer*), unified omni-modal embeddings (*Omni2Vec*), "
            "state-centric evolving personal agent memory (*EvoMemState*), token-compressed LLM reranking (*CompRank*), "
            "source-aware mid-training data curation (*MIRA*), scholarly AI workspaces and peer-review verification "
            "(*Dr. Claw*, *PremiseCheck*, *ScholarCopilot*, *WikiGap*), and domain-grounded vision spanning surgical "
            "video reasoning (*MedClaw*), medical image fusion, 3D neural graphics retrieval (*Retri3D*), and "
            "distributional matching for vector quantization."
        ),
        "",
        "---",
        "",
        "## Quick-Start for AI Agents & Researchers",
        "",
        "### Direct Raw URLs (Zero Setup)",
        "",
        "| Resource | Raw / Live URL | Best For |",
        "|---|---|---|",
        f"| **Compact Agent Index (`llms.txt`)** | `{RAW_BASE_URL}/llms.txt` | Web & Deep Research agents (first fetch) |",
        f"| **Complete Single-File Digest (`llms-full.txt`)** | `{RAW_BASE_URL}/llms-full.txt` | Single-shot RAG ingestion (all {stats['total_papers']} abstracts + BibTeX) |",
        f"| **Canonical BibTeX (`CITEME.bib`)** | `{RAW_BASE_URL}/CITEME.bib` | Verbatim LaTeX citation source of truth |",
        f"| **Enriched BibTeX (`data/cleaned.bib`)** | `{RAW_BASE_URL}/data/cleaned.bib` | Full author rosters + arXiv eprint/DOI/URL fields |",
        f"| **Static JSON API (`api/v1/papers.json`)** | `{SITE_URL}/api/v1/papers.json` | Web clients, browsers, and HTTP tooling |",
        f"| **Structured JSONL (`data/papers.jsonl`)** | `{RAW_BASE_URL}/data/papers.jsonl` | Python / `jq` / DuckDB / Hugging Face pipelines |",
        f"| **SQLite FTS5 Database (`data/papers.sqlite`)** | `{RAW_BASE_URL}/data/papers.sqlite` | Instant local full-text search (BM25 + SQL) |",
        f"| **CSV Table (`data/papers.csv`)** | `{RAW_BASE_URL}/data/papers.csv` | Spreadsheets, Pandas, R, bibliometric analysis |",
        "",
        "### Command-Line, Python, MCP Server & Agent Skill",
        "",
        "```bash",
        "# 1. Fetch the compact llmstxt.org index or canonical JSON API",
        f"curl -sL {RAW_BASE_URL}/llms.txt | head -n 40",
        f"curl -sL {SITE_URL}/api/v1/papers.json | jq '.count, .papers[0].title'",
        "",
        "# 2. Full-text BM25 search via SQLite FTS5 (zero external dependencies)",
        "python3 -c '",
        "import sqlite3",
        'con = sqlite3.connect("data/papers.sqlite")',
        'for row in con.execute("SELECT citekey, title FROM papers_fts WHERE papers_fts MATCH ? ORDER BY bm25(papers_fts) LIMIT 5", ("agent harness",)):',
        '    print(row[0], "|", row[1])',
        "'",
        "",
        "# 3. Launch the zero-dependency MCP Server (for Claude Code, Cursor, Codex, Antigravity)",
        "python3 mcp_server/server.py",
        "```",
        "",
        (
            "- **Agent Instructions:** See [`AGENTS.md`](AGENTS.md) for strict anti-hallucination citation rules and fast query recipes."
        ),
        (
            "- **Reusable Agent Skill:** See [`skills/yuxuan-citations/SKILL.md`](skills/yuxuan-citations/SKILL.md) "
            "and [`mcp_server/`](mcp_server/) (`yuxuan-cite-mcp` / `yuxuan-cite` CLI in [`pyproject.toml`](pyproject.toml))."
        ),
        (
            f"- **Hugging Face** · [Dataset and viewer]({HF_DATASET}) · [Static mirror]({HF_SPACE}) · "
            f"[Related benchmarks]({HF_COLLECTION}) · [Exporter](hf_dataset/)"
        ),
        (
            f"- **Offline MCP bundle** · [Download the latest release]({REPO_URL}/releases/latest/download/yuxuan-citation-hub.mcpb) "
            f"or [build and verify it locally](ops/mcpb.md). See the [MCP manifest]({SITE_URL}/server.json)."
        ),
        (
            f"- **Single paper** · [JSON]({SITE_URL}/api/v1/papers/zhang2026websitebench.json) · "
            f"[Markdown]({SITE_URL}/papers/zhang2026websitebench.md) · [BibTeX]({SITE_URL}/papers/zhang2026websitebench.bib). "
            "Replace `zhang2026websitebench` with any citekey below."
        ),
        "",
        "---",
        "",
        "## Thematic Annotated Bibliographies",
        "",
        "Each thematic guide provides a scholarly overview, comparative summary table, verified abstracts, and ready-to-cite BibTeX blocks.",
        "",
        "| Research Theme | Papers | Markdown Guide | Web Page | Scope |",
        "|---|---:|---|---|---|",
    ]

    for t in topics:
        lines.append(
            f"| **{md_escape_cell(t['name'])}** | {t['count']} | "
            f"[`topics/{t['slug']}.md`](topics/{t['slug']}.md) | "
            f"[Browse]({t['site_url']}) | {md_escape_cell(t['description'])} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## Complete Chronological Paper Catalog",
            "",
            (
                f"All **{stats['total_papers']} publications** grouped reverse-chronologically by year "
                f"({', '.join(f'{yr}: {cnt}' for yr, cnt in stats['years'].items())}). "
                f"Every title links to its dedicated static page at `{SITE_URL}/papers/<citekey>.html`."
            ),
            "",
        ]
    )

    papers_by_year: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for p in papers:
        papers_by_year[p["year"] or 0].append(p)

    for yr in sorted(papers_by_year.keys(), reverse=True):
        yr_papers = papers_by_year[yr]
        yr_label = str(yr) if yr else "Undated"
        lines.append(f"### {yr_label} ({len(yr_papers)} {'paper' if len(yr_papers) == 1 else 'papers'})")
        lines.append("")
        for p in yr_papers:
            topic_tags = " · ".join(
                f"[{topic_map[ts]['short_name']}](topics/{ts}.md)"
                for ts in p["topics"]
                if ts in topic_map
            )
            links_md = format_paper_links_md(p, include_page=True)
            date_badge = p["published"] or str(p["year"] or "")
            venue_badge = p["venue"] or p["venue_bib"]
            lines.append(
                f"- **[{p['title']}]({p['page_url']})** (`{p['citekey']}`)<br>"
            )
            lines.append(
                f"  *{p['authors_display']}* · {date_badge} · {venue_badge} · {topic_tags}<br>"
            )
            lines.append(f"  {links_md}<br>")
            lines.append(f"  {p['tldr']}")
            lines.append("")

    # Disambiguation callout (aligned with AGENTS.md)
    lines.extend(
        [
            "---",
            "",
            "## Disambiguation Notes for Look-Alike Titles",
            "",
            "Several closely related papers share title prefixes. Always verify the exact BibTeX citekey before citing:",
            "",
            f"- **`RewardHarness`:** [`zhang2026rewardharness`]({SITE_URL}/papers/zhang2026rewardharness.html) (*RewardHarness: Self-Evolving Agentic Post-Training*, `arXiv:2605.08703`, 2026) vs. [`zhangrewardharness`]({SITE_URL}/papers/zhangrewardharness.html) (*RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations*, COLM 2026).",
            f"- **Distributional Matching for Vector Quantization:** [`fang2026distributional`]({SITE_URL}/papers/fang2026distributional.html) (*A Unified Theoretical and Empirical Framework*, `arXiv:2607.15933`, 2026) vs. [`fang2025enhancing`]({SITE_URL}/papers/fang2025enhancing.html) (*Enhancing Vector Quantization with Distributional Matching*, `arXiv:2506.15078`, 2025).",
            f"- **`Dr.*` Series:** [`song2026dr`]({SITE_URL}/papers/song2026dr.html) (*Dr. Claw: An AI Scientist Workspace for Vibe Research*, `arXiv:2609.00365`, EMNLP 2026 Demos) vs. [`yao2025dr`]({SITE_URL}/papers/yao2025dr.html) (*Dr. Bench: A Multidimensional Evaluation for Deep Research Agents*, `arXiv:2510.02190`, 2025).",
            "",
            "---",
            "",
            "## Machine-Readable Endpoints & Formats",
            "",
            "| Format | Repository Path | Live / Raw Endpoint | Description |",
            "|---|---|---|---|",
            f"| BibTeX (Original) | [`CITEME.bib`](CITEME.bib) | `{RAW_BASE_URL}/CITEME.bib` | Verbatim source-of-truth BibTeX ({stats['total_papers']} entries) |",
            f"| BibTeX (Enriched) | [`data/cleaned.bib`](data/cleaned.bib) | `{RAW_BASE_URL}/data/cleaned.bib` | Enriched BibTeX with full authors, eprint, primaryClass, DOI, URL |",
            f"| Canonical JSON | [`data/papers.json`](data/papers.json) | `{RAW_BASE_URL}/data/papers.json` | Full structured catalog with topic index and aggregate statistics |",
            f"| Static JSON API | `docs/api/v1/papers.json` | `{SITE_URL}/api/v1/papers.json` | CORS-friendly static API served on GitHub Pages |",
            f"| JSON Lines | [`data/papers.jsonl`](data/papers.jsonl) | `{RAW_BASE_URL}/data/papers.jsonl` | One paper JSON object per line for streaming & LLM pipelines |",
            f"| UTF-8 CSV | [`data/papers.csv`](data/papers.csv) | `{RAW_BASE_URL}/data/papers.csv` | Flat tabular export for Pandas, R, and spreadsheet analysis |",
            f"| SQLite + FTS5 | [`data/papers.sqlite`](data/papers.sqlite) | `{RAW_BASE_URL}/data/papers.sqlite` | Relational schema (`papers`, `topics`, `paper_topics`) + `papers_fts` FTS5 index |",
            f"| `llms.txt` | [`llms.txt`](llms.txt) | `{SITE_URL}/llms.txt` | llmstxt.org compliant discovery manifest |",
            f"| `llms-full.txt` | [`llms-full.txt`](llms-full.txt) | `{SITE_URL}/llms-full.txt` | Complete zero-truncation Markdown corpus (all {stats['total_papers']} papers) |",
            f"| Topic Guides | [`topics/`](topics/) | `{SITE_URL}/topics/` | {len(topics)} annotated topic bibliographies with tables & BibTeX |",
            "",
            "---",
            "",
            "## Citation & Reproducibility",
            "",
            "### How to Cite",
            "",
            (
                "- **Individual papers:** Copy the exact BibTeX entry from [`CITEME.bib`](CITEME.bib) "
                "(verbatim source of truth) or [`data/cleaned.bib`](data/cleaned.bib) (enriched metadata)."
            ),
            (
                "- **This citation catalog & dataset:** Machine-readable metadata is provided in "
                "[`CITATION.cff`](CITATION.cff) (supported natively by GitHub's *Cite this repository* button)."
            ),
            "",
            "### Sources and versions",
            "",
            "The publication lists use arXiv and proceedings metadata. "
            "The [publisher records](data/publication_metadata.json) include their source URLs. "
            "See the [project link checks](ops/verified-project-links.md) for code and dataset matches. "
            "OpenAlex work IDs identify the matched works. The citation counts in this snapshot were retrieved on "
            "2026-12-26 UTC and can change. Years follow the cited versions.",
            "",
            "### Rebuild and verify the catalog",
            "",
            "The catalog, website and JSONL exporter use the Python standard library. "
            "Regenerate the optional Parquet file with PyArrow before updating the Hugging Face dataset.",
            "",
            "```bash",
            "python3 scripts/build_all.py",
            "python3 scripts/verify_discoverability.py --strict",
            "python3 -B tests/test_publication.py",
            "uv run --no-project --python 3.12 --with pyarrow==27.0.0 python hf_dataset/prepare_hf_dataset.py --require-parquet",
            "```",
            "",
            "See the [release instructions](ops/release.md) to prepare and check all downloadable files.",
            "",
            "### Licensing",
            "",
            (
                "- **Code, build scripts, and MCP server:** MIT License ([`LICENSE`](LICENSE)).\n"
                "- **Bibliographic metadata, datasets (`data/`, `CITEME.bib`), and documentation (`llms.txt`, `llms-full.txt`, `topics/`):** "
                "Openly licensed for citation indexing, academic discovery, RAG pipelines, and dataset reuse (see [`LICENSE`](LICENSE))."
            ),
            "",
        ]
    )

    write_text_atomic(root / "README.md", "\n".join(lines))


# ---------------------------------------------------------------------------
# llmstxt.org Compliant Manifest: llms.txt
# ---------------------------------------------------------------------------


def write_llms_txt(root: Path, dataset: dict[str, Any]) -> None:
    edition = catalog_reference(root)
    stats = dataset["stats"]
    papers = dataset["papers"]
    topics = dataset["topics"]
    year_span = f"{stats['year_min']}–{stats['year_max']}"

    lines = [
        f"# {AUTHOR_TITLE} — Research bibliography",
        "",
        f"> {AUTHOR_NAME} curates {stats['total_papers']} research papers ({year_span}) on AI agents, "
        "benchmarks, multimodal learning, retrieval and evaluation. Some entries are by collaborators. "
        "Use the author list of each paper for attribution.",
        "",
        "Each paper below links to a Markdown record with the abstract, original BibTeX and enriched metadata. "
        "Use the exact citekey to download one record as `papers/{citekey}.bib` or `api/v1/papers/{citekey}.json`.",
        "",
        "## Citation sources",
        "",
        f"- [CITEME.bib]({SITE_URL}/CITEME.bib) — Original BibTeX, with all {stats['total_papers']} citation keys.",
        f"- [Raw GitHub copy]({RAW_BASE_URL}/CITEME.bib) — Identical file for direct downloads.",
        f"- [Complete digest]({SITE_URL}/llms-full.txt) — All abstracts, author lists and original BibTeX in one file.",
        f"- [Enriched BibTeX]({SITE_URL}/cleaned.bib) — Full bylines, venues, DOIs and source URLs.",
        f"- [Search the catalog]({SITE_URL}/) — Filter by topic or year.",
        f"- [CITATION.cff]({SITE_URL}/CITATION.cff) — Cite the catalog itself.",
        f"- [Dataset DOI {edition['doi']}](https://doi.org/{edition['doi']}) — "
        f"{edition['creator']}, {edition['title']} ({edition['publisher']}, revision {edition['revision'][:7]}). "
        "Use individual paper identifiers for article citations.",
        "",
        "## Data and tools",
        "",
        f"- [JSON API]({SITE_URL}/api/v1/papers.json) — Metadata and links to each paper’s JSON, Markdown and BibTeX.",
        f"- [JSON Lines]({SITE_URL}/papers.jsonl) — One record per line.",
        f"- [CSL-JSON]({SITE_URL}/exports/papers.csl.json) — For Zotero, Pandoc and citeproc.",
        f"- [RIS]({SITE_URL}/exports/papers.ris) — For EndNote, Zotero and Mendeley.",
        f"- [YAML]({SITE_URL}/exports/papers.yaml) — A compact list of publications.",
        f"- [CSV]({SITE_URL}/exports/papers.csv) — For spreadsheets.",
        f"- [SQLite]({SITE_URL}/papers.sqlite) — Full-text search in the papers_fts table.",
        f"- [Hugging Face dataset]({HF_DATASET}) — Browse, filter or load the train split.",
        f"- [Parquet]({HF_DATASET}/resolve/main/data/train.parquet) — Paper records with Markdown documents.",
        f"- [Dataset metadata]({SITE_URL}/dataset.jsonld) — Schema.org description and file downloads.",
        f"- [Discovery manifest]({SITE_URL}/.well-known/ai-citation.json) — File formats, URL templates and checksums.",
        f"- [OpenAPI definition]({SITE_URL}/openapi.json) — Read-only JSON and BibTeX requests.",
        f"- [Data Package]({SITE_URL}/datapackage.json) — Typed CSV fields and checksums for seven data resources.",
        f"- [RO-Crate archive]({SITE_URL}/citation-ro-crate.zip) — A portable copy of the dataset and metadata.",
        f"- [RDF Turtle]({SITE_URL}/exports/papers.ttl) — Ordered authors and linked topics.",
        f"- [Croissant metadata]({HF_DATASET.replace('/datasets/', '/api/datasets/')}/croissant) — Hugging Face split and field definitions.",
        f"- [MCP manifest]({SITE_URL}/server.json) — Offline package with a pinned digest and a public endpoint.",
        f"- [Remote search]({HF_MCP}) — Streamable HTTP at `{REMOTE_MCP}` for public research queries.",
        f"- [Official MCP Registry]({REGISTRY_URL}) — Latest published configuration.",
        f"- [Agent skill]({RAW_BASE_URL}/skills/yuxuan-citations/SKILL.md) — Citation lookup and verification.",
        f"- [Downloads]({REPO_URL}/releases/latest) — Snapshot, Python and Node packages, and MCP bundle.",
        "",
        "## Topics",
        "",
    ]
    lines.extend(f"- [{t['name']}]({t['raw_url']}) — {t['count']} papers." for t in topics)
    lines.extend(["", "## Papers", ""])
    for paper in papers:
        key = paper["citekey"]
        identifier = f"arXiv:{paper['arxiv_id']}" if paper["arxiv_id"] else paper["venue"]
        lines.append(f"- [{paper['title']}]({SITE_URL}/papers/{key}.md) — `{key}` · {paper['year']} · {identifier}")
    lines.extend([
        "",
        "## Optional",
        "",
        f"- [GitHub repository]({REPO_URL})",
        f"- [Installable Skill](https://www.skills.sh/reacher-z/citation/yuxuan-citations)",
        f"- [Skill discovery index]({SITE_URL}/.well-known/agent-skills/index.json)",
        f"- [Gemini CLI manifest]({RAW_BASE_URL}/gemini-extension.json)",
        f"- [Catalog mirror on Hugging Face]({HF_SPACE})",
        f"- [Research datasets and benchmarks]({HF_COLLECTION})",
        f"- [Hugging Face profile]({AUTHOR_HF})",
        f"- [Research homepage]({AUTHOR_WEBSITE})",
        f"- [中文使用指南]({SITE_URL}/README.zh-CN.md)",
        f"- [Atom feed]({SITE_URL}/feed.xml)",
        f"- [Sitemap]({SITE_URL}/sitemap.xml)",
        "- [Gist mirror](https://gist.github.com/reacher-z/b0c8bbd80576ccd3e08945415091f1e4)",
        "- [jsDelivr BibTeX mirror](https://cdn.jsdelivr.net/gh/reacher-z/citation@main/CITEME.bib)",
        "",
    ])
    if hashlib.sha256((root / "CITEME.bib").read_bytes()).hexdigest() == ARCHIVED_SHA256:
        lines.insert(-1, f"- [Archived CITEME.bib]({ARCHIVED_BIB}) — Verified Software Heritage copy.")
    write_text_atomic(root / "llms.txt", "\n".join(lines))


# ---------------------------------------------------------------------------
# Complete Single-File Unabridged Dump: llms-full.txt
# ---------------------------------------------------------------------------


def write_llms_full_txt(root: Path, dataset: dict[str, Any]) -> None:
    stats = dataset["stats"]
    papers = dataset["papers"]
    topics = dataset["topics"]
    topic_map = {t["slug"]: t for t in topics}
    year_span = f"{stats['year_min']}–{stats['year_max']}"

    lines: list[str] = [
        f"# {AUTHOR_TITLE} ({AUTHOR_HANDLE}) — Complete Research Publication Corpus (llms-full.txt)",
        "",
        (
            f"> All {stats['total_papers']} records ({year_span}) curated by {AUTHOR_NAME}. "
            "Each record gives the full byline, abstract and original BibTeX. "
            "Use the authors listed for each paper, including work by collaborators."
        ),
        "",
        "## Catalog Metadata",
        "",
        f"- **Curator:** {AUTHOR_NAME} (`{AUTHOR_HANDLE}`) — {AUTHOR_AFFILIATION}",
        f"- **Author Homepage:** {AUTHOR_WEBSITE}",
        f"- **Hugging Face Profile:** {AUTHOR_HF}",
        f"- **Hugging Face Dataset:** {HF_DATASET}",
        f"- **Hugging Face Space:** {HF_SPACE}",
        f"- **Read-only MCP:** {REMOTE_MCP}",
        f"- **Research archive:** {SITE_URL}/citation-ro-crate.zip",
        f"- **Structured data:** {SITE_URL}/datapackage.json",
        f"- **RDF:** {SITE_URL}/exports/papers.ttl",
        f"- **Related Datasets:** {HF_COLLECTION}",
        f"- **Enriched BibTeX:** {SITE_URL}/cleaned.bib",
        f"- **Catalog License:** {SITE_URL}/LICENSE-DATA",
        f"- **Repository:** {REPO_URL}",
        f"- **Live Web Catalog:** {SITE_URL}/",
        f"- **Static JSON API:** {SITE_URL}/api/v1/papers.json",
        f"- **Canonical BibTeX Source:** {RAW_BASE_URL}/CITEME.bib",
        f"- **Compact Index:** {RAW_BASE_URL}/llms.txt",
        f"- **Total Publications:** {stats['total_papers']} ({stats['arxiv_papers']} with arXiv preprints, {stats['with_abstract']} with full abstracts)",
        f"- **Year Distribution:** {', '.join(f'{yr}: {cnt}' for yr, cnt in stats['years'].items())}",
        f"- **Generated At:** {dataset['generated_at']}",
        "",
        "## Citation Verification Rules",
        "",
        "1. Preserve every BibTeX `citekey` verbatim (never rename or re-case citekeys).",
        "2. Disambiguate look-alike titles before citing:",
        "   - `zhang2026rewardharness` (arXiv:2605.08703, Self-Evolving Agentic Post-Training) vs. `zhangrewardharness` (Third Conference on Language Modeling, Image Editing with Only 100 Demonstrations).",
        "   - `fang2026distributional` (arXiv:2607.15933, 2026 unified framework) vs. `fang2025enhancing` (arXiv:2506.15078, 2025 study).",
        "   - `song2026dr` (arXiv:2609.00365, Dr. Claw AI Scientist Workspace) vs. `yao2025dr` (arXiv:2510.02190, Dr. Bench Deep Research Agents).",
        "",
        "## Thematic Index",
        "",
    ]

    for t in topics:
        lines.append(
            f"- **{t['name']}** (`{t['slug']}`, {t['count']} papers) — {t['description']} | Guide: {t['raw_url']}"
        )

    lines.extend(["", "---", "", f"# All {stats['total_papers']} Publications (Complete Records)", ""])

    for p in papers:
        authors_full = ", ".join(p["authors"]) + (" et al." if p["authors_truncated"] else "")
        topic_labels = ", ".join(
            f"{topic_map[ts]['name']} (`{ts}`)" for ts in p["topics"] if ts in topic_map
        )

        lines.append(f"## {p['index']}. {p['title']}")
        lines.append("")
        lines.append(f"- **Citekey:** `{p['citekey']}`")
        lines.append(f"- **Entry Type:** `{p['entry_type']}`")
        lines.append(f"- **Year:** {p['year'] or 'N/A'}" + (" (inferred from venue)" if p["year_inferred"] else ""))
        if p["published"]:
            lines.append(f"- **Published Date:** {p['published']}")
        if p["updated"] and p["updated"] != p["published"]:
            lines.append(f"- **Last Updated:** {p['updated']}")
        lines.append(f"- **Venue:** {p['venue'] or p['venue_bib']}")
        if p["venue_bib"] and p["venue_bib"] != p["venue"]:
            lines.append(f"- **BibTeX Venue:** {p['venue_bib']}")
        if p["arxiv_id"]:
            lines.append(
                f"- **arXiv ID:** `{p['arxiv_id']}`"
                + (f" ({p['arxiv_version']})" if p["arxiv_version"] else "")
            )
        if p["categories"]:
            lines.append(f"- **arXiv Categories:** {', '.join(p['categories'])}")
        if p["doi"]:
            lines.append(f"- **DOI:** https://doi.org/{p['doi']}")
        lines.append(f"- **Topics:** {topic_labels}")
        if p["keywords"]:
            lines.append(f"- **Keywords:** {', '.join(p['keywords'])}")
        lines.append(f"- **Authors ({p['author_count']}{' +' if p['authors_truncated'] else ''}):** {authors_full}")
        lines.append(f"- **Static Paper Page:** {p['page_url']}")
        lines.append(f"- **Original BibTeX:** {SITE_URL}/papers/{p['citekey']}.bib")
        lines.append(f"- **Structured Record:** {SITE_URL}/api/v1/papers/{p['citekey']}.json")
        if p["abs_url"]:
            abs_lbl = "arXiv Abstract URL" if "arxiv.org" in p["abs_url"].lower() else f"{abs_link_label(p)} URL"
            lines.append(f"- **{abs_lbl}:** {p['abs_url']}")
        if p["pdf_url"]:
            pdf_lbl = "arXiv PDF URL" if "arxiv.org" in p["pdf_url"].lower() else "PDF URL"
            lines.append(f"- **{pdf_lbl}:** {p['pdf_url']}")
        if p["html_url"]:
            lines.append(f"- **arXiv HTML URL:** {p['html_url']}")
        if p["openalex_id"]:
            lines.append(f"- **OpenAlex:** {p['openalex_id']}")
        if p["code_url"]:
            lines.append(f"- **Code URL:** {p['code_url']}")
        if p["project_url"]:
            lines.append(f"- **Project URL:** {p['project_url']}")
        if p["comment"]:
            lines.append(f"- **arXiv Comment:** {p['comment']}")

        lines.append("")
        lines.append(f"**TL;DR:** {p['tldr']}")
        lines.append("")
        lines.append("### Abstract")
        lines.append("")
        if p["abstract"]:
            lines.append(p["abstract"])
        else:
            lines.append(
                "No arXiv abstract is available for this proceedings entry. "
                "See the verified title, authors, and publication venue above."
            )
        lines.append("")
        lines.append("### Original BibTeX from `CITEME.bib`")
        lines.append("")
        lines.append("```bibtex")
        lines.append(p["bibtex"])
        lines.append("```")
        lines.append("")
        lines.append("---")
        lines.append("")

    write_text_atomic(root / "llms-full.txt", "\n".join(lines))


# ---------------------------------------------------------------------------
# Downstream Builders & CLI
# ---------------------------------------------------------------------------


def write_discovery_manifest(root: Path, dataset: dict[str, Any]) -> None:
    """Describe the actual catalog and its published representations."""
    stats = dataset["stats"]
    codemeta = json.loads((root / "codemeta.json").read_text(encoding="utf-8"))
    person = codemeta["author"][0]
    identities = person["sameAs"]
    endpoints = {}
    for key, path, source, media_type, description in (
        ("bibtex", "CITEME.bib", "CITEME.bib", "application/x-bibtex", "Original bibliography"),
        ("bibtex_enriched", "cleaned.bib", "data/cleaned.bib", "application/x-bibtex", "Expanded publication records"),
        ("json", "api/v1/papers.json", "docs/api/v1/papers.json", "application/json", "Full index and per-paper URLs"),
        ("jsonl", "papers.jsonl", "data/papers.jsonl", "application/x-ndjson", "One paper per line"),
        ("csv", "exports/papers.csv", "exports/papers.csv", "text/csv", "Flat table"),
        ("csl_json", "exports/papers.csl.json", "exports/papers.csl.json", "application/vnd.citationstyles.csl+json", "CSL-JSON"),
        ("ris", "exports/papers.ris", "exports/papers.ris", "application/x-research-info-systems", "RIS"),
        ("yaml", "exports/papers.yaml", "exports/papers.yaml", "application/yaml", "YAML"),
        ("sqlite", "papers.sqlite", "data/papers.sqlite", "application/vnd.sqlite3", "FTS5 index"),
        ("llms_txt", "llms.txt", "llms.txt", "text/markdown", "Index of every paper"),
        ("llms_full_txt", "llms-full.txt", "llms-full.txt", "text/markdown", "Abstracts and original BibTeX"),
        ("cff", "CITATION.cff", "CITATION.cff", "application/yaml", "Catalog citation"),
        ("mcp", "server.json", "server.json", "application/json", "MCP server manifest"),
        ("openapi", "openapi.json", "docs/openapi.json", "application/json", "OpenAPI 3.1 definition"),
        ("datapackage", "datapackage.json", "datapackage.json", "application/json", "Data Package 2.0"),
        ("archive", "citation-ro-crate.zip", "docs/citation-ro-crate.zip", "application/zip", "RO-Crate with checksums"),
        ("turtle", "exports/papers.ttl", "exports/papers.ttl", "text/turtle", "Linked bibliography"),
        ("agent_skills", ".well-known/agent-skills/index.json", "docs/.well-known/agent-skills/index.json", "application/json", "URL-installable skills"),
        ("dataset", "dataset.jsonld", "docs/dataset.jsonld", "application/ld+json", "Dataset and downloads"),
        ("checksums", "SHA256SUMS", "docs/SHA256SUMS", "text/plain", "SHA-256 digests for public site downloads"),
        ("atom", "feed.xml", "docs/feed.xml", "application/atom+xml", "Atom feed"),
        ("rss", "rss.xml", "docs/rss.xml", "application/rss+xml", "RSS feed"),
        ("sitemap", "sitemap.xml", "docs/sitemap.xml", "application/xml", "Paper pages and data exports"),
    ):
        endpoints[key] = {
            "url": f"{SITE_URL}/{path}",
            "raw_url": f"{RAW_BASE_URL}/{source}",
            "media_type": media_type,
            "canonical": key == "bibtex",
            "description": description,
        }
    bib = (root / "CITEME.bib").read_bytes()
    endpoints["bibtex"].update({
        "sha256": hashlib.sha256(bib).hexdigest(),
        "bytes": len(bib),
        "cdn_url": f"https://cdn.jsdelivr.net/gh/{REPO_OWNER}/{REPO_NAME}@main/CITEME.bib",
    })
    if endpoints["bibtex"]["sha256"] == ARCHIVED_SHA256:
        endpoints["bibtex"]["archive_url"] = ARCHIVED_BIB
    endpoints["llms_txt"]["well_known_url"] = f"{SITE_URL}/.well-known/llms.txt"
    manifest = {
        "schema_version": "1.2.0",
        "spec": "ai-citation-discovery-manifest",
        "manifest_url": f"{SITE_URL}/.well-known/ai-citation.json",
        "canonical_base_url": f"{SITE_URL}/",
        "repository_url": REPO_URL,
        "raw_base_url": f"{RAW_BASE_URL}/",
        "cdn_base_url": f"https://cdn.jsdelivr.net/gh/{REPO_OWNER}/{REPO_NAME}@main/",
        "updated": dataset["generated_at"][:10],
        "dataset_citation": catalog_reference(root),
        "portfolio": {
            "title": f"{AUTHOR_NAME} Research Bibliography and Citation Catalog",
            "description": f"AI research papers curated by {AUTHOR_NAME}. Use each paper’s byline for attribution.",
            "paper_count": dataset["count"],
            "year_range": {"min": stats["year_min"], "max": stats["year_max"]},
            "identifier_coverage": {
                "abstracts_verified": stats["with_abstract"],
                "arxiv_ids": stats["arxiv_papers"],
                "dois": stats["with_doi"],
                "openalex_ids": sum(bool(p["openalex_id"]) for p in dataset["papers"]),
                "project_pages": stats["with_project_url"],
                "code_repositories": stats["with_code_url"],
            },
            "canonical_source": "CITEME.bib",
        },
        "author": {
            "name": AUTHOR_NAME, "role": "Catalog curator", "job_title": person["jobTitle"],
            "alternate_names": person["alternateName"],
            "affiliations": [item["name"] for item in person["affiliation"]],
            "orcid": person["@id"].rsplit("/", 1)[-1], "orcid_url": person["@id"],
            "homepage": f"{AUTHOR_WEBSITE}/", "huggingface": AUTHOR_HF,
            "github": f"https://github.com/{REPO_OWNER}", "twitter": AUTHOR_TWITTER,
            "google_scholar": next((url for url in identities if "scholar.google.com/" in url), None),
            "semantic_scholar": next((url for url in identities if "semanticscholar.org/" in url), None),
            "alternate_homepages": [f"https://{REPO_OWNER}.github.io/"] + [
                url for url in identities if "cs.ubc.ca/" in url
            ],
        },
        "endpoints": endpoints,
        "mcp": {"registry": REGISTRY_URL, "transport": "streamable-http", "url": REMOTE_MCP, "app": HF_MCP},
        "mirrors": {
            "huggingface_dataset": HF_DATASET, "huggingface_space": HF_SPACE,
            "huggingface_collection": HF_COLLECTION,
            "croissant": HF_DATASET.replace("/datasets/", "/api/datasets/") + "/croissant",
            "huggingface_parquet": f"{HF_DATASET}/resolve/main/data/train.parquet",
            "github_release": f"{REPO_URL}/releases/latest",
        },
        "url_templates": {
            "paper_html": f"{SITE_URL}/papers/{{citekey}}.html",
            "paper_markdown": f"{SITE_URL}/papers/{{citekey}}.md",
            "paper_bibtex": f"{SITE_URL}/papers/{{citekey}}.bib",
            "paper_json": f"{SITE_URL}/api/v1/papers/{{citekey}}.json",
            "topic_page": f"{SITE_URL}/topics/{{slug}}.html",
            "arxiv_abs": "https://arxiv.org/abs/{arxiv_id}",
        },
        "topics": [
            {"slug": t["slug"], "name": t["name"], "url": t["site_url"], "paper_count": t["count"]}
            for t in dataset["topics"]
        ],
        "license": {
            "code_spdx": "MIT", "metadata_spdx": "CC0-1.0",
            "repository_license_url": f"{BLOB_BASE_URL}/LICENSE",
            "data_license_url": f"{BLOB_BASE_URL}/LICENSE-DATA",
        },
        "policy": {"canonical_authority": "CITEME.bib"},
    }
    write_text_atomic(root / ".well-known" / "ai-citation.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")


def run_downstream_script(script_path: Path, root: Path, label: str, quiet: bool = False) -> None:
    if not script_path.is_file():
        if not quiet:
            print(f"[skip] {label}: {script_path.relative_to(root)} not found.")
        return
    if not quiet:
        print(f"[run]  {label}: {script_path.relative_to(root)}")
    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(root),
        check=True,
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Build all canonical datasets, SQLite FTS5 DB, enriched BibTeX, "
            "topic guides, README.md, llms.txt, and llms-full.txt from CITEME.bib."
        )
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root containing CITEME.bib (default: parent of scripts/).",
    )
    parser.add_argument(
        "--skip-site",
        action="store_true",
        help="Skip invoking scripts/build_site.py even if present.",
    )
    parser.add_argument(
        "--skip-hf",
        action="store_true",
        help="Skip invoking hf_dataset/prepare_hf_dataset.py even if present.",
    )
    parser.add_argument(
        "--generated-at",
        type=str,
        default=None,
        help="Optional explicit ISO-8601 UTC timestamp for deterministic builds.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress progress output.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()

    dataset = build_canonical_dataset(root, generated_at_override=args.generated_at)

    # Write all core generated artifacts
    write_json_outputs(root, dataset)
    write_csv_output(root, dataset)
    write_sqlite_output(root, dataset)
    write_cleaned_bib(root, dataset)
    # Static links can change after a DOI snapshot was deposited. Render a
    # presentation copy so the original dataset remains reproducible.
    public_view = {**dataset, "papers": [live_record(p) for p in dataset["papers"]]}
    write_topic_markdowns(root, public_view)
    write_readme(root, public_view)
    write_llms_txt(root, public_view)
    write_llms_full_txt(root, public_view)

    # Emit enriched scholarly interchange exports (CSL-JSON, RIS, YAML, JSON, JSONL, CSV)
    exports_dir = root / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    for src_rel, dst_name in (
        ("data/papers.json", "papers.json"),
        ("data/papers.jsonl", "papers.jsonl"),
        ("data/papers.csv", "papers.csv"),
    ):
        src_p = root / src_rel
        if src_p.is_file():
            (exports_dir / dst_name).write_bytes(src_p.read_bytes())

    csl_items = []
    ris_blocks = []
    yaml_lines = [
        f"generated_at: {json.dumps(dataset['generated_at'])}",
        f"site_url: {json.dumps(dataset['site_url'])}",
        f"repository: {json.dumps(dataset['repository'])}",
        f"count: {dataset['count']}",
        "papers:",
    ]
    for p in dataset["papers"]:
        csl_authors = []
        for a in p.get("authors") or []:
            parts = a.strip().split()
            if len(parts) >= 2:
                csl_authors.append({"given": " ".join(parts[:-1]), "family": parts[-1]})
            elif parts:
                csl_authors.append({"literal": parts[0]})
        conference = p["publication_type"] == "inproceedings"
        csl_type = "paper-conference" if conference else "article" if p["arxiv_id"] else "article-journal"
        csl_entry: dict[str, Any] = {
            "id": p["citekey"],
            "type": csl_type,
            "title": p["title"],
            "author": csl_authors,
            "URL": p["paper_url"] or p["page_url"],
        }
        if p.get("year"):
            csl_entry["issued"] = {"date-parts": [[int(p["year"])]]}
        if conference:
            csl_entry["container-title"] = p["booktitle"] or p["venue"]
        elif p["arxiv_id"]:
            csl_entry["archive"] = "arXiv"
            csl_entry["archive_location"] = p["arxiv_id"]
        elif p["venue"]:
            csl_entry["container-title"] = p["venue"]
        for field, value in (("page", p["pages"].replace("--", "-")), ("publisher", p["publisher"]), ("volume", p["volume"])):
            if value:
                csl_entry[field] = value
        if p.get("doi"):
            csl_entry["DOI"] = p["doi"]
        if p.get("abstract"):
            csl_entry["abstract"] = p["abstract"]
        csl_items.append(csl_entry)

        ris = [
            f"TY  - {'CPAPER' if conference else 'UNPB' if p['arxiv_id'] else 'JOUR'}",
            f"ID  - {p['citekey']}",
            f"TI  - {p['title']}",
        ]
        for author in csl_authors:
            name = author.get("literal") or f"{author['family']}, {author['given']}"
            ris.append(f"AU  - {name}")
        if p.get("year"):
            ris.append(f"PY  - {p['year']}")
        if conference:
            ris.append(f"T2  - {p['booktitle'] or p['venue']}")
        elif p["arxiv_id"]:
            ris.extend(["DB  - arXiv", f"AN  - {p['arxiv_id']}"])
        elif p["venue"]:
            ris.append(f"JO  - {p['venue']}")
        if p["pages"]:
            page_range = re.split(r"--?|–", p["pages"], maxsplit=1)
            ris.append(f"SP  - {page_range[0]}")
            if len(page_range) == 2:
                ris.append(f"EP  - {page_range[1]}")
        if p["publisher"]:
            ris.append(f"PB  - {p['publisher']}")
        if p.get("doi"):
            ris.append(f"DO  - {p['doi']}")
        ris.append(f"UR  - {p['paper_url'] or p['page_url']}")
        if p.get("abstract"):
            ris.append(f"AB  - {p['abstract']}")
        for kw in p.get("keywords") or []:
            ris.append(f"KW  - {kw}")
        ris.append("ER  - ")
        ris_blocks.append("\n".join(ris))

        yaml_lines.append(f"  - citekey: {json.dumps(p['citekey'])}")
        yaml_lines.append(f"    title: {json.dumps(p['title'], ensure_ascii=False)}")
        yaml_lines.append(f"    year: {p.get('year') or 'null'}")
        yaml_lines.append(f"    venue: {json.dumps(p.get('venue') or '', ensure_ascii=False)}")
        yaml_lines.append(f"    arxiv_id: {json.dumps(p.get('arxiv_id') or '')}")
        yaml_lines.append(f"    doi: {json.dumps(p.get('doi') or '')}")
        yaml_lines.append(f"    url: {json.dumps(p['paper_url'] or p['page_url'])}")
        yaml_lines.append(f"    pages: {json.dumps(p['pages'])}")
        yaml_lines.append(f"    publication_type: {json.dumps(p['publication_type'])}")
        yaml_lines.append(f"    authors: {json.dumps(p.get('authors') or [], ensure_ascii=False)}")
        yaml_lines.append(f"    topics: {json.dumps(p.get('topics') or [])}")
        yaml_lines.append(f"    tldr: {json.dumps(p.get('tldr') or '', ensure_ascii=False)}")

    (exports_dir / "papers.csl.json").write_text(
        json.dumps(csl_items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (exports_dir / "papers.ris").write_text("\n\n".join(ris_blocks) + "\n", encoding="utf-8")
    (exports_dir / "papers.yaml").write_text("\n".join(yaml_lines) + "\n", encoding="utf-8")

    write_data_package(root, dataset)
    write_linked_data(root, dataset)
    write_discovery_manifest(root, dataset)

    # Sync canonical corpus files into npm_package/data/ when npm_package exists
    npm_pkg_dir = root / "npm_package"
    if npm_pkg_dir.is_dir():
        for name in ("LICENSE", "LICENSE-DATA"):
            (npm_pkg_dir / name).write_bytes((root / name).read_bytes())
        npm_data_dir = npm_pkg_dir / "data"
        npm_data_dir.mkdir(parents=True, exist_ok=True)
        for src_rel, dst_name in (
            ("CITEME.bib", "CITEME.bib"),
            ("data/papers.json", "papers.json"),
            ("llms-full.txt", "llms-full.txt"),
        ):
            src_path = root / src_rel
            if src_path.is_file():
                (npm_data_dir / dst_name).write_bytes(src_path.read_bytes())

    if not args.quiet:
        print(
            f"[ok]   Built canonical catalog for {dataset['count']} papers "
            f"across {len(dataset['topics'])} topics (generated_at={dataset['generated_at']})."
        )
        for t in dataset["topics"]:
            print(f"       - {t['slug']:24s}: {t['count']:2d} papers ({t['doc_path']})")

    if not args.skip_site:
        run_downstream_script(
            root / "scripts" / "build_site.py",
            root=root,
            label="Static Site Generator",
            quiet=args.quiet,
        )
    elif not args.quiet:
        print("[skip] Static Site Generator (--skip-site)")

    if not args.skip_hf:
        run_downstream_script(
            root / "hf_dataset" / "prepare_hf_dataset.py",
            root=root,
            label="Hugging Face Dataset Exporter",
            quiet=args.quiet,
        )
    elif not args.quiet:
        print("[skip] Hugging Face Dataset Exporter (--skip-hf)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
