#!/usr/bin/env python3
"""Enrich bibliography metadata from authoritative public scholarly APIs.

Reads `data/raw_metadata.json` (parsed from `CITEME.bib` + arXiv Atom API) and
enriches all 50 papers using ONLY Python 3 standard library modules and read-only
HTTP GET requests to:
  - OpenAlex (`https://api.openalex.org/works`)
  - Crossref (`https://api.crossref.org/works`)
  - OpenReview (`https://api2.openreview.net/notes/search`)
  - arXiv Atom API (`https://export.arxiv.org/api/query`) for non-arXiv BibTeX
    entries whose arXiv preprints are discovered via OpenAlex.

Never fabricates abstracts, DOIs, venues, or author lists: unverified fields are
left empty (`""` or `None`). Refreshing an existing output keeps its curated
code and project URLs. Use a new --output path to inspect automatic matches.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_METADATA_PATH = REPO_ROOT / "data" / "raw_metadata.json"
OUTPUT_PATH = REPO_ROOT / "data" / "enrichment_overrides.json"

USER_AGENT = (
    "CitationHubEnricher/1.0 "
    "(https://github.com/reacher-z/citation; mailto:citation-audit@reacher-z.github.io)"
)

# Controlled 8-slug thematic research taxonomy covering all 50 publications.
TAXONOMY: dict[str, str] = {
    "agent-benchmarks": "Agent & LLM Benchmarks and Evaluation Suites",
    "self-evolving-agents": "Self-Evolving Agents, RSI & Agent Harnesses",
    "gui-web-agents": "GUI, Browser & Computer-Use Agents",
    "post-training-reasoning": "Post-Training, RL, Mid-Training & Reasoning",
    "multimodal-video-image": "Multimodal Video/Image Generation, VQA & VQ",
    "retrieval-memory-data": "Retrieval, Embeddings, Memory & Data Curation",
    "scientific-academic-ai": "AI for Science, Academic Writing & Peer Review",
    "vision-medical-3d": "Medical/Surgical Vision, 3D Graphics & Datasets",
}

# Verified thematic assignments, concise keywords, and strictly factual 1-sentence
# TL;DRs derived solely from verified titles and abstracts.
CURATED_ANNOTATIONS: dict[str, dict[str, Any]] = {
    "zhang2026rsibench": {
        "topics": ["agent-benchmarks", "self-evolving-agents"],
        "keywords": [
            "recursive self-improvement",
            "agent harness",
            "coding agents",
            "held-out generalization",
            "self-evolving agents",
        ],
        "tldr": (
            "Introduces RSIBench, a 100-task benchmark across Terminal, Environment Learning, "
            "Software Engineering, and Science evaluating whether coding agents with fixed weights "
            "can iteratively revise their own Pi harness and generalize gains to held-out tasks."
        ),
    },
    "zhang2026websitebench": {
        "topics": ["agent-benchmarks", "gui-web-agents"],
        "keywords": [
            "web agents",
            "browser exploration",
            "website reconstruction",
            "full-stack benchmark",
            "stateful workflows",
        ],
        "tldr": (
            "Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites "
            "with 46,916 hidden tests evaluating whether AI agents can explore a website "
            "via a browser and rebuild a functional offline replica without source-code access."
        ),
    },
    "lu2026omni2vec": {
        "topics": ["retrieval-memory-data", "multimodal-video-image"],
        "keywords": [
            "omni-modal embeddings",
            "multimodal retrieval",
            "contrastive learning",
            "KL distillation",
            "MMEB-V3",
        ],
        "tldr": (
            "Presents Omni2Vec, an open framework that transforms omni-modal language "
            "models into unified any-to-any multimodal embedding models using balanced "
            "exposure, source-homogeneous batching, and multi-positive contrastive learning."
        ),
    },
    "cao2026longbanana": {
        "topics": ["agent-benchmarks", "multimodal-video-image"],
        "keywords": [
            "image synthesis",
            "multi-reference generation",
            "long-context visual benchmark",
            "entity-relation graph",
            "agent harness",
        ],
        "tldr": (
            "Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 "
            "atomic checklist items evaluating long-context multi-reference image synthesis, "
            "alongside the LongBanana-Gen agent-harness framework."
        ),
    },
    "zheng2026emoreward": {
        "topics": ["post-training-reasoning", "multimodal-video-image", "self-evolving-agents"],
        "keywords": [
            "video generation RL",
            "reward calibration",
            "emotional expression",
            "reflective reward gating",
            "GRPO",
        ],
        "tldr": (
            "Proposes EmoReward, a self-evolving reward calibration mechanism using "
            "Reflective Reward Gating and cross-run RewardMemory to adaptively weight "
            "heterogeneous emotional cues during reinforcement learning for video generation."
        ),
    },
    "xiang2026evomemstate": {
        "topics": ["retrieval-memory-data", "self-evolving-agents"],
        "keywords": [
            "long-term agent memory",
            "personal agents",
            "relational state",
            "reasoning state",
            "reinforcement learning",
        ],
        "tldr": (
            "Introduces EvoMemState, a state-centric personal-agent memory framework that "
            "augments persistent facts with ontology-guided Relational States and "
            "RL-evolved Reasoning States to improve retrieval completeness and grounded responses."
        ),
    },
    "wang2026webharbor": {
        "topics": ["gui-web-agents", "agent-benchmarks"],
        "keywords": [
            "GUI web agents",
            "dockerized web environments",
            "post-authentication workflows",
            "reinforcement learning",
            "interactive benchmarks",
        ],
        "tldr": (
            "Presents WebHarbor, a suite of 153 executable dockerized website environments "
            "with 3,518 multi-step and post-authentication tasks built via human-agent "
            "collaboration for deterministic GUI agent evaluation and RL training."
        ),
    },
    "liang2026rege": {
        "topics": ["self-evolving-agents", "retrieval-memory-data"],
        "keywords": [
            "experience synthesis",
            "test-time self-improvement",
            "agent guidance",
            "trajectory consolidation",
            "token efficiency",
        ],
        "tldr": (
            "Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes "
            "prior execution records and artifacts into compact, self-contained guidance "
            "that improves subsequent agent accuracy while substantially reducing token usage."
        ),
    },
    "yang2026iquest": {
        "topics": ["post-training-reasoning", "self-evolving-agents"],
        "keywords": [
            "agentic foundation model",
            "Mixture-of-Experts",
            "CLI coding agents",
            "multi-scaffold post-training",
            "model merging",
        ],
        "tldr": (
            "Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE "
            "agentic foundation model built through pre-training, mid-training, "
            "multi-scaffold post-training, and model merging for agentic CLI and coding systems."
        ),
    },
    "liang2026stoploss": {
        "topics": ["self-evolving-agents", "post-training-reasoning"],
        "keywords": [
            "early stopping",
            "failure prediction",
            "coding agents",
            "outcome supervision",
            "cost efficiency",
        ],
        "tldr": (
            "Introduces StopLoss, a lightweight outcome-supervised external monitor that "
            "scores recent tool-step windows in a single forward pass to abort failing "
            "coding-agent runs early and substantially reduce cost per retained solve."
        ),
    },
    "song2026premisecheck": {
        "topics": ["scientific-academic-ai", "agent-benchmarks"],
        "keywords": [
            "peer review",
            "fact-checking",
            "ReviewFact benchmark",
            "premise decomposition",
            "decision models",
        ],
        "tldr": (
            "Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites "
            "human or AI peer-review comments into explicit premises checked by a lightweight "
            "decision model to match frontier LLM accuracy at much lower cost and latency."
        ),
    },
    "song2026lev": {
        "topics": ["post-training-reasoning"],
        "keywords": [
            "looped language models",
            "decision models",
            "adaptive depth",
            "test-time compute",
            "low-latency reasoning",
        ],
        "tldr": (
            "Presents LEV, a looped decision model that thinks deeper by rerunning its "
            "layers without decoding tokens and uses an on-demand stopper to raise accuracy "
            "on hard questions while preserving sub-50 ms latency."
        ),
    },
    "zhao2026harnessing": {
        "topics": ["self-evolving-agents", "post-training-reasoning"],
        "keywords": [
            "agent harness theory",
            "computational cost",
            "red-blue pebbling",
            "memory access bounds",
            "optimal checkpointing",
        ],
        "tldr": (
            "Introduces the Language Model Agent Machine (LAM), a resource-bounded "
            "abstraction establishing tight communication, memory-access, recomputation, "
            "and optimal verification-checkpointing bounds for LLM agent harnesses."
        ),
    },
    "jin2026persona": {
        "topics": ["post-training-reasoning"],
        "keywords": [
            "activation steering",
            "persona control",
            "calibrated trait dosing",
            "behavioral scale",
            "model steerability",
        ],
        "tldr": (
            "Studies graded persona dosing and introduces PersonaDose, a description-conditioned "
            "activation-steering controller calibrated against measured trait expression "
            "to hit targeted persona intensities while preserving coherence."
        ),
    },
    "du2026rsi": {
        "topics": ["self-evolving-agents", "post-training-reasoning", "scientific-academic-ai"],
        "keywords": [
            "recursive self-improvement",
            "autonomous post-training",
            "Experiment OS",
            "research DAG",
            "anti-hacking",
        ],
        "tldr": (
            "Introduces RSI-Master, a recursive self-improvement framework combining a "
            "regularized Experiment OS with Reviewer-Guided Research Orchestration over a "
            "research DAG to prevent hacking and strategy lock-in during autonomous post-training."
        ),
    },
    "zhang2026self": {
        "topics": ["self-evolving-agents", "retrieval-memory-data"],
        "keywords": [
            "tool-space optimization",
            "likelihood-guided scoring",
            "self-evolving agents",
            "tool selection",
            "context reduction",
        ],
        "tldr": (
            "Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space "
            "evolution method estimating each tool's contribution from counterfactual "
            "answer-likelihood changes to maintain persistent, transferable task-specific tool spaces."
        ),
    },
    "wu2026modularrsi": {
        "topics": ["self-evolving-agents"],
        "keywords": [
            "recursive self-improvement",
            "agent harness evolution",
            "modular decomposition",
            "contrastive trajectory analysis",
            "benchmark-disjoint evolution",
        ],
        "tldr": (
            "Presents ModularRSI, a benchmark-disjoint contrastive framework that decomposes "
            "an agent harness into five functional modules, evolves each independently on "
            "2,000 external tasks, and integrates them for generalizable cross-model gains."
        ),
    },
    "peng2026xdailybench": {
        "topics": ["agent-benchmarks"],
        "keywords": [
            "everyday assistance",
            "professional consultation",
            "implicit requirements",
            "rubric evaluation",
            "LLM benchmark",
        ],
        "tldr": (
            "Introduces xDailyBench, a 248-task benchmark across 51 real-life consultation "
            "scenarios graded with binary rubrics that exposes implicit-requirement inference "
            "as a persistent bottleneck for frontier LLMs."
        ),
    },
    "wu2026harnessdev": {
        "topics": ["agent-benchmarks", "self-evolving-agents"],
        "keywords": [
            "agent harness creation",
            "harness evolution",
            "infrastructure benchmark",
            "held-out transfer",
            "execution efficiency",
        ],
        "tldr": (
            "Introduces HarnessDev, a benchmark shifting evaluation from task outputs to "
            "runnable infrastructure by testing whether LLMs can create and iteratively "
            "evolve agent harnesses across four domains and 2,207 downstream instances."
        ),
    },
    "song2026dr": {
        "topics": ["scientific-academic-ai", "self-evolving-agents"],
        "keywords": [
            "AI scientist workspace",
            "human-in-the-loop research",
            "auditable workflows",
            "skill library",
            "coding-agent orchestration",
        ],
        "tldr": (
            "Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping "
            "CLI coding-agent executors with persistent state objects, a reusable skill "
            "library, and multi-executor coordination for auditable, recoverable research."
        ),
    },
    "wu2026aspire": {
        "topics": ["agent-benchmarks", "self-evolving-agents"],
        "keywords": [
            "vague-goal self-evolution",
            "weight evolution",
            "harness evolution",
            "hidden evaluation",
            "autonomous learning",
        ],
        "tldr": (
            "Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items "
            "across six natural-language capability goals testing whether models can "
            "self-evolve weights and harnesses from vague goals alone."
        ),
    },
    "shi2026s3gym": {
        "topics": ["agent-benchmarks", "self-evolving-agents"],
        "keywords": [
            "self-testing",
            "self-judging",
            "self-improvement",
            "interactive text games",
            "experience utilization",
        ],
        "tldr": (
            "Introduces S3Gym, an interactive benchmark across seven text-based games with "
            "executable verifiers diagnosing how effectively LLMs convert self-testing and "
            "self-judging into held-out self-improvement via ICL, memory, or training."
        ),
    },
    "wu2026webworld": {
        "topics": ["gui-web-agents", "self-evolving-agents", "post-training-reasoning"],
        "keywords": [
            "browser world model",
            "web code generation",
            "VLM self-improvement",
            "interaction contracts",
            "certified SFT",
        ],
        "tldr": (
            "Presents WebWorld, a self-improvement interface that uses an executable browser "
            "as a deterministic world model to verify typed interaction contracts and admit "
            "only certified interactive HTML transitions into SFT supervision."
        ),
    },
    "he2026vgi": {
        "topics": ["agent-benchmarks", "multimodal-video-image"],
        "keywords": [
            "video generation",
            "visual reasoning",
            "visual intelligence benchmark",
            "failure analysis",
            "denoising dynamics",
        ],
        "tldr": (
            "Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task "
            "domains and skill tags probing zero-shot visually grounded reasoning and "
            "evolving-process validity in video generation models."
        ),
    },
    "zhu2026startupbench": {
        "topics": ["agent-benchmarks"],
        "keywords": [
            "end-to-end workflows",
            "AI startup tasks",
            "deliverable evaluation",
            "general-purpose agents",
            "real-world benchmark",
        ],
        "tldr": (
            "Introduces StartupBench, an end-to-end general-purpose agent benchmark grounded "
            "in market-validated AI startup product workflows and fine-grained deliverable "
            "rubrics, where even top models complete only about 30% of tasks."
        ),
    },
    "fan2026medclaw": {
        "topics": ["vision-medical-3d", "self-evolving-agents", "multimodal-video-image"],
        "keywords": [
            "surgical video reasoning",
            "agent harness",
            "heuristic skill distillation",
            "long-horizon video",
            "MedClawBench",
        ],
        "tldr": (
            "Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic "
            "Skill Distillation for long-horizon surgical video reasoning, together with "
            "MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions."
        ),
    },
    "fang2026distributional": {
        "topics": ["multimodal-video-image"],
        "keywords": [
            "vector quantization",
            "distributional matching",
            "Wasserstein distance",
            "maximum mean discrepancy",
            "codebook collapse",
        ],
        "tldr": (
            "Presents a unified theoretical and empirical distributional matching framework "
            "for vector quantization using closed-form Wasserstein and nonparametric MMD "
            "objectives to mitigate training instability and codebook collapse in visual tokenization."
        ),
    },
    "wang2026function": {
        "topics": ["post-training-reasoning", "self-evolving-agents"],
        "keywords": [
            "coding agents",
            "mid-training",
            "fill-in-the-middle",
            "program dependency graph",
            "capability preservation",
        ],
        "tldr": (
            "Introduces function-aware fill-in-the-middle (FIM) mid-training using program "
            "dependency graph masking on 2.6B tokens of repository code to boost SWE-bench "
            "coding-agent performance while curbing post-training capability erosion."
        ),
    },
    "wang2026lp": {
        "topics": ["post-training-reasoning"],
        "keywords": [
            "supervised fine-tuning",
            "entropy structure",
            "local-preserving KL loss",
            "pass@k",
            "over-specialization",
        ],
        "tldr": (
            "Proposes LP-SFT, a local-preserving supervised fine-tuning objective applying "
            "a locally normalized KL loss over non-label top-K candidates to keep plausible "
            "base-endorsed alternatives alive while improving both pass@1 and pass@k."
        ),
    },
    "luo2026learning": {
        "topics": ["post-training-reasoning"],
        "keywords": [
            "diffusion LLMs",
            "on-policy self-distillation",
            "suffix conditioning",
            "step-level supervision",
            "reasoning post-training",
        ],
        "tldr": (
            "Introduces d-OPSD, an on-policy self-distillation framework for diffusion LLMs "
            "using self-generated answer suffix conditioning and step-level denoising "
            "supervision that outperforms RLVR and SFT with roughly 10% of the optimization steps."
        ),
    },
    "lu2026comprank": {
        "topics": ["retrieval-memory-data"],
        "keywords": [
            "LLM reranking",
            "token compression",
            "decoding-free scoring",
            "retrieval-augmented generation",
            "BEIR",
        ],
        "tldr": (
            "Proposes CompRank, a token-efficient LLM reranking framework combining "
            "decoupled document states, segment-wise token compression, and decoding-free "
            "scoring to achieve 4.9x-9.5x speedup while retaining only 10.2% of document tokens."
        ),
    },
    "zhu2026workflow": {
        "topics": ["agent-benchmarks", "gui-web-agents"],
        "keywords": [
            "computer-use agents",
            "GUI benchmark",
            "long-horizon workflows",
            "professional software",
            "error propagation",
        ],
        "tldr": (
            "Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks "
            "in specialized professional software environments, revealing that even the "
            "strongest models only slightly exceed 30% end-to-end success."
        ),
    },
    "yan2026openskill": {
        "topics": ["self-evolving-agents"],
        "keywords": [
            "open-world self-evolution",
            "skill synthesis",
            "self-built verifiers",
            "zero target supervision",
            "transferable skills",
        ],
        "tldr": (
            "Presents OpenSkill, an open-world self-evolution framework that extracts "
            "grounded knowledge and verification anchors from docs, repos, and the web to "
            "synthesize and refine transferable agent skills without target-task supervision."
        ),
    },
    "zhang2026and": {
        "topics": ["multimodal-video-image", "post-training-reasoning"],
        "keywords": [
            "text-to-image feedback",
            "structured defect grounding",
            "SDG-30K",
            "BoxFlow-GRPO",
            "diffusion alignment",
        ],
        "tldr": (
            "Proposes Structured Defect Grounding (SDG), casting text-to-image defect "
            "diagnosis as structured (location, type, reason, importance) set prediction "
            "with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment."
        ),
    },
    "wang2026mira": {
        "topics": ["retrieval-memory-data", "post-training-reasoning"],
        "keywords": [
            "data selection",
            "mid-training",
            "rubric discovery",
            "student scorers",
            "code corpus filtering",
        ],
        "tldr": (
            "Proposes MIRA, a source-aware mid-training data-selection framework that "
            "discovers per-source rubrics and distills them into scalable student scorers, "
            "matching full-corpus code benchmark performance with half the training tokens."
        ),
    },
    "zhang2026rewardharness": {
        "topics": ["self-evolving-agents", "post-training-reasoning", "multimodal-video-image"],
        "keywords": [
            "agentic reward modeling",
            "context evolution",
            "instruction-guided image editing",
            "FlowGRPO",
            "few-shot preference alignment",
        ],
        "tldr": (
            "Presents RewardHarness, a training-free self-evolving agentic reward framework "
            "that iteratively refines a tool-and-skill library from as few as 100 preference "
            "demonstrations to evaluate and RL-align instruction-guided image editing."
        ),
    },
    "zhang2026clawbench": {
        "topics": ["agent-benchmarks", "gui-web-agents"],
        "keywords": [
            "everyday online tasks",
            "live production websites",
            "web agents",
            "form filling",
            "submission interception",
        ],
        "tldr": (
            "Introduces ClawBench, an evaluation framework of 153 everyday online tasks "
            "across 144 live production platforms with a safe submission-interception layer, "
            "showing frontier AI agents still complete only a small fraction of tasks."
        ),
    },
    "zhang2026watch": {
        "topics": ["multimodal-video-image", "post-training-reasoning", "retrieval-memory-data"],
        "keywords": [
            "video understanding",
            "visual grounding",
            "post-training data curation",
            "linguistic bias",
            "VLM reinforcement learning",
        ],
        "tldr": (
            "Shows that 40-60% of questions in common long-video benchmarks can be answered "
            "from text cues alone, and introduces VidGround to curate visually grounded RL "
            "post-training data yielding up to +6.2 points with 69.1% of the original data."
        ),
    },
    "yao2025dr": {
        "topics": ["agent-benchmarks", "scientific-academic-ai"],
        "keywords": [
            "deep research agents",
            "long-form reports",
            "multidimensional evaluation",
            "retrieval trustworthiness",
            "reference bundles",
        ],
        "tldr": (
            "Introduces Dr. Bench, a multidimensional evaluation framework of 214 "
            "expert-curated tasks across 10 domains assessing long-form reports produced by "
            "Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness."
        ),
    },
    "he2025videoscore2": {
        "topics": ["multimodal-video-image", "post-training-reasoning"],
        "keywords": [
            "video quality evaluation",
            "chain-of-thought reward model",
            "VideoFeedback2",
            "GRPO",
            "Best-of-N sampling",
        ],
        "tldr": (
            "Presents VideoScore2, a multi-dimensional interpretable video evaluator trained "
            "via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score "
            "visual quality, text alignment, and physical consistency with chain-of-thought rationales."
        ),
    },
    "shen2025intentionreasoner": {
        "topics": ["post-training-reasoning"],
        "keywords": [
            "LLM safeguards",
            "intent reasoning",
            "selective query refinement",
            "over-refusal mitigation",
            "multi-reward RL",
        ],
        "tldr": (
            "Introduces IntentionReasoner, a dedicated LLM safeguard model trained via SFT "
            "and multi-reward RL on 163K annotated queries for intent reasoning, safety "
            "classification, and selective query rewriting to boost safety while reducing over-refusal."
        ),
    },
    "fang2025enhancing": {
        "topics": ["multimodal-video-image"],
        "keywords": [
            "vector quantization",
            "Wasserstein distance",
            "codebook utilization",
            "gradient mismatch",
            "visual representation learning",
        ],
        "tldr": (
            "Demonstrates theoretically and empirically that aligning feature and code "
            "vector distributions with Wasserstein distance mitigates training instability "
            "and codebook collapse in vector quantization, achieving near-100% utilization."
        ),
    },
    "wang2025wikigap": {
        "topics": ["scientific-academic-ai", "retrieval-memory-data"],
        "keywords": [
            "epistemic equity",
            "multilingual Wikipedia",
            "knowledge gaps",
            "human-computer interaction",
            "cross-lingual information access",
        ],
        "tldr": (
            "Presents WikiGap, a user-centered interface surfacing complementary facts from "
            "French, Russian, and Chinese Wikipedia inside English Wikipedia, improving "
            "fact-finding accuracy, speed, and usability in a mixed-methods study."
        ),
    },
    "yang2025structeval": {
        "topics": ["agent-benchmarks"],
        "keywords": [
            "structured output generation",
            "format adherence",
            "JSON/YAML/HTML/SVG",
            "format conversion",
            "LLM benchmark",
        ],
        "tldr": (
            "Introduces StructEval, a benchmark spanning 18 non-renderable and renderable "
            "structured formats across 44 generation and conversion task types with fidelity "
            "metrics exposing persistent gaps in structured output generation."
        ),
    },
    "he2025plaicraft": {
        "topics": ["vision-medical-3d", "multimodal-video-image", "retrieval-memory-data"],
        "keywords": [
            "embodied AI",
            "multimodal dataset",
            "Minecraft gameplay",
            "vision-speech-action",
            "millisecond alignment",
        ],
        "tldr": (
            "Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 "
            "participants capturing millisecond-aligned video, game audio, speech, mouse, "
            "and keyboard actions with an embodied-AI evaluation suite."
        ),
    },
    "guan2025retri3d": {
        "topics": ["vision-medical-3d", "retrieval-memory-data"],
        "keywords": [
            "3D retrieval",
            "neural graphics representations",
            "NeRF",
            "3D Gaussian Splatting",
            "view selection",
        ],
        "tldr": (
            "Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for "
            "NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis "
            "and a Smart Camera Movement Module to extract clean multi-view embeddings."
        ),
    },
    "wang2025scholarcopilot": {
        "topics": ["scientific-academic-ai", "retrieval-memory-data"],
        "keywords": [
            "academic writing",
            "citation generation",
            "retrieval-augmented generation",
            "scholarly retrieval",
            "arXiv corpus",
        ],
        "tldr": (
            "Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on "
            "500K arXiv papers that dynamically triggers reference lookup via a [RET] token "
            "and jointly optimizes coherent generation with accurate citations."
        ),
    },
    "zhou2024edge": {
        "topics": ["vision-medical-3d"],
        "keywords": [
            "medical image fusion",
            "dilated residual attention",
            "edge enhancement",
            "weighted nuclear norm",
            "brain tumor classification",
        ],
        "tldr": (
            "Proposes an edge-enhanced Dilated Residual Attention Network with a gradient "
            "operator and parameter-free softmax weighted nuclear-norm fusion strategy for "
            "fast multimodal medical image fusion evaluated on brain tumor classification."
        ),
    },
    "zhou2022attention": {
        "topics": ["vision-medical-3d"],
        "keywords": [
            "medical image fusion",
            "multi-scale feature learning",
            "dilated residual attention",
            "softmax nuclear norm",
            "clinical imaging",
        ],
        "tldr": (
            "Introduces a Dilated Residual Attention Network for multi-scale deep semantic "
            "feature extraction paired with a softmax and matrix nuclear-norm weighted "
            "fusion strategy for multimodal medical image fusion."
        ),
    },
    "chen2021celebhair": {
        "topics": ["vision-medical-3d", "retrieval-memory-data"],
        "keywords": [
            "CelebHair",
            "hairstyle recommendation",
            "CelebA",
            "facial landmarks",
            "vision dataset",
        ],
        "tldr": (
            "Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation "
            "dataset enriched with facial landmark features and deep CNN face-shape and "
            "hairstyle classifications."
        ),
    },
    "zhangrewardharness": {
        "topics": ["self-evolving-agents", "post-training-reasoning", "multimodal-video-image"],
        "keywords": [
            "agentic reward modeling",
            "instruction-guided image editing",
            "few-shot preference learning",
            "context evolution",
            "COLM 2026",
        ],
        "tldr": (
            "Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic "
            "reward framework that reframes reward modeling as context evolution to learn "
            "human preferences for instruction-guided image editing from only 100 demonstrations."
        ),
    },
}

URL_REGEX = re.compile(r"https?://[^\s<>\"'\)\]]+")


def http_get_text(url: str, accept: str = "application/json", retries: int = 3) -> str:
    """Polite read-only HTTP GET with retry/backoff."""
    last_err: Exception | None = None
    for attempt in range(retries):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": accept,
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt + 1 < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            if attempt + 1 < retries:
                time.sleep(1.0 * (attempt + 1))
                continue
            raise
    assert last_err is not None
    raise last_err


def http_get_json(url: str) -> dict[str, Any]:
    return json.loads(http_get_text(url, accept="application/json"))


def normalize_title(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def reconstruct_openalex_abstract(inv_index: dict[str, list[int]] | None) -> str:
    if not inv_index:
        return ""
    words: list[tuple[int, str]] = []
    for token, positions in inv_index.items():
        for pos in positions:
            words.append((pos, token))
    words.sort(key=lambda item: item[0])
    return normalize_space(" ".join(token for _, token in words))


def strip_doi_prefix(doi: str | None) -> str:
    if not doi:
        return ""
    doi = doi.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if doi.lower().startswith(prefix):
            doi = doi[len(prefix) :]
    return doi.strip()


def clean_url(url: str) -> str:
    """Strip trailing punctuation and `.git` suffixes from extracted URLs."""
    cleaned = (url or "").strip()
    while cleaned and cleaned[-1] in ".,;:!?)]}>'\"":
        cleaned = cleaned[:-1]
    parsed = urllib.parse.urlparse(cleaned)
    host = parsed.netloc.lower()
    if host in ("github.com", "www.github.com", "gitlab.com", "www.gitlab.com"):
        if cleaned.endswith(".git"):
            cleaned = cleaned[:-4]
        cleaned = cleaned.rstrip("/")
    return cleaned


def extract_urls_from_text(*texts: str) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for text in texts:
        if not text:
            continue
        for raw in URL_REGEX.findall(text):
            cleaned = clean_url(raw)
            if not cleaned:
                continue
            dedup_key = cleaned.rstrip("/").lower()
            if dedup_key not in seen:
                seen.add(dedup_key)
                out.append(cleaned)
    return out


def classify_urls(urls: list[str]) -> tuple[str, str]:
    """Classify cleaned URLs into `(code_url, project_url)`."""
    code_url = ""
    project_url = ""
    ignored_hosts = {
        "arxiv.org",
        "export.arxiv.org",
        "doi.org",
        "dx.doi.org",
        "openreview.net",
        "proceedings.iclr.cc",
        "semanticscholar.org",
        "www.semanticscholar.org",
        "openalex.org",
    }
    code_hosts = {
        "github.com",
        "www.github.com",
        "gitlab.com",
        "www.gitlab.com",
        "huggingface.co",
        "www.huggingface.co",
        "bitbucket.org",
        "codeberg.org",
    }

    # Prefer URLs with a trailing slash only when deduplicated cleanly.
    deduped: list[str] = []
    seen_norm: set[str] = set()
    for raw in urls:
        cleaned = clean_url(raw)
        if not cleaned:
            continue
        norm_key = cleaned.rstrip("/").lower()
        if norm_key in seen_norm:
            continue
        seen_norm.add(norm_key)
        deduped.append(cleaned)

    for url in deduped:
        host = urllib.parse.urlparse(url).netloc.lower()
        if not host or host in ignored_hosts:
            continue
        if host in code_hosts:
            if not code_url:
                code_url = url
        elif host.endswith(".github.io") or host not in code_hosts:
            if not project_url:
                project_url = url
    return code_url, project_url


def extract_arxiv_id_from_url(url: str | None) -> str | None:
    if not url:
        return None
    m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?", url, re.IGNORECASE)
    if m:
        return m.group(1)
    m2 = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", url, re.IGNORECASE)
    if m2:
        return m2.group(1)
    return None


def fetch_arxiv_records(arxiv_ids: list[str]) -> dict[str, dict[str, Any]]:
    """Fetch verified arXiv Atom records for a list of arXiv IDs."""
    if not arxiv_ids:
        return {}
    url = f"https://export.arxiv.org/api/query?id_list={','.join(arxiv_ids)}"
    xml_text = http_get_text(url, accept="application/atom+xml")
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(xml_text)
    records: dict[str, dict[str, Any]] = {}
    for entry in root.findall("a:entry", ns):
        raw_id = entry.findtext("a:id", "", ns)
        aid = extract_arxiv_id_from_url(raw_id)
        if not aid:
            continue
        title = normalize_space(entry.findtext("a:title", "", ns))
        abstract = normalize_space(entry.findtext("a:summary", "", ns))
        published = (entry.findtext("a:published", "", ns) or "").strip()
        authors = [
            normalize_space(a.findtext("a:name", "", ns))
            for a in entry.findall("a:author", ns)
            if a.findtext("a:name", "", ns)
        ]
        comment = normalize_space(entry.findtext("arxiv:comment", "", ns))
        doi = strip_doi_prefix(entry.findtext("arxiv:doi", "", ns))
        journal_ref = normalize_space(entry.findtext("arxiv:journal_ref", "", ns))
        records[aid] = {
            "arxiv_id": aid,
            "title": title,
            "abstract": abstract,
            "authors_full": authors,
            "published": published[:10] if len(published) >= 10 else published,
            "comment": comment,
            "doi": doi,
            "journal_ref": journal_ref,
            "abs_url": f"https://arxiv.org/abs/{aid}",
            "pdf_url": f"https://arxiv.org/pdf/{aid}.pdf",
            "extracted_urls": extract_urls_from_text(abstract, comment),
        }
    return records


def first_author_surname(paper: dict[str, Any]) -> str:
    authors_bib = paper.get("authors_bib") or ""
    first = authors_bib.split(" and ")[0].strip()
    if "," in first:
        return re.sub(r"[^a-z]", "", first.split(",")[0].lower())
    parts = first.split()
    return re.sub(r"[^a-z]", "", (parts[-1] if parts else "").lower())


def openalex_matches_paper(work: dict[str, Any], paper: dict[str, Any]) -> bool:
    """Strict verification that an OpenAlex work matches the target paper."""
    target_arxiv = paper.get("arxiv_id")
    if target_arxiv:
        work_doi = (work.get("doi") or "").lower()
        if target_arxiv in work_doi:
            return True
        for loc in work.get("locations") or []:
            if target_arxiv in (loc.get("landing_page_url") or "").lower():
                return True
            if target_arxiv in (loc.get("pdf_url") or "").lower():
                return True

    target_titles = {normalize_title(paper["title"])}
    arx_title = (paper.get("arxiv") or {}).get("title_arxiv")
    if arx_title:
        target_titles.add(normalize_title(arx_title))

    work_title = normalize_title(work.get("title") or "")
    if work_title not in target_titles:
        return False

    # Confirm author overlap to avoid title collisions across distinct papers.
    surname = first_author_surname(paper)
    oa_authors = " ".join(
        (a.get("author") or {}).get("display_name") or ""
        for a in (work.get("authorships") or [])
    ).lower()
    if surname and surname in re.sub(r"[^a-z ]", " ", oa_authors):
        return True
    if "yuxuan zhang" in oa_authors or "julian zhang" in oa_authors:
        return True
    return False


def fetch_openalex_all(papers: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Query OpenAlex via arXiv DOI batch first, then strict title search fallback."""
    matched: dict[str, dict[str, Any]] = {}

    # 1. Batch lookup by arXiv DOI (chunks of 25).
    arxiv_papers = [p for p in papers if p.get("arxiv_id")]
    by_arxiv: dict[str, str] = {p["arxiv_id"]: p["citekey"] for p in arxiv_papers}
    arxiv_ids = list(by_arxiv.keys())
    for i in range(0, len(arxiv_ids), 25):
        chunk = arxiv_ids[i : i + 25]
        flt = "|".join(f"https://doi.org/10.48550/arxiv.{aid}" for aid in chunk)
        url = (
            "https://api.openalex.org/works?filter=doi:"
            + urllib.parse.quote(flt, safe="|:/.")
            + "&per-page=50"
        )
        try:
            res = http_get_json(url)
            for work in res.get("results") or []:
                doi = (work.get("doi") or "").lower()
                for aid in chunk:
                    if aid in doi:
                        matched[by_arxiv[aid]] = work
                        break
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] OpenAlex batch lookup failed: {exc}", file=sys.stderr)
        time.sleep(0.2)

    # 2. Title-search fallback for unmatched papers (4 non-arXiv + merged venue DOIs).
    for paper in papers:
        ck = paper["citekey"]
        if ck in matched:
            continue
        query_title = (paper.get("arxiv") or {}).get("title_arxiv") or paper["title"]
        url = (
            "https://api.openalex.org/works?search="
            + urllib.parse.quote(query_title)
            + "&per-page=5"
        )
        try:
            res = http_get_json(url)
            for work in res.get("results") or []:
                if openalex_matches_paper(work, paper):
                    matched[ck] = work
                    break
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] OpenAlex title lookup failed for {ck}: {exc}", file=sys.stderr)
        time.sleep(0.18)

    return matched


