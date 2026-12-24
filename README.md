# `reacher-z/citation` — Canonical Bibliography & Research Index of Yuxuan Zhang

`reacher-z/citation` is the canonical bibliography, citation registry, and structured research index for the publications of **Yuxuan Zhang** (`reacher-z`). Built for both human scholars and automated retrieval systems, the repository pairs verified BibTeX metadata with thematic synthesis covering **50 publications** across six interconnected research pillars: **Agentic RL / RSI**, **Computer-Use & Web Agents**, **Coding Agent Harnesses**, **Benchmarks**, **Multimodal / World Models**, and **Reasoning / Alignment**.

Rather than serving as an unannotated reference dump, this repository connects primary citation records with expository synthesis so academic authors, benchmark maintainers, and LLM/agent retrievers can cite individual papers reliably and trace how concepts evolve across the broader research program.

- **Web Portal (GitHub Pages):** [https://reacher-z.github.io/citation/](https://reacher-z.github.io/citation/)
- **Canonical BibTeX Anthology:** [`CITEME.bib`](CITEME.bib)
- **LLM Navigation Index:** [`llms.txt`](llms.txt)
- **Structured JSONL Catalog:** [`exports/papers.jsonl`](exports/papers.jsonl)
- **Repository Citation Metadata:** [`CITATION.cff`](CITATION.cff)
- **Cross-Pillar Synthesis:** [`topics/OVERVIEW.md`](topics/OVERVIEW.md)

---

## Research Program Overview

Across the 50 cataloged entries—spanning early visual dataset and medical image fusion studies (2021–2024), foundational benchmarks and grounded retrieval/safeguard systems (2025), and an intensive 2026 research program (37 dated 2026 papers plus one conference entry from the *Third Conference on Language Modeling*)—Yuxuan Zhang's research investigates how foundation models transition from static predictors into **self-improving, tool-using, visually grounded, and epistemically aligned agents**.

| Research Pillar | Count | Span | Core Focus Across the Corpus |
| --- | --- | --- | --- |
| [1. Agentic RL / RSI](#1-agentic-rl--rsi-10-papers) | 10 | 2026 | Autonomous experiment structuring, self-evolution, experience synthesis, evolving memory, early failure stopping, and on-policy self-distillation. |
| [2. Computer-Use & Web Agents](#2-computer-use--web-agents-5-papers) | 5 | 2026 | Docked website GUI environments, browser world models, website reconstruction, online tasks, and long-horizon professional workflows. |
| [3. Coding Agent Harnesses](#3-coding-agent-harnesses-7-papers) | 7 | 2026 | Function-aware mid-training, agentic CLI foundations, self-evolving harnesses, cost characterization, and domain workspaces. |
| [4. Benchmarks](#4-benchmarks-7-papers) | 7 | 2025–2026 | Market-validated workflows, professional consultation, deep research reports, structured outputs, multi-reference images, and video evaluation. |
| [5. Multimodal / World Models](#5-multimodal--world-models-12-papers) | 12 | 2021–2026, ? | Omni-modal embeddings, RL reward calibration, defect grounding, visually grounded post-training, embodied/3D data, VQ theory, and medical fusion. |
| [6. Reasoning / Alignment](#6-reasoning--alignment-9-papers) | 9 | 2025–2026 | Looped decision models, activation steering, adaptive safeguards, premise fact-checking, rubric data selection, citation training, and reranking. |

For an analytical account of how methods, evaluation signals, and reward mechanisms connect across these six pillars, consult [`topics/OVERVIEW.md`](topics/OVERVIEW.md).

---

## Quick-Start Usage

### 1. Fetch Artifacts via `curl`

Retrieve the BibTeX anthology, JSONL catalog, LLM index, or repository citation metadata directly from GitHub or GitHub Pages:

```bash
# Download the complete 50-paper BibTeX bibliography
curl -fsSL https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib -o CITEME.bib

# Download the line-delimited JSON catalog for programmatic pipelines
curl -fsSL https://raw.githubusercontent.com/reacher-z/citation/main/exports/papers.jsonl -o papers.jsonl

# Fetch the LLM-oriented index and repository citation file
curl -fsSL https://reacher-z.github.io/citation/llms.txt
curl -fsSL https://raw.githubusercontent.com/reacher-z/citation/main/CITATION.cff
```

### 2. Cite Papers in LaTeX / BibTeX

Place [`CITEME.bib`](CITEME.bib) alongside your manuscript and cite papers using the canonical keys listed in the tables below:

```latex
\documentclass{article}
\begin{document}

Autonomous agent scaffolding and self-improvement loops span recursive
harness evolution~\cite{wu2026harnessdev,wu2026modularrsi}, browser world
modeling~\cite{wu2026webworld}, and agentic post-training~\cite{zhang2026rewardharness}.

\bibliographystyle{plainnat}
\bibliography{CITEME}
\end{document}
```

To cite the curated bibliography repository itself, refer to [`CITATION.cff`](CITATION.cff).

### 3. Query `exports/papers.jsonl` in Python

The standard-library snippet below streams [`exports/papers.jsonl`](exports/papers.jsonl) over HTTPS, inspects the available fields on each JSON record, and searches across serialized entries without assuming fixed schema keys:

```python
import json
import urllib.request

JSONL_URL = "https://raw.githubusercontent.com/reacher-z/citation/main/exports/papers.jsonl"

with urllib.request.urlopen(JSONL_URL) as response:
    papers = [
        json.loads(line)
        for line in response.read().decode("utf-8").splitlines()
        if line.strip()
    ]

print(f"Loaded {len(papers)} papers; fields: {list(papers[0].keys())}")

# Case-insensitive search across all serialized metadata fields
query = "rewardharness"
matches = [paper for paper in papers if query in json.dumps(paper).lower()]
for match in matches:
    print(json.dumps(match, indent=2, ensure_ascii=False))
```

---

## Publication Catalog by Research Pillar (50 Papers)

Each of the 50 publications is assigned once to its primary thematic pillar below, preserving its exact BibTeX key, publication year, verbatim title, and arXiv identifier or venue. Secondary bridges across pillars are synthesized in [`topics/OVERVIEW.md`](topics/OVERVIEW.md).

### 1. Agentic RL / RSI (10 Papers)

This pillar focuses on closed-loop self-improvement and reinforcement-style adaptation for language models and agents. The papers examine how models structure autonomous improvement experiments (`du2026rsi`), self-evolve from vague goals (`wu2026aspire`), turn self-testing and self-judging into self-improvement (`shi2026s3gym`), acquire capabilities in open-world settings (`yan2026openskill`), optimize tool spaces via likelihood guidance (`zhang2026self`), build self-evolving post-training reward harnesses (`zhang2026rewardharness`), synthesize experience (`liang2026rege`), evolve personal agent memory state (`xiang2026evomemstate`), predict failure early (`liang2026stoploss`), and learn via on-policy self-distillation (`luo2026learning`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `du2026rsi` | 2026 | RSI-Master: Structuring experiments to guide autonomous model improvement | [arXiv:2609.35561](https://arxiv.org/abs/2609.35561) | Structuring experiments to guide autonomous model improvement. |
| `wu2026aspire` | 2026 | Aspire: Can Models Self-Evolve from Vague Goals? | [arXiv:2608.31111](https://arxiv.org/abs/2608.31111) | Studying autonomous model self-evolution from vague goals. |
| `shi2026s3gym` | 2026 | S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement? | [arXiv:2608.31100](https://arxiv.org/abs/2608.31100) | Coupling self-testing and self-judging for LLM self-improvement. |
| `yan2026openskill` | 2026 | OpenSkill: Open-World Self-Evolution for LLM Agents | [arXiv:2606.06741](https://arxiv.org/abs/2606.06741) | Open-world self-evolution for LLM agents. |
| `zhang2026self` | 2026 | Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization | [arXiv:2609.34151](https://arxiv.org/abs/2609.34151) | Self-evolving agents via likelihood-guided tool-space optimization. |
| `zhang2026rewardharness` | 2026 | RewardHarness: Self-Evolving Agentic Post-Training | [arXiv:2605.08703](https://arxiv.org/abs/2605.08703) | Self-evolving reward harness for agentic post-training. |
| `liang2026rege` | 2026 | ReGE: Stronger Agents through Experience Synthesis | [arXiv:2610.33861](https://arxiv.org/abs/2610.33861) | Building stronger agents through experience synthesis. |
| `xiang2026evomemstate` | 2026 | EvoMemState: Evolving Memory State for Personal Agents | [arXiv:2611.03743](https://arxiv.org/abs/2611.03743) | Evolving memory state mechanisms for personal agents. |
| `liang2026stoploss` | 2026 | StopLoss: Teaching Agents to Predict Failure and Stop Early | [arXiv:2610.25525](https://arxiv.org/abs/2610.25525) | Teaching agents to predict failure and terminate early. |
| `luo2026learning` | 2026 | Learning from the Self-future: On-policy Self-distillation for dLLMs | [arXiv:2606.18195](https://arxiv.org/abs/2606.18195) | On-policy self-distillation from future states for dLLMs. |

### 2. Computer-Use & Web Agents (5 Papers)

Research in this pillar embeds agents in live browsers, web codebases, and professional computer-use workflows. These works construct evolving GUI agent environments by docking real websites (`wang2026webharbor`), treat the browser as a world model for self-improving web code (`wu2026webworld`), and evaluate agents on website rebuilding through browser exploration (`zhang2026websitebench`), everyday online tasks (`zhang2026clawbench`), and long-horizon professional computer-use tasks (`zhu2026workflow`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `wang2026webharbor` | 2026 | WebHarbor: Docking real websites for evolving GUI agent environments | [arXiv:2611.03634](https://arxiv.org/abs/2611.03634) | Docking real websites for evolving GUI agent environments. |
| `wu2026webworld` | 2026 | WebWorld: The Browser as a World Model for Self-Improving Web Code | [arXiv:2608.30530](https://arxiv.org/abs/2608.30530) | Using the browser as a world model for self-improving web code. |
| `zhang2026websitebench` | 2026 | WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration? | [arXiv:2612.39766](https://arxiv.org/abs/2612.39766) | Evaluating whether AI agents can rebuild websites through browser exploration. |
| `zhang2026clawbench` | 2026 | ClawBench: Can AI Agents Complete Everyday Online Tasks? | [arXiv:2604.08523](https://arxiv.org/abs/2604.08523) | Benchmarking AI agent completion of everyday online tasks. |
| `zhu2026workflow` | 2026 | Workflow-gym: Towards long-horizon evaluation of computer-use agentic tasks in real-world professional fields | [arXiv:2606.11042](https://arxiv.org/abs/2606.11042) | Long-horizon evaluation of computer-use agentic tasks in professional fields. |

### 3. Coding Agent Harnesses (7 Papers)

This pillar separates foundation-model adaptation for coding and CLI agents from the surrounding orchestration harnesses. On the foundation side, it introduces function-aware fill-in-the-middle mid-training (`wang2026function`) and foundation capabilities for agentic CLI systems (`yang2026iquest`). On the harness side, it tests autonomous harness creation and evolution (`wu2026harnessdev`), generalizes recursive harness self-improvement (`wu2026modularrsi`), measures the cost of harnessing LLMs as agents (`zhao2026harnessing`), and designs specialized workspaces and heuristic harnesses for scientific research (`song2026dr`) and long-horizon surgical video reasoning (`fan2026medclaw`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `wu2026modularrsi` | 2026 | ModularRSI: Modular and generalizable recursive harness self-improvement | [arXiv:2609.14857](https://arxiv.org/abs/2609.14857) | Modular and generalizable recursive harness self-improvement. |
| `wu2026harnessdev` | 2026 | HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness? | [arXiv:2609.01437](https://arxiv.org/abs/2609.01437) | Evaluating whether LLMs can create and evolve their own agent harness. |
| `zhao2026harnessing` | 2026 | Harnessing LLMs as Agents: What Does It Cost? | [arXiv:2610.02488](https://arxiv.org/abs/2610.02488) | Cost analysis of harnessing LLMs as agents. |
| `yang2026iquest` | 2026 | IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems | [arXiv:2610.30949](https://arxiv.org/abs/2610.30949) | Advancing foundation capabilities for agentic CLI systems. |
| `wang2026function` | 2026 | Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models | [arXiv:2607.12463](https://arxiv.org/abs/2607.12463) | Function-aware fill-in-the-middle mid-training for coding agent models. |
| `song2026dr` | 2026 | Dr. Claw: An AI Scientist Workspace for Vibe Research | [arXiv:2609.00365](https://arxiv.org/abs/2609.00365) | AI scientist workspace for vibe research. |
| `fan2026medclaw` | 2026 | MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning | [arXiv:2608.14015](https://arxiv.org/abs/2608.14015) | Heuristic agent harness for long-horizon surgical video reasoning. |

### 4. Benchmarks (7 Papers)

Complementing the browser and computer-use evaluations in Pillar 2, these seven works establish dedicated benchmarks across agent workflows, consultation, deep research, structural generation, image synthesis, and generative video. A shared methodological direction across modalities is moving evaluation beyond shallow accuracy toward multidimensional, expert-verified, and reasoning-first judgment (`yao2025dr`, `cao2026longbanana`, `he2025videoscore2`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `zhu2026startupbench` | 2026 | StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows | [arXiv:2608.17800](https://arxiv.org/abs/2608.17800) | Benchmarking general-purpose agents on market-validated end-to-end workflows. |
| `peng2026xdailybench` | 2026 | xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems | [arXiv:2609.07784](https://arxiv.org/abs/2609.07784) | Benchmarking LLMs on professional consultation for real-life problems. |
| `yao2025dr` | 2025 | Dr. bench: A multidimensional evaluation for deep research agents, from answers to reports | [arXiv:2510.02190](https://arxiv.org/abs/2510.02190) | Multidimensional evaluation for deep research agents from answers to reports. |
| `yang2025structeval` | 2025 | StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs | [arXiv:2505.20139](https://arxiv.org/abs/2505.20139) | Benchmarking LLM capabilities to generate structural outputs. |
| `cao2026longbanana` | 2026 | LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis | [arXiv:2611.06856](https://arxiv.org/abs/2611.06856) | Expert-verified benchmark for long-context multi-reference image synthesis. |
| `he2026vgi` | 2026 | VGI-BENCH: Probing Visual Intelligence in Video Generation Models | [arXiv:2608.19583](https://arxiv.org/abs/2608.19583) | Probing visual intelligence in video generation models. |
| `he2025videoscore2` | 2025 | Videoscore2: Think before you score in generative video evaluation | [arXiv:2509.22799](https://arxiv.org/abs/2509.22799) | Reasoning-first ("think before you score") generative video evaluation. |

### 5. Multimodal / World Models (12 Papers)

This pillar encompasses multimodal representation learning, generative feedback and reward calibration, embodied and 3D data, and biomedical imaging. It links foundational datasets and attention-based medical image fusion (`chen2021celebhair`, `zhou2022attention`, `zhou2024edge`) and theoretical studies of distributional matching in vector quantization (`fang2025enhancing`, `fang2026distributional`) to unified omni-modal embeddings (`lu2026omni2vec`), time-aligned embodied vision-speech-action data (`he2025plaicraft`), 3D neural graphics retrieval (`guan2025retri3d`), visually grounded post-training (`zhang2026watch`), structured text-to-image defect grounding (`zhang2026and`), 100-demonstration image-editing preference learning (`zhangrewardharness`), and self-evolving RL reward calibration for emotional video generation (`zheng2026emoreward`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `lu2026omni2vec` | 2026 | Omni2Vec: From Omni-Modal Language Models to Unified Embeddings | [arXiv:2612.09747](https://arxiv.org/abs/2612.09747) | Deriving unified embeddings from omni-modal language models. |
| `zheng2026emoreward` | 2026 | EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL | [arXiv:2611.06518](https://arxiv.org/abs/2611.06518) | Self-evolving reward calibration for emotional video generation RL. |
| `zhang2026and` | 2026 | Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback | [arXiv:2606.06113](https://arxiv.org/abs/2606.06113) | Structured defect grounding (where, what, why, importance) for text-to-image feedback. |
| `zhang2026watch` | 2026 | Watch before you answer: Learning from visually grounded post-training | [arXiv:2604.05117](https://arxiv.org/abs/2604.05117) | Learning from visually grounded post-training ("watch before you answer"). |
| `zhangrewardharness` | ? | RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations | Third Conference on Language Modeling | Learning human preferences for image editing with only 100 demonstrations. |
| `he2025plaicraft` | 2025 | Plaicraft: Large-scale time-aligned vision-speech-action dataset for embodied ai | [arXiv:2505.12707](https://arxiv.org/abs/2505.12707) | Large-scale time-aligned vision-speech-action dataset for embodied AI. |
| `guan2025retri3d` | 2025 | Retri3D: 3D Neural Graphics Representation Retrieval | International Conference on Learning Representations | Retrieval of 3D neural graphics representations. |
| `fang2026distributional` | 2026 | Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework | [arXiv:2607.15933](https://arxiv.org/abs/2607.15933) | Unified theoretical and empirical framework for distributional matching in vector quantization. |
| `fang2025enhancing` | 2025 | Enhancing vector quantization with distributional matching: A theoretical and empirical study | [arXiv:2506.15078](https://arxiv.org/abs/2506.15078) | Theoretical and empirical study enhancing vector quantization via distributional matching. |
| `zhou2024edge` | 2024 | Edge-enhanced dilated residual attention network for multimodal medical image fusion | 2024 IEEE international conference on bioinformatics and biomedicine (BIBM) | Edge-enhanced dilated residual attention network for multimodal medical image fusion. |
| `zhou2022attention` | 2022 | An attention-based multi-scale feature learning network for multimodal medical image fusion | [arXiv:2212.04661](https://arxiv.org/abs/2212.04661) | Attention-based multi-scale feature learning network for multimodal medical image fusion. |
| `chen2021celebhair` | 2021 | Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba | International Conference on Knowledge Science, Engineering and Management | Large-scale CelebA-based dataset for hairstyle recommendation. |

### 6. Reasoning / Alignment (9 Papers)

The sixth pillar addresses inference control, safety alignment, data curation, factual verification, and knowledge-grounded generation. It covers looped decision models for thinking fast and deep (`song2026lev`), calibrated activation steering for graded trait control (`jin2026persona`), adaptive safeguards using intent reasoning and selective query refinement (`shen2025intentionreasoner`), efficient fact-checking of human and AI peer reviews (`song2026premisecheck`), rubric-anchored mid-training data selection (`wang2026mira`), local-preserving supervised fine-tuning informed by multimodal entropy structure (`wang2026lp`), surfacing cross-lingual knowledge gaps across Wikipedia editions (`wang2025wikigap`), training LLMs for academic writing with accurate citations (`wang2025scholarcopilot`), and efficient decoding-free reranking via token-level compression (`lu2026comprank`).

| Key | Year | Title | Identifier / Venue | Research Scope |
| --- | --- | --- | --- | --- |
| `song2026lev` | 2026 | LEV: Thinking Fast and Deep with Looped Decision Models | [arXiv:2610.20951](https://arxiv.org/abs/2610.20951) | Looped decision models for thinking fast and deep. |
| `jin2026persona` | 2026 | Persona Dosing: Calibrated Activation Steering for Graded Trait Control | [arXiv:2609.36388](https://arxiv.org/abs/2609.36388) | Calibrated activation steering for graded trait control. |
| `shen2025intentionreasoner` | 2025 | Intentionreasoner: Facilitating adaptive llm safeguards through intent reasoning and selective query refinement | [arXiv:2508.20151](https://arxiv.org/abs/2508.20151) | Adaptive LLM safeguards via intent reasoning and selective query refinement. |
| `song2026premisecheck` | 2026 | PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews | [arXiv:2610.21046](https://arxiv.org/abs/2610.21046) | Efficient fact-checking of human and AI peer reviews. |
| `wang2026mira` | 2026 | MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection | [arXiv:2605.30288](https://arxiv.org/abs/2605.30288) | Mid-training rubric anchoring for source-aware data selection. |
| `wang2026lp` | 2026 | LP-SFT: Local-Preserving Supervised Fine-Tuning via Multimodal Entropy Structure | [arXiv:2607.04733](https://arxiv.org/abs/2607.04733) | Local-preserving supervised fine-tuning via multimodal entropy structure. |
| `wang2025wikigap` | 2025 | WikiGap: Promoting epistemic equity by surfacing knowledge gaps between English Wikipedia and other language editions | [arXiv:2505.24195](https://arxiv.org/abs/2505.24195) | Promoting epistemic equity by surfacing cross-lingual Wikipedia knowledge gaps. |
| `wang2025scholarcopilot` | 2025 | Scholarcopilot: Training large language models for academic writing with accurate citations | [arXiv:2504.00824](https://arxiv.org/abs/2504.00824) | Training LLMs for academic writing with accurate citations. |
| `lu2026comprank` | 2026 | CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring | [arXiv:2606.11700](https://arxiv.org/abs/2606.11700) | Efficient LLM reranking via token-level compression and decoding-free scoring. |

---

## Repository Structure & Maintenance Notes

- [`CITEME.bib`](CITEME.bib): Master BibTeX database keyed by the 50 identifiers tabulated above (`du2026rsi`, `wu2026modularrsi`, etc.). Note that `zhangrewardharness` carries no explicit year marker (`?`) in the catalog and is listed by its conference venue (*Third Conference on Language Modeling*).
- [`exports/papers.jsonl`](exports/papers.jsonl): Structured JSONL export for programmatic indexing and retrieval workflows.
- [`llms.txt`](llms.txt) & [GitHub Pages](https://reacher-z.github.io/citation/): Entry points designed for LLM crawlers and interactive web navigation.
- [`topics/OVERVIEW.md`](topics/OVERVIEW.md): Narrative synthesis and cross-pillar routing matrix linking all 50 publications.
- [`CITATION.cff`](CITATION.cff): Machine-readable citation metadata for citing this repository.