def fetch_crossref_by_doi(doi: str) -> dict[str, Any] | None:
    if not doi or doi.lower().startswith("10.48550/arxiv."):
        return None
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    try:
        data = http_get_json(url)
        return data.get("message")
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] Crossref lookup failed for {doi}: {exc}", file=sys.stderr)
        return None


def fetch_openreview_note(title: str) -> dict[str, Any] | None:
    """Query OpenReview search API and match strictly by exact normalized title."""
    norm_target = normalize_title(title)
    # Use the main phrase before colon if present, else full title, for clean recall.
    term = title.split(":")[0].strip() if ":" in title else title
    url = f"https://api2.openreview.net/notes/search?term={urllib.parse.quote(term)}&limit=10"
    try:
        data = http_get_json(url)
    except Exception as exc:  # noqa: BLE001
        print(f"[warn] OpenReview lookup failed for {title!r}: {exc}", file=sys.stderr)
        return None

    def field_val(content: dict[str, Any], key: str) -> Any:
        val = content.get(key)
        if isinstance(val, dict) and "value" in val:
            return val["value"]
        return val

    best: dict[str, Any] | None = None
    for note in data.get("notes") or []:
        content = note.get("content") or {}
        nt = field_val(content, "title")
        if not nt or normalize_title(nt) != norm_target:
            continue
        abstract = normalize_space(field_val(content, "abstract") or "")
        venue = normalize_space(field_val(content, "venue") or "")
        authors = field_val(content, "authors") or []
        pdate = note.get("pdate") or note.get("cdate")
        published = ""
        if isinstance(pdate, (int, float)) and pdate > 0:
            published = dt.datetime.fromtimestamp(
                pdate / 1000.0, tz=dt.timezone.utc
            ).strftime("%Y-%m-%d")
        candidate = {
            "id": note.get("id") or "",
            "forum": note.get("forum") or note.get("id") or "",
            "title": normalize_space(nt),
            "venue": venue,
            "abstract": abstract,
            "authors_full": [normalize_space(a) for a in authors if a],
            "published": published,
            "forum_url": f"https://openreview.net/forum?id={note.get('forum') or note.get('id')}",
            "pdf_url": f"https://openreview.net/pdf?id={note.get('forum') or note.get('id')}",
        }
        # Prefer the note that has both an abstract and a venue.
        if best is None or (candidate["abstract"] and not best["abstract"]):
            best = candidate
    return best


def normalize_venue_name(
    paper: dict[str, Any],
    oa_work: dict[str, Any] | None,
    cr_msg: dict[str, Any] | None,
    or_note: dict[str, Any] | None,
) -> str:
    """Derive a crisp, strictly verified venue label from authoritative sources."""
    # 1. OpenReview explicit venue for COLM / ICLR Spotlight.
    if or_note and or_note.get("venue"):
        v = or_note["venue"]
        if v == "ICLR 2025 Spotlight":
            return "ICLR 2025 (Spotlight)"
        if "COLM" in v:
            return v

    # 2. Crossref authoritative container title for published conference DOIs.
    if cr_msg:
        containers = cr_msg.get("container-title") or []
        joined = " | ".join(containers)
        low = joined.lower()
        if "findings of the association for computational linguistics: emnlp 2026" in low:
            return "Findings of EMNLP 2026"
        if "emnlp" in low or "empirical methods in natural language processing" in low:
            if "system demonstrations" in low:
                return "EMNLP 2026 (System Demonstrations)"
            return "EMNLP 2026"
        if "third annual conference on language modeling" in low:
            return "COLM 2026"
        if "second annual conference on language modeling" in low:
            return "COLM 2025"
        if "bioinformatics and biomedicine" in low and "2024" in low:
            return "IEEE BIBM 2024"
        if "knowledge science, engineering and management" in low:
            return "KSEM 2021 (Springer LNCS)"

    # 3. OpenAlex non-arXiv peer-reviewed locations (e.g., TMLR).
    if oa_work:
        for loc in oa_work.get("locations") or []:
            src = ((loc.get("source") or {}).get("display_name") or "").strip()
            low_src = src.lower()
            if "transactions on machine learning research" in low_src:
                pub_yr = oa_work.get("publication_year") or paper.get("year")
                return f"TMLR {pub_yr}" if pub_yr else "TMLR"
            if "international conference on learning representations" in low_src:
                pub_yr = oa_work.get("publication_year") or paper.get("year")
                return f"ICLR {pub_yr}" if pub_yr else "ICLR"

    # 4. Verified acceptance notes in arXiv comments (e.g., NeurIPS 2026).
    comment = ((paper.get("arxiv") or {}).get("comment") or "").strip()
    if comment:
        if "NeurIPS 2026 Evaluations and Datasets Track" in comment:
            return "NeurIPS 2026 (Evaluations and Datasets Track)"
        if re.search(r"Accepted (?:by|at|to) NeurIPS 2026", comment, re.IGNORECASE):
            return "NeurIPS 2026"
        if re.search(r"Accepted (?:by|at|to) EMNLP 2026 System Demonstrations", comment, re.IGNORECASE):
            return "EMNLP 2026 (System Demonstrations)"
        if "EMNLP Main Conference" in comment:
            return "EMNLP 2026"

    # 5. Fallback to exact verified venue from CITEME.bib.
    return paper.get("venue_bib") or ""


def parse_bib_authors(authors_bib: str) -> list[str]:
    """Convert BibTeX `Last, First and ...` to `['First Last', ...]` (skipping `others`)."""
    out: list[str] = []
    for raw in authors_bib.split(" and "):
        raw = raw.strip()
        if not raw or raw.lower() == "others":
            continue
        if "," in raw:
            last, first = [x.strip() for x in raw.split(",", 1)]
            out.append(normalize_space(f"{first} {last}"))
        else:
            out.append(normalize_space(raw))
    return out


def build_overrides(raw_data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    papers: list[dict[str, Any]] = raw_data["papers"]
    print(f"[info] Loaded {len(papers)} papers from {RAW_METADATA_PATH}")

    # Step 1: OpenAlex enrichment across all 50 papers.
    print("[info] Querying OpenAlex (batch arXiv DOIs + title fallback)...")
    oa_by_key = fetch_openalex_all(papers)
    print(f"[info] OpenAlex matched {len(oa_by_key)}/{len(papers)} papers")

    # Step 2: Discover arXiv IDs for the 4 non-arXiv BibTeX entries via OpenAlex.
    discovered_arxiv_for_key: dict[str, str] = {}
    for paper in papers:
        ck = paper["citekey"]
        if paper.get("arxiv_id"):
            continue
        oa = oa_by_key.get(ck)
        if not oa:
            continue
        for loc in oa.get("locations") or []:
            aid = extract_arxiv_id_from_url(loc.get("landing_page_url")) or extract_arxiv_id_from_url(
                loc.get("pdf_url")
            )
            if aid:
                discovered_arxiv_for_key[ck] = aid
                break

    discovered_arxiv_records: dict[str, dict[str, Any]] = {}
    if discovered_arxiv_for_key:
        print(
            f"[info] Querying arXiv Atom API for discovered preprints: "
            f"{discovered_arxiv_for_key}"
        )
        discovered_arxiv_records = fetch_arxiv_records(list(discovered_arxiv_for_key.values()))
        time.sleep(0.3)

    # Step 3: OpenReview lookups for non-arXiv conference papers (ICLR / COLM).
    openreview_targets = [
        p for p in papers if not p.get("arxiv_id") and p["citekey"] not in discovered_arxiv_for_key
    ]
    or_by_key: dict[str, dict[str, Any]] = {}
    for paper in openreview_targets:
        ck = paper["citekey"]
        print(f"[info] Querying OpenReview for {ck}...")
        note = fetch_openreview_note(paper["title"])
        if note:
            or_by_key[ck] = note
        time.sleep(0.25)

    # Step 4: Crossref verification for non-arXiv publisher DOIs.
    cr_by_key: dict[str, dict[str, Any]] = {}
    for paper in papers:
        ck = paper["citekey"]
        oa = oa_by_key.get(ck)
        doi = strip_doi_prefix((oa or {}).get("doi"))
        if doi and not doi.lower().startswith("10.48550/arxiv.") and not doi.lower().startswith("10.20944/"):
            print(f"[info] Querying Crossref for {ck} (DOI: {doi})...")
            msg = fetch_crossref_by_doi(doi)
            if msg:
                cr_by_key[ck] = msg
            time.sleep(0.15)

    # Step 5: Assemble verified override records for all 50 citekeys.
    overrides: dict[str, dict[str, Any]] = {}
    for paper in papers:
        ck = paper["citekey"]
        arx = paper.get("arxiv") or {}
        disc_aid = discovered_arxiv_for_key.get(ck)
        disc_arx = discovered_arxiv_records.get(disc_aid) if disc_aid else None
        oa = oa_by_key.get(ck)
        cr = cr_by_key.get(ck)
        or_note = or_by_key.get(ck)

        # Abstract priority: arXiv > discovered arXiv > OpenReview > OpenAlex.
        abstract = normalize_space(
            arx.get("abstract")
            or (disc_arx or {}).get("abstract")
            or (or_note or {}).get("abstract")
            or reconstruct_openalex_abstract((oa or {}).get("abstract_inverted_index"))
            or ""
        )

        # Full authors priority: arXiv > discovered arXiv > OpenReview > BibTeX/OpenAlex.
        if arx.get("authors_full"):
            authors_full = list(arx["authors_full"])
        elif disc_arx and disc_arx.get("authors_full"):
            authors_full = list(disc_arx["authors_full"])
        elif or_note and or_note.get("authors_full"):
            authors_full = list(or_note["authors_full"])
        elif oa and oa.get("authorships"):
            authors_full = [
                normalize_space((a.get("author") or {}).get("display_name") or "")
                for a in oa["authorships"]
                if (a.get("author") or {}).get("display_name")
            ]
        else:
            authors_full = parse_bib_authors(paper.get("authors_bib") or "")

        # Year: keep CITEME.bib year if present; otherwise verify from Crossref/OpenAlex.
        year = paper.get("year")
        if year is None:
            if cr and (cr.get("issued") or {}).get("date-parts"):
                year = int(cr["issued"]["date-parts"][0][0])
            elif oa and oa.get("publication_year"):
                year = int(oa["publication_year"])

        # DOI: prefer canonical Crossref DOI, else verified OpenAlex DOI.
        doi = ""
        if cr and cr.get("DOI"):
            doi = strip_doi_prefix(cr["DOI"])
        elif oa and oa.get("doi"):
            doi = strip_doi_prefix(oa["doi"])
        elif arx.get("doi"):
            doi = strip_doi_prefix(arx["doi"])

        # Venue: verified published conference/journal venue, else exact BibTeX venue.
        venue = normalize_venue_name(paper, oa, cr, or_note)

        # Landing/abstract URL & PDF URL.
        abs_url = ""
        pdf_url = ""
        if arx:
            abs_url = arx.get("abs_url") or ""
            pdf_url = arx.get("pdf_url") or ""
        elif disc_arx:
            abs_url = disc_arx.get("abs_url") or ""
            pdf_url = disc_arx.get("pdf_url") or ""
        else:
            # Check OpenAlex primary location (e.g., ICLR Proceedings HTML + PDF).
            primary_loc = (oa or {}).get("primary_location") or {}
            if primary_loc.get("landing_page_url") and "doi.org" not in primary_loc["landing_page_url"]:
                abs_url = primary_loc["landing_page_url"]
            if primary_loc.get("pdf_url"):
                pdf_url = primary_loc["pdf_url"]
            if not abs_url and or_note:
                abs_url = or_note.get("forum_url") or ""
            if not pdf_url and or_note:
                pdf_url = or_note.get("pdf_url") or ""
            if not abs_url and doi:
                abs_url = f"https://doi.org/{doi}"

        # Clean & classify code_url vs project_url from verified abstract/comment URLs.
        candidate_urls: list[str] = []
        candidate_urls.extend(arx.get("extracted_urls") or [])
        if disc_arx:
            candidate_urls.extend(disc_arx.get("extracted_urls") or [])
        if or_note and or_note.get("abstract"):
            candidate_urls.extend(extract_urls_from_text(or_note["abstract"]))
        code_url, project_url = classify_urls(candidate_urls)

        # Publication date (ISO YYYY-MM-DD).
        published = ""
        oa_pub = str((oa or {}).get("publication_date") or "")[:10]
        or_pub = str((or_note or {}).get("published") or "")[:10]
        if arx.get("published"):
            published = arx["published"][:10]
        elif oa_pub and not (oa_pub.endswith("-01-01") and or_pub):
            published = oa_pub
        elif or_pub:
            published = or_pub
        elif disc_arx and disc_arx.get("published"):
            published = disc_arx["published"][:10]

        # OpenAlex citation count & work ID.
        citation_count = oa.get("cited_by_count") if oa is not None else None
        openalex_id = (oa.get("id") or "") if oa is not None else ""

        # Curated thematic taxonomy, keywords, and strictly factual 1-sentence TL;DR.
        ann = CURATED_ANNOTATIONS.get(ck)
        if ann is None:
            raise KeyError(f"Missing curated taxonomy/TLDR annotation for citekey: {ck}")
        for slug in ann["topics"]:
            if slug not in TAXONOMY:
                raise ValueError(f"Unknown topic slug {slug!r} for {ck}")

        overrides[ck] = {
            "abstract": abstract,
            "authors_full": authors_full,
            "year": year,
            "venue": venue,
            "doi": doi,
            "abs_url": abs_url,
            "pdf_url": pdf_url,
            "code_url": code_url,
            "project_url": project_url,
            "published": published,
            "topics": ann["topics"],
            "keywords": ann["keywords"],
            "tldr": ann["tldr"],
            "citation_count": citation_count,
            "openalex_id": openalex_id,
        }

    return overrides


def main() -> int:
    parser = argparse.ArgumentParser(description="Enrich bibliography metadata via public APIs.")
    parser.add_argument("--input", type=Path, default=RAW_METADATA_PATH)
    parser.add_argument("--output", type=Path, default=OUTPUT_PATH)
    args = parser.parse_args()

    with args.input.open("r", encoding="utf-8") as fh:
        raw_data = json.load(fh)

    previous = {}
    if args.output.is_file() and args.output.stat().st_size:
        previous = json.loads(args.output.read_text(encoding="utf-8"))
    overrides = build_overrides(raw_data)

    # Author-provided links often live only on the project site or in the paper
    # body. Abstract mining must not overwrite those reviewed destinations.
    for citekey, record in overrides.items():
        existing = previous.get(citekey, {})
        for field in ("code_url", "project_url"):
            link = existing.get(field)
            if isinstance(link, str) and link.startswith(("https://", "http://")):
                record[field] = link

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8") as fh:
        json.dump(overrides, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    # Summary stats
    total = len(overrides)
    with_abs = sum(1 for v in overrides.values() if v["abstract"])
    with_doi = sum(1 for v in overrides.values() if v["doi"])
    with_pdf = sum(1 for v in overrides.values() if v["pdf_url"])
    with_oa = sum(1 for v in overrides.values() if v["openalex_id"])
    with_code = sum(1 for v in overrides.values() if v["code_url"])
    with_proj = sum(1 for v in overrides.values() if v["project_url"])
    missing_year = [k for k, v in overrides.items() if not v["year"]]

    print(
        f"[done] Wrote {total} enriched records to {args.output}\n"
        f"  abstracts: {with_abs}/{total} | pdf_url: {with_pdf}/{total} | "
        f"doi: {with_doi}/{total} | openalex: {with_oa}/{total}\n"
        f"  code_url: {with_code} | project_url: {with_proj} | missing_year: {missing_year}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
