# Research Publication Catalog & Agent-Ready Citation Hub — Yuxuan Zhang

[![Papers](https://img.shields.io/badge/Papers-50%20Verified-1f6feb?style=flat-square)](https://reacher-z.github.io/citation/) [![Years](https://img.shields.io/badge/Years-2021%E2%80%932026-0969da?style=flat-square)](#complete-chronological-paper-catalog) [![License](https://img.shields.io/badge/License-MIT%20%2F%20CC0--1.0-2da44e?style=flat-square)](LICENSE) [![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live%20Catalog-8250df?style=flat-square)](https://reacher-z.github.io/citation/) [![llms.txt](https://img.shields.io/badge/llms.txt-llmstxt.org-bf3989?style=flat-square)](llms.txt) [![MCP Server](https://img.shields.io/badge/MCP%20Server-Zero--Dep%20Python-fb8500?style=flat-square)](mcp_server/) [![Formats](https://img.shields.io/badge/Formats-BibTeX%20%C2%B7%20JSONL%20%C2%B7%20CSV%20%C2%B7%20SQLite%20FTS5-57606a?style=flat-square)](#machine-readable-endpoints--formats)

> **Canonical, machine-readable bibliography and structured citation hub** for **[Yuxuan Zhang](https://yuxuan.world)** (`reacher-z`, University of British Columbia (UBC) · Natural and Artificial Intelligence Lab · Tiger Lab @ Waterloo). Indexes **50 verified publications (2021–2026)** from [`CITEME.bib`](CITEME.bib), enriched with verified arXiv abstracts, full author rosters, project/code repositories, thematic annotated bibliographies, [`llms.txt`](llms.txt) / [`llms-full.txt`](llms-full.txt), SQLite FTS5 full-text search, static JSON APIs, and a zero-dependency Model Context Protocol (MCP) server.

---

## Research Overview & Intellectual Themes

Modern artificial intelligence research is shifting from single-turn language generation toward autonomous, tool-using agents that perceive rich environments, sustain multi-step state, verify their own outputs, and improve over time. This publication catalog brings together **50 papers spanning 2021–2026** across five tightly interconnected research pillars:

1. **Agentic AI Benchmarks & Real-World Evaluation:** Standard static benchmarks rarely capture the messiness of long-horizon digital work. Works such as *WebsiteBench*, *ClawBench*, *StartupBench*, *Workflow-GYM*, *xDailyBench*, *Dr. Bench*, and *StructEval* measure whether frontier agents can rebuild full-stack websites through browser exploration, complete everyday online workflows across live platforms, execute market-validated professional deliverables, synthesize deep research reports, and adhere to strict structural output schemas.
2. **Self-Evolving Agents & Agent Harnesses:** An agent's reliability depends heavily on the model-external harness orchestrating bounded context, tools, verification, and retries. Contributions including *HarnessDev*, *ModularRSI*, *RSI-Master*, *OpenSkill*, *Aspire*, *S3Gym*, *ReGE*, *StopLoss*, *Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization*, *IQuest-Q1*, and the *Language Model Agent Machine (LAM)* formalize harness resource costs, synthesize execution experience into reusable skills, predict trajectory failures early, and test whether models can recursively design and evolve their own execution infrastructure.
3. **Web, Browser & GUI Agent Environments:** Reliable training and evaluation of GUI and computer-use agents require environments that combine real-world functional complexity with deterministic control. *WebHarbor* docks 153 real websites into executable containerized sandboxes, *WebWorld* turns the browser itself into a deterministic world model for self-improving web code, and *PLAICraft* provides time-aligned vision-speech-action trajectories for embodied interactive agents.
4. **Post-Training, Reward Calibration & Reasoning:** Advancing foundation model capabilities without capability erosion or reward hacking requires better supervision signals and adaptive inference. This line spans training-free agentic reward evolution (*RewardHarness*), self-evolving multi-reward calibration for emotional video RL (*EmoReward*), local-preserving supervised fine-tuning (*LP-SFT*), function-aware fill-in-the-middle mid-training for coding agents, on-policy self-distillation for diffusion LLMs (*d-OPSD*), looped decision models (*LEV*), calibrated activation steering (*Persona Dosing*), and intent-reasoning LLM safeguards (*IntentionReasoner*).
5. **Multimodal Benchmarks, Omni-Modal Embeddings, Memory & Scientific AI:** Extending agentic rigor across modalities and scientific workflows includes long-context multi-reference image synthesis (*LongBanana*), structured text-to-image defect grounding, generative video reasoning and scoring (*VGI-BENCH*, *VideoScore2*, *Watch Before You Answer*), unified omni-modal embeddings (*Omni2Vec*), state-centric evolving personal agent memory (*EvoMemState*), token-compressed LLM reranking (*CompRank*), source-aware mid-training data curation (*MIRA*), scholarly AI workspaces and peer-review verification (*Dr. Claw*, *PremiseCheck*, *ScholarCopilot*, *WikiGap*), and domain-grounded vision spanning surgical video reasoning (*MedClaw*), medical image fusion, 3D neural graphics retrieval (*Retri3D*), and distributional matching for vector quantization.

---

## Quick-Start for AI Agents & Researchers

### Direct Raw URLs (Zero Setup)

| Resource | Raw / Live URL | Best For |
|---|---|---|
| **Compact Agent Index (`llms.txt`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/llms.txt` | Web & Deep Research agents (first fetch) |
| **Complete Single-File Digest (`llms-full.txt`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/llms-full.txt` | Single-shot RAG ingestion (all 50 abstracts + BibTeX) |
| **Canonical BibTeX (`CITEME.bib`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib` | Verbatim LaTeX citation source of truth |
| **Enriched BibTeX (`data/cleaned.bib`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/cleaned.bib` | Full author rosters + arXiv eprint/DOI/URL fields |
| **Static JSON API (`api/v1/papers.json`)** | `https://reacher-z.github.io/citation/api/v1/papers.json` | Web clients, browsers, and HTTP tooling |
| **Structured JSONL (`data/papers.jsonl`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.jsonl` | Python / `jq` / DuckDB / Hugging Face pipelines |
| **SQLite FTS5 Database (`data/papers.sqlite`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.sqlite` | Instant local full-text search (BM25 + SQL) |
| **CSV Table (`data/papers.csv`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.csv` | Spreadsheets, Pandas, R, bibliometric analysis |

### Command-Line, Python, MCP Server & Agent Skill

```bash
# 1. Fetch the compact llmstxt.org index or canonical JSON API
curl -sL https://raw.githubusercontent.com/reacher-z/citation/main/llms.txt | head -n 40
curl -sL https://reacher-z.github.io/citation/api/v1/papers.json | jq '.count, .papers[0].title'

# 2. Full-text BM25 search via SQLite FTS5 (zero external dependencies)
python3 -c '
import sqlite3
con = sqlite3.connect("data/papers.sqlite")
for row in con.execute("SELECT citekey, title FROM papers_fts WHERE papers_fts MATCH ? ORDER BY bm25(papers_fts) LIMIT 5", ("agent harness",)):
    print(row[0], "|", row[1])
'

# 3. Launch the zero-dependency MCP Server (for Claude Code, Cursor, Codex, Antigravity)
python3 mcp_server/server.py
```

- **Agent Instructions:** See [`AGENTS.md`](AGENTS.md) for strict anti-hallucination citation rules and fast query recipes.
- **Reusable Agent Skill:** See [`skills/yuxuan-citations/SKILL.md`](skills/yuxuan-citations/SKILL.md) and [`mcp_server/`](mcp_server/) (`yuxuan-cite-mcp` / `yuxuan-cite` CLI in [`pyproject.toml`](pyproject.toml)).
- **Hugging Face Export:** See [`hf_dataset/`](hf_dataset/) for flat JSONL/Parquet dataset export scripts.

---

## Thematic Annotated Bibliographies

Each thematic guide provides a scholarly overview, comparative summary table, verified abstracts, and ready-to-cite BibTeX blocks.

| Research Theme | Papers | Markdown Guide | Web Page | Scope |
|---|---:|---|---|---|
| **Agent Benchmarks & Real-World Evaluation** | 14 | [`topics/agent-benchmarks.md`](topics/agent-benchmarks.md) | [Browse](https://reacher-z.github.io/citation/topics/agent-benchmarks.html) | Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities. |
| **Self-Evolving Agents & Agent Harnesses** | 19 | [`topics/self-evolving-agents.md`](topics/self-evolving-agents.md) | [Browse](https://reacher-z.github.io/citation/topics/self-evolving-agents.html) | Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models. |
| **GUI, Browser & Web Agent Environments** | 5 | [`topics/gui-web-agents.md`](topics/gui-web-agents.md) | [Browse](https://reacher-z.github.io/citation/topics/gui-web-agents.html) | Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation. |
| **Post-Training, Reward Modeling & Reasoning** | 18 | [`topics/post-training-reasoning.md`](topics/post-training-reasoning.md) | [Browse](https://reacher-z.github.io/citation/topics/post-training-reasoning.html) | Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards. |
| **Multimodal Video, Image Synthesis & Visual Evaluation** | 13 | [`topics/multimodal-video-image.md`](topics/multimodal-video-image.md) | [Browse](https://reacher-z.github.io/citation/topics/multimodal-video-image.html) | Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data. |
| **Retrieval, Embeddings, Agent Memory & Data Curation** | 12 | [`topics/retrieval-memory-data.md`](topics/retrieval-memory-data.md) | [Browse](https://reacher-z.github.io/citation/topics/retrieval-memory-data.html) | Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity. |
| **Scientific AI, Peer Review & Academic Workflows** | 6 | [`topics/scientific-academic-ai.md`](topics/scientific-academic-ai.md) | [Browse](https://reacher-z.github.io/citation/topics/scientific-academic-ai.html) | Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases. |
| **Medical Imaging, Surgical Video, 3D Graphics & Visual Representation** | 6 | [`topics/vision-medical-3d.md`](topics/vision-medical-3d.md) | [Browse](https://reacher-z.github.io/citation/topics/vision-medical-3d.html) | Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets. |

---

## Complete Chronological Paper Catalog

All **50 publications** grouped reverse-chronologically by year (2026: 38, 2025: 9, 2024: 1, 2022: 1, 2021: 1). Every title links to its dedicated static page at `https://reacher-z.github.io/citation/papers/<citekey>.html`.

### 2026 (38 papers)

- **[WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](https://reacher-z.github.io/citation/papers/zhang2026websitebench.html)** (`zhang2026websitebench`)  
  *Yuxuan Zhang, Yiwen Xie, Haoxiang Cao, Shaoyong Li, Hao Zhang, et al. (55 authors)* · 2026-12-23 · arXiv preprint arXiv:2612.39766 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)  
  [arXiv](https://arxiv.org/abs/2612.39766) · [PDF](https://arxiv.org/pdf/2612.39766.pdf) · [Project](https://website-bench.com/) · [Page](https://reacher-z.github.io/citation/papers/zhang2026websitebench.html)  
  Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether AI agents can explore a website via a browser and rebuild a functional offline replica without source-code access.

- **[Omni2Vec: From Omni-Modal Language Models to Unified Embeddings](https://reacher-z.github.io/citation/papers/lu2026omni2vec.html)** (`lu2026omni2vec`)  
  *Xuan Lu, Haohang Huang, Qiang Li, Weixiong Lin, Anhao Zhao, et al. (9 authors)* · 2026-12-06 · arXiv preprint arXiv:2612.09747 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2612.09747) · [PDF](https://arxiv.org/pdf/2612.09747.pdf) · [Code](https://github.com/EIT-NLP/Omni2Vec) · [Page](https://reacher-z.github.io/citation/papers/lu2026omni2vec.html)  
  Presents Omni2Vec, an open framework that transforms omni-modal language models into unified any-to-any multimodal embedding models using balanced exposure, source-homogeneous batching, and multi-positive contrastive learning.

- **[LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis](https://reacher-z.github.io/citation/papers/cao2026longbanana.html)** (`cao2026longbanana`)  
  *Haoxiang Cao, Yuxuan Zhang, Penghui Du, Bo Li, Jiajiong Cao, et al. (19 authors)* · 2026-11-04 · NeurIPS 2026 (Evaluations and Datasets Track) · [Agent Benchmarks](topics/agent-benchmarks.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [Project](https://long-banana.com/) · [Page](https://reacher-z.github.io/citation/papers/cao2026longbanana.html)  
  Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework.

- **[EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](https://reacher-z.github.io/citation/papers/zheng2026emoreward.html)** (`zheng2026emoreward`)  
  *Mingzhe Zheng, Yue Wu, Jing Tan, Chang Zou, Dengyang Jiang, et al. (22 authors)* · 2026-11-04 · arXiv preprint arXiv:2611.06518 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [Project](https://emoreward-project.github.io/) · [Page](https://reacher-z.github.io/citation/papers/zheng2026emoreward.html)  
  Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation.

- **[EvoMemState: Evolving Memory State for Personal Agents](https://reacher-z.github.io/citation/papers/xiang2026evomemstate.html)** (`xiang2026evomemstate`)  
  *Zhishang Xiang, Yunbo Tang, Zhongqiao Liu, Junkai Chen, Zerui Chen, et al. (10 authors)* · 2026-11-02 · arXiv preprint arXiv:2611.03743 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [Code](https://github.com/XMUDeepLIT/EvoMemState) · [Page](https://reacher-z.github.io/citation/papers/xiang2026evomemstate.html)  
  Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses.

- **[WebHarbor: Docking Real Websites for Evolving GUI Agent Environments](https://reacher-z.github.io/citation/papers/wang2026webharbor.html)** (`wang2026webharbor`)  
  *Zhaoyang Wang, Qianhui Wu, Boyu Gou, Demi Wang, Jiacheng Zhang, et al. (57 authors)* · 2026-11-02 · arXiv preprint arXiv:2611.03634 · [GUI & Web Agents](topics/gui-web-agents.md) · [Agent Benchmarks](topics/agent-benchmarks.md)  
  [arXiv](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [Code](https://github.com/aiming-lab/WebHarbor) · [Page](https://reacher-z.github.io/citation/papers/wang2026webharbor.html)  
  Presents WebHarbor, a suite of 153 executable dockerized website environments with 3,518 multi-step and post-authentication tasks built via human-agent collaboration for deterministic GUI agent evaluation and RL training.

- **[ReGE: Stronger Agents through Experience Synthesis](https://reacher-z.github.io/citation/papers/liang2026rege.html)** (`liang2026rege`)  
  *Jiarong Liang, Yubo Wang, Zijie Liu, Yuxuan Zhang, Ping Nie, et al. (6 authors)* · 2026-10-24 · arXiv preprint arXiv:2610.33861 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [Page](https://reacher-z.github.io/citation/papers/liang2026rege.html)  
  Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage.

- **[IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems](https://reacher-z.github.io/citation/papers/yang2026iquest.html)** (`yang2026iquest`)  
  *A. Jian Yang, An Huang, Bo Dan, Chen Mu, Chengran Yang, et al. (177 authors)* · 2026-10-22 · arXiv preprint arXiv:2610.30949 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [Page](https://reacher-z.github.io/citation/papers/yang2026iquest.html)  
  Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems.

- **[StopLoss: Teaching Agents to Predict Failure and Stop Early](https://reacher-z.github.io/citation/papers/liang2026stoploss.html)** (`liang2026stoploss`)  
  *Jiarong Liang, Xueguang Ma, Dongfu Jiang, Yuxuan Zhang, Ping Nie, et al. (6 authors)* · 2026-10-18 · arXiv preprint arXiv:2610.25525 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [Page](https://reacher-z.github.io/citation/papers/liang2026stoploss.html)  
  Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve.

- **[PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](https://reacher-z.github.io/citation/papers/song2026premisecheck.html)** (`song2026premisecheck`)  
  *Dingjie Song, Zhiling Yan, Ziqian Zhang, Yuxuan Zhang, Lichao Sun* · 2026-10-15 · arXiv preprint arXiv:2610.21046 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Agent Benchmarks](topics/agent-benchmarks.md)  
  [arXiv](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [Code](https://github.com/OpenLAIR/PremiseCheck) · [Page](https://reacher-z.github.io/citation/papers/song2026premisecheck.html)  
  Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency.

- **[LEV: Thinking Fast and Deep with Looped Decision Models](https://reacher-z.github.io/citation/papers/song2026lev.html)** (`song2026lev`)  
  *Dingjie Song, Zhiling Yan, Yuxuan Zhang, Lichao Sun* · 2026-10-14 · arXiv preprint arXiv:2610.20951 · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2610.20951) · [PDF](https://arxiv.org/pdf/2610.20951.pdf) · [Code](https://github.com/OpenLAIR/lev) · [Page](https://reacher-z.github.io/citation/papers/song2026lev.html)  
  Presents LEV, a looped decision model that thinks deeper by rerunning its layers without decoding tokens and uses an on-demand stopper to raise accuracy on hard questions while preserving sub-50 ms latency.

- **[Harnessing LLMs as Agents: What Does It Cost?](https://reacher-z.github.io/citation/papers/zhao2026harnessing.html)** (`zhao2026harnessing`)  
  *Zelin Zhao, Xinyu Guo, Jingyuan Zhang, Yuxuan Zhang, Yongxin Chen* · 2026-10-01 · arXiv preprint arXiv:2610.02488 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhao2026harnessing.html)  
  Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses.

- **[Persona Dosing: Calibrated Activation Steering for Graded Trait Control](https://reacher-z.github.io/citation/papers/jin2026persona.html)** (`jin2026persona`)  
  *Zehao Jin, Junran Wang, Ruixuan Deng, Jiahao Chen, Jingyuan Zhang, et al. (7 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.36388 · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2609.36388) · [PDF](https://arxiv.org/pdf/2609.36388.pdf) · [Page](https://reacher-z.github.io/citation/papers/jin2026persona.html)  
  Studies graded persona dosing and introduces PersonaDose, a description-conditioned activation-steering controller calibrated against measured trait expression to hit targeted persona intensities while preserving coherence.

- **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](https://reacher-z.github.io/citation/papers/du2026rsi.html)** (`du2026rsi`)  
  *Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, et al. (13 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.35561 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Scientific & Academic AI](topics/scientific-academic-ai.md)  
  [arXiv](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [Page](https://reacher-z.github.io/citation/papers/du2026rsi.html)  
  Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training.

- **[Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization](https://reacher-z.github.io/citation/papers/zhang2026self.html)** (`zhang2026self`)  
  *Xuanqi Zhang, Ruinan Jin, Running Yang, Yuxuan Zhang, Minghui Chen, et al. (7 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.34151 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhang2026self.html)  
  Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces.

- **[ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](https://reacher-z.github.io/citation/papers/wu2026modularrsi.html)** (`wu2026modularrsi`)  
  *Siwei Wu, Jincheng Ren, Yizhi Li, Haau-Sing Li, Chengran Yang, et al. (15 authors)* · 2026-09-14 · arXiv preprint arXiv:2609.14857 · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2609.14857) · [PDF](https://arxiv.org/pdf/2609.14857.pdf) · [Page](https://reacher-z.github.io/citation/papers/wu2026modularrsi.html)  
  Presents ModularRSI, a benchmark-disjoint contrastive framework that decomposes an agent harness into five functional modules, evolves each independently on 2,000 external tasks, and integrates them for generalizable cross-model gains.

- **[xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems](https://reacher-z.github.io/citation/papers/peng2026xdailybench.html)** (`peng2026xdailybench`)  
  *Yongchang Peng, Qingshui Gu, Liya Zhu, Ge Zhang, Duo Wang, et al. (34 authors)* · 2026-09-07 · arXiv preprint arXiv:2609.07784 · [Agent Benchmarks](topics/agent-benchmarks.md)  
  [arXiv](https://arxiv.org/abs/2609.07784) · [PDF](https://arxiv.org/pdf/2609.07784.pdf) · [Page](https://reacher-z.github.io/citation/papers/peng2026xdailybench.html)  
  Introduces xDailyBench, a 248-task benchmark across 51 real-life consultation scenarios graded with binary rubrics that exposes implicit-requirement inference as a persistent bottleneck for frontier LLMs.

- **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://reacher-z.github.io/citation/papers/wu2026harnessdev.html)** (`wu2026harnessdev`)  
  *Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Xinping Lei, Qingshui Gu, et al. (19 authors)* · 2026-09-01 · arXiv preprint arXiv:2609.01437 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://reacher-z.github.io/citation/papers/wu2026harnessdev.html)  
  Introduces HarnessDev, a benchmark shifting evaluation from task outputs to runnable infrastructure by testing whether LLMs can create and iteratively evolve agent harnesses across four domains and 2,207 downstream instances.

- **[Dr. Claw: An AI Scientist Workspace for Vibe Research](https://reacher-z.github.io/citation/papers/song2026dr.html)** (`song2026dr`)  
  *Dingjie Song, Hanrong Zhang, Dawei Liu, Yixin Liu, Zongxia Li, et al. (13 authors)* · 2026-08-31 · EMNLP 2026 (System Demonstrations) · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [Code](https://github.com/OpenLAIR/dr-claw) · [Page](https://reacher-z.github.io/citation/papers/song2026dr.html)  
  Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research.

- **[Aspire: Can Models Self-Evolve from Vague Goals?](https://reacher-z.github.io/citation/papers/wu2026aspire.html)** (`wu2026aspire`)  
  *Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Yuxuan Zhang, Xinping Lei, et al. (21 authors)* · 2026-08-31 · arXiv preprint arXiv:2608.31111 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2608.31111) · [PDF](https://arxiv.org/pdf/2608.31111.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://reacher-z.github.io/citation/papers/wu2026aspire.html)  
  Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items across six natural-language capability goals testing whether models can self-evolve weights and harnesses from vague goals alone.

- **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://reacher-z.github.io/citation/papers/shi2026s3gym.html)** (`shi2026s3gym`)  
  *Jiajun Shi, Siyuan Tao, Yuhao Wu, Zexuan Wang, Jingyuan Zhang, et al. (21 authors)* · 2026-08-31 · arXiv preprint arXiv:2608.31100 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2608.31100) · [PDF](https://arxiv.org/pdf/2608.31100.pdf) · [Page](https://reacher-z.github.io/citation/papers/shi2026s3gym.html)  
  Introduces S3Gym, an interactive benchmark across seven text-based games with executable verifiers diagnosing how effectively LLMs convert self-testing and self-judging into held-out self-improvement via ICL, memory, or training.

- **[WebWorld: The Browser as a World Model for Self-Improving Web Code](https://reacher-z.github.io/citation/papers/wu2026webworld.html)** (`wu2026webworld`)  
  *Jiajun Wu, Jian Yang, Yaxin Du, Wei Zhang, Haowen Wang, et al. (10 authors)* · 2026-08-31 · EMNLP 2026 · [GUI & Web Agents](topics/gui-web-agents.md) · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [Page](https://reacher-z.github.io/citation/papers/wu2026webworld.html)  
  Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision.

- **[VGI-Bench: Probing Visual Intelligence in Video Generation Models](https://reacher-z.github.io/citation/papers/he2026vgi.html)** (`he2026vgi`)  
  *Xuan He, Cong Wei, Yuhao Cheng, Linrui Ma, Yuxuan Zhang, et al. (23 authors)* · 2026-08-20 · EMNLP 2026 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [Project](https://hexuan21.github.io/VGI-Bench/) · [Page](https://reacher-z.github.io/citation/papers/he2026vgi.html)  
  Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models.

- **[StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows](https://reacher-z.github.io/citation/papers/zhu2026startupbench.html)** (`zhu2026startupbench`)  
  *Liya Zhu, Xin Ma, Tao Liu, Haodong Wang, Ge Zhang, et al. (38 authors)* · 2026-08-18 · arXiv preprint arXiv:2608.17800 · [Agent Benchmarks](topics/agent-benchmarks.md)  
  [arXiv](https://arxiv.org/abs/2608.17800) · [PDF](https://arxiv.org/pdf/2608.17800.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhu2026startupbench.html)  
  Introduces StartupBench, an end-to-end general-purpose agent benchmark grounded in market-validated AI startup product workflows and fine-grained deliverable rubrics, where even top models complete only about 30% of tasks.

- **[MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning](https://reacher-z.github.io/citation/papers/fan2026medclaw.html)** (`fan2026medclaw`)  
  *Yingying Fan, Penghui Du, Leyan Zhu, Runze He, Zimeng Wu, et al. (13 authors)* · 2026-08-14 · arXiv preprint arXiv:2608.14015 · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [Project](https://fyycs.github.io/medclaw/) · [Page](https://reacher-z.github.io/citation/papers/fan2026medclaw.html)  
  Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions.

- **[Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework](https://reacher-z.github.io/citation/papers/fang2026distributional.html)** (`fang2026distributional`)  
  *Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, et al. (11 authors)* · 2026-07-17 · arXiv preprint arXiv:2607.15933 · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2607.15933) · [PDF](https://arxiv.org/pdf/2607.15933.pdf) · [Page](https://reacher-z.github.io/citation/papers/fang2026distributional.html)  
  Presents a unified theoretical and empirical distributional matching framework for vector quantization using closed-form Wasserstein and nonparametric MMD objectives to mitigate training instability and codebook collapse in visual tokenization.

- **[Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](https://reacher-z.github.io/citation/papers/wang2026function.html)** (`wang2026function`)  
  *Yubo Wang, Jiarong Liang, Yuxuan Zhang, Xuye Liu, Cong Wei, et al. (8 authors)* · 2026-07-14 · arXiv preprint arXiv:2607.12463 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [Page](https://reacher-z.github.io/citation/papers/wang2026function.html)  
  Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion.

- **[RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations](https://reacher-z.github.io/citation/papers/zhangrewardharness.html)** (`zhangrewardharness`)  
  *Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Huaisong Zhang, et al. (13 authors)* · 2026-07-08 · COLM 2026 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Project](https://rewardharness.com/) · [Page](https://reacher-z.github.io/citation/papers/zhangrewardharness.html)  
  Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations.

- **[LP-SFT: Local-Preserving Supervised Fine-Tuning via Multimodal Entropy Structure](https://reacher-z.github.io/citation/papers/wang2026lp.html)** (`wang2026lp`)  
  *Yueyang Wang, Baolong Bi, Shuo Lu, Jingyuan Zhang, Jiajun Shi, et al. (6 authors)* · 2026-07-06 · arXiv preprint arXiv:2607.04733 · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2607.04733) · [PDF](https://arxiv.org/pdf/2607.04733.pdf) · [Page](https://reacher-z.github.io/citation/papers/wang2026lp.html)  
  Proposes LP-SFT, a local-preserving supervised fine-tuning objective applying a locally normalized KL loss over non-label top-K candidates to keep plausible base-endorsed alternatives alive while improving both pass@1 and pass@k.

- **[Learning from the Self-future: On-policy Self-distillation for dLLMs](https://reacher-z.github.io/citation/papers/luo2026learning.html)** (`luo2026learning`)  
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, et al. (7 authors)* · 2026-06-16 · NeurIPS 2026 · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2606.18195) · [PDF](https://arxiv.org/pdf/2606.18195.pdf) · [Code](https://github.com/xingzhejun/d-OPSD) · [Page](https://reacher-z.github.io/citation/papers/luo2026learning.html)  
  Introduces d-OPSD, an on-policy self-distillation framework for diffusion LLMs using self-generated answer suffix conditioning and step-level denoising supervision that outperforms RLVR and SFT with roughly 10% of the optimization steps.

- **[CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring](https://reacher-z.github.io/citation/papers/lu2026comprank.html)** (`lu2026comprank`)  
  *Xuan Lu, Haohang Huang, Yingqi Fan, Junlong Tong, Yuxuan Zhang, et al. (8 authors)* · 2026-06-10 · arXiv preprint arXiv:2606.11700 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2606.11700) · [PDF](https://arxiv.org/pdf/2606.11700.pdf) · [Page](https://reacher-z.github.io/citation/papers/lu2026comprank.html)  
  Proposes CompRank, a token-efficient LLM reranking framework combining decoupled document states, segment-wise token compression, and decoding-free scoring to achieve 4.9x-9.5x speedup while retaining only 10.2% of document tokens.

- **[Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields](https://reacher-z.github.io/citation/papers/zhu2026workflow.html)** (`zhu2026workflow`)  
  *Liya Zhu, Jingzhe Ding, Jian Zhang, Jianbo Xue, Shihao Liang, et al. (66 authors)* · 2026-06-09 · arXiv preprint arXiv:2606.11042 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)  
  [arXiv](https://arxiv.org/abs/2606.11042) · [PDF](https://arxiv.org/pdf/2606.11042.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhu2026workflow.html)  
  Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks in specialized professional software environments, revealing that even the strongest models only slightly exceed 30% end-to-end success.

- **[OpenSkill: Open-World Self-Evolution for LLM Agents](https://reacher-z.github.io/citation/papers/yan2026openskill.html)** (`yan2026openskill`)  
  *Zhiling Yan, Dingjie Song, Hanrong Zhang, Wei Liang, Yuxuan Zhang, et al. (11 authors)* · 2026-06-04 · EMNLP 2026 · [Self-Evolving Agents](topics/self-evolving-agents.md)  
  [arXiv](https://arxiv.org/abs/2606.06741) · [PDF](https://arxiv.org/pdf/2606.06741.pdf) · [Code](https://github.com/OpenLAIR/OpenSkill) · [Page](https://reacher-z.github.io/citation/papers/yan2026openskill.html)  
  Presents OpenSkill, an open-world self-evolution framework that extracts grounded knowledge and verification anchors from docs, repos, and the web to synthesize and refine transferable agent skills without target-task supervision.

- **[Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback](https://reacher-z.github.io/citation/papers/zhang2026and.html)** (`zhang2026and`)  
  *Huaisong Zhang, Hao Yu, Yuxuan Zhang, Jiahe Wang, Xinrui Chen, et al. (10 authors)* · 2026-06-04 · NeurIPS 2026 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2606.06113) · [PDF](https://arxiv.org/pdf/2606.06113.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhang2026and.html)  
  Proposes Structured Defect Grounding (SDG), casting text-to-image defect diagnosis as structured (location, type, reason, importance) set prediction with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment.

- **[MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection](https://reacher-z.github.io/citation/papers/wang2026mira.html)** (`wang2026mira`)  
  *Haowen Wang, Yaxin Du, Jian Yang, Jiajun Wu, Shukai Liu, et al. (12 authors)* · 2026-05-28 · arXiv preprint arXiv:2605.30288 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2605.30288) · [PDF](https://arxiv.org/pdf/2605.30288.pdf) · [Page](https://reacher-z.github.io/citation/papers/wang2026mira.html)  
  Proposes MIRA, a source-aware mid-training data-selection framework that discovers per-source rubrics and distills them into scalable student scorers, matching full-corpus code benchmark performance with half the training tokens.

- **[RewardHarness: Self-Evolving Agentic Post-Training](https://reacher-z.github.io/citation/papers/zhang2026rewardharness.html)** (`zhang2026rewardharness`)  
  *Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Junwen Miao, et al. (14 authors)* · 2026-05-09 · arXiv preprint arXiv:2605.08703 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [Project](https://rewardharness.com) · [Page](https://reacher-z.github.io/citation/papers/zhang2026rewardharness.html)  
  Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing.

- **[ClawBench: Can AI Agents Complete Everyday Online Tasks?](https://reacher-z.github.io/citation/papers/zhang2026clawbench.html)** (`zhang2026clawbench`)  
  *Yuxuan Zhang, Yubo Wang, Yipeng Zhu, Penghui Du, Junwen Miao, et al. (28 authors)* · 2026-04-09 · Findings of EMNLP 2026 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)  
  [arXiv](https://arxiv.org/abs/2604.08523) · [PDF](https://arxiv.org/pdf/2604.08523.pdf) · [Project](https://claw-bench.com) · [Page](https://reacher-z.github.io/citation/papers/zhang2026clawbench.html)  
  Introduces ClawBench, an evaluation framework of 153 everyday online tasks across 144 live production platforms with a safe submission-interception layer, showing frontier AI agents still complete only a small fraction of tasks.

- **[Watch Before You Answer: Learning from Visually Grounded Post-Training](https://reacher-z.github.io/citation/papers/zhang2026watch.html)** (`zhang2026watch`)  
  *Yuxuan Zhang, EunJeong Hwang, Huaisong Zhang, Penghui Du, Yiming Jia, et al. (11 authors)* · 2026-04-06 · arXiv preprint arXiv:2604.05117 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [Project](http://vidground.etuagi.com) · [Page](https://reacher-z.github.io/citation/papers/zhang2026watch.html)  
  Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data.

### 2025 (9 papers)

- **[Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports](https://reacher-z.github.io/citation/papers/yao2025dr.html)** (`yao2025dr`)  
  *Yang Yao, Yixu Wang, Yuxuan Zhang, Yi Lu, Tianle Gu, et al. (12 authors)* · 2025-10-02 · arXiv preprint arXiv:2510.02190 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Scientific & Academic AI](topics/scientific-academic-ai.md)  
  [arXiv](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [Page](https://reacher-z.github.io/citation/papers/yao2025dr.html)  
  Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness.

- **[VideoScore2: Think before You Score in Generative Video Evaluation](https://reacher-z.github.io/citation/papers/he2025videoscore2.html)** (`he2025videoscore2`)  
  *Xuan He, Dongfu Jiang, Ping Nie, Minghao Liu, Zhengxuan Jiang, et al. (24 authors)* · 2025-09-26 · TMLR 2026 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2509.22799) · [PDF](https://arxiv.org/pdf/2509.22799.pdf) · [Project](https://tiger-ai-lab.github.io/VideoScore2/) · [Page](https://reacher-z.github.io/citation/papers/he2025videoscore2.html)  
  Presents VideoScore2, a multi-dimensional interpretable video evaluator trained via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score visual quality, text alignment, and physical consistency with chain-of-thought rationales.

- **[IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement](https://reacher-z.github.io/citation/papers/shen2025intentionreasoner.html)** (`shen2025intentionreasoner`)  
  *Yuanzhe Shen, Zisu Huang, Zhengkang Guo, Yide Liu, Guanxu Chen, et al. (8 authors)* · 2025-08-27 · arXiv preprint arXiv:2508.20151 · [Post-Training & Reasoning](topics/post-training-reasoning.md)  
  [arXiv](https://arxiv.org/abs/2508.20151) · [PDF](https://arxiv.org/pdf/2508.20151.pdf) · [Page](https://reacher-z.github.io/citation/papers/shen2025intentionreasoner.html)  
  Introduces IntentionReasoner, a dedicated LLM safeguard model trained via SFT and multi-reward RL on 163K annotated queries for intent reasoning, safety classification, and selective query rewriting to boost safety while reducing over-refusal.

- **[Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study](https://reacher-z.github.io/citation/papers/fang2025enhancing.html)** (`fang2025enhancing`)  
  *Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, et al. (11 authors)* · 2025-06-18 · arXiv preprint arXiv:2506.15078 · [Multimodal Video & Image](topics/multimodal-video-image.md)  
  [arXiv](https://arxiv.org/abs/2506.15078) · [PDF](https://arxiv.org/pdf/2506.15078.pdf) · [Page](https://reacher-z.github.io/citation/papers/fang2025enhancing.html)  
  Demonstrates theoretically and empirically that aligning feature and code vector distributions with Wasserstein distance mitigates training instability and codebook collapse in vector quantization, achieving near-100% utilization.

- **[WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions](https://reacher-z.github.io/citation/papers/wang2025wikigap.html)** (`wang2025wikigap`)  
  *Zining Wang, Yuxuan Zhang, Dongwook Yoon, Nicholas Vincent, Farhan Samir, et al. (6 authors)* · 2025-05-30 · arXiv preprint arXiv:2505.24195 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2505.24195) · [PDF](https://arxiv.org/pdf/2505.24195.pdf) · [Page](https://reacher-z.github.io/citation/papers/wang2025wikigap.html)  
  Presents WikiGap, a user-centered interface surfacing complementary facts from French, Russian, and Chinese Wikipedia inside English Wikipedia, improving fact-finding accuracy, speed, and usability in a mixed-methods study.

- **[StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs](https://reacher-z.github.io/citation/papers/yang2025structeval.html)** (`yang2025structeval`)  
  *Jialin Yang, Dongfu Jiang, Lipeng He, Sherman Siu, Yuxuan Zhang, et al. (20 authors)* · 2025-05-26 · TMLR 2026 · [Agent Benchmarks](topics/agent-benchmarks.md)  
  [arXiv](https://arxiv.org/abs/2505.20139) · [PDF](https://arxiv.org/pdf/2505.20139.pdf) · [Page](https://reacher-z.github.io/citation/papers/yang2025structeval.html)  
  Introduces StructEval, a benchmark spanning 18 non-renderable and renderable structured formats across 44 generation and conversion task types with fidelity metrics exposing persistent gaps in structured output generation.

- **[PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI](https://reacher-z.github.io/citation/papers/he2025plaicraft.html)** (`he2025plaicraft`)  
  *Yingchen He, Christian D. Weilbach, Martyna E. Wojciechowska, Yiyuan Sun, Jason Yoo, et al. (10 authors)* · 2025-05-19 · arXiv preprint arXiv:2505.12707 · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [Page](https://reacher-z.github.io/citation/papers/he2025plaicraft.html)  
  Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite.

- **[Retri3D: 3D Neural Graphics Representation Retrieval](https://reacher-z.github.io/citation/papers/guan2025retri3d.html)** (`guan2025retri3d`)  
  *Yushi Guan, Daniel Kwan, Jean Sebastien Dandurand, Xi Yan, Ruofan Liang, et al. (10 authors)* · 2025-05-01 · ICLR 2025 (Spotlight) · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) · [PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf) · [Page](https://reacher-z.github.io/citation/papers/guan2025retri3d.html)  
  Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis and a Smart Camera Movement Module to extract clean multi-view embeddings.

- **[ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations](https://reacher-z.github.io/citation/papers/wang2025scholarcopilot.html)** (`wang2025scholarcopilot`)  
  *Yubo Wang, Xueguang Ma, Ping Nie, Huaye Zeng, Zhiheng Lyu, et al. (10 authors)* · 2025-04-01 · COLM 2025 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2504.00824) · [PDF](https://arxiv.org/pdf/2504.00824.pdf) · [Page](https://reacher-z.github.io/citation/papers/wang2025scholarcopilot.html)  
  Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on 500K arXiv papers that dynamically triggers reference lookup via a [RET] token and jointly optimizes coherent generation with accurate citations.

### 2024 (1 paper)

- **[Edge-enhanced dilated residual attention network for multimodal medical image fusion](https://reacher-z.github.io/citation/papers/zhou2024edge.html)** (`zhou2024edge`)  
  *Meng Zhou, Yuxuan Zhang, Xiaolan Xu, Jiayi Wang, Farzad Khalvati* · 2024-12-03 · IEEE BIBM 2024 · [Medical, 3D & Vision](topics/vision-medical-3d.md)  
  [arXiv](https://arxiv.org/abs/2411.11799) · [PDF](https://arxiv.org/pdf/2411.11799.pdf) · [Code](https://github.com/simonZhou86/en_dran) · [Page](https://reacher-z.github.io/citation/papers/zhou2024edge.html)  
  Proposes an edge-enhanced Dilated Residual Attention Network with a gradient operator and parameter-free softmax weighted nuclear-norm fusion strategy for fast multimodal medical image fusion evaluated on brain tumor classification.

### 2022 (1 paper)

- **[An Attention-based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion](https://reacher-z.github.io/citation/papers/zhou2022attention.html)** (`zhou2022attention`)  
  *Meng Zhou, Xiaolan Xu, Yuxuan Zhang* · 2022-12-09 · arXiv preprint arXiv:2212.04661 · [Medical, 3D & Vision](topics/vision-medical-3d.md)  
  [arXiv](https://arxiv.org/abs/2212.04661) · [PDF](https://arxiv.org/pdf/2212.04661.pdf) · [Page](https://reacher-z.github.io/citation/papers/zhou2022attention.html)  
  Introduces a Dilated Residual Attention Network for multi-scale deep semantic feature extraction paired with a softmax and matrix nuclear-norm weighted fusion strategy for multimodal medical image fusion.

### 2021 (1 paper)

- **[Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba](https://reacher-z.github.io/citation/papers/chen2021celebhair.html)** (`chen2021celebhair`)  
  *Yutao Chen, Yuxuan Zhang, Zhongrui Huang, Zhenyao Luo, Jinpeng Chen* · 2021-08-07 · KSEM 2021 (Springer LNCS) · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)  
  [arXiv](https://arxiv.org/abs/2104.06885) · [PDF](https://arxiv.org/pdf/2104.06885.pdf) · [Page](https://reacher-z.github.io/citation/papers/chen2021celebhair.html)  
  Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation dataset enriched with facial landmark features and deep CNN face-shape and hairstyle classifications.

---

## Disambiguation Notes for Look-Alike Titles

Several closely related papers share title prefixes. Always verify the exact BibTeX citekey before citing:

- **`RewardHarness`:** [`zhang2026rewardharness`](https://reacher-z.github.io/citation/papers/zhang2026rewardharness.html) (*RewardHarness: Self-Evolving Agentic Post-Training*, `arXiv:2605.08703`, 2026) vs. [`zhangrewardharness`](https://reacher-z.github.io/citation/papers/zhangrewardharness.html) (*RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations*, Third Conference on Language Modeling).
- **Distributional Matching for Vector Quantization:** [`fang2026distributional`](https://reacher-z.github.io/citation/papers/fang2026distributional.html) (*A Unified Theoretical and Empirical Framework*, `arXiv:2607.15933`, 2026) vs. [`fang2025enhancing`](https://reacher-z.github.io/citation/papers/fang2025enhancing.html) (*Enhancing Vector Quantization with Distributional Matching*, `arXiv:2506.15078`, 2025).
- **`Dr.*` Series:** [`song2026dr`](https://reacher-z.github.io/citation/papers/song2026dr.html) (*Dr. Claw: An AI Scientist Workspace for Vibe Research*, `arXiv:2609.00365`, 2026) vs. [`yao2025dr`](https://reacher-z.github.io/citation/papers/yao2025dr.html) (*Dr. Bench: A Multidimensional Evaluation for Deep Research Agents*, `arXiv:2510.02190`, 2025).

---

## Machine-Readable Endpoints & Formats

| Format | Repository Path | Live / Raw Endpoint | Description |
|---|---|---|---|
| BibTeX (Original) | [`CITEME.bib`](CITEME.bib) | `https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib` | Verbatim source-of-truth BibTeX (50 entries) |
| BibTeX (Enriched) | [`data/cleaned.bib`](data/cleaned.bib) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/cleaned.bib` | Enriched BibTeX with full authors, eprint, primaryClass, DOI, URL |
| Canonical JSON | [`data/papers.json`](data/papers.json) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.json` | Full structured catalog with topic index and aggregate statistics |
| Static JSON API | `docs/api/v1/papers.json` | `https://reacher-z.github.io/citation/api/v1/papers.json` | CORS-friendly static API served on GitHub Pages |
| JSON Lines | [`data/papers.jsonl`](data/papers.jsonl) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.jsonl` | One paper JSON object per line for streaming & LLM pipelines |
| UTF-8 CSV | [`data/papers.csv`](data/papers.csv) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.csv` | Flat tabular export for Pandas, R, and spreadsheet analysis |
| SQLite + FTS5 | [`data/papers.sqlite`](data/papers.sqlite) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.sqlite` | Relational schema (`papers`, `topics`, `paper_topics`) + `papers_fts` FTS5 index |
| `llms.txt` | [`llms.txt`](llms.txt) | `https://reacher-z.github.io/citation/llms.txt` | llmstxt.org compliant discovery manifest |
| `llms-full.txt` | [`llms-full.txt`](llms-full.txt) | `https://reacher-z.github.io/citation/llms-full.txt` | Complete zero-truncation Markdown corpus (all 50 papers) |
| Topic Guides | [`topics/`](topics/) | `https://reacher-z.github.io/citation/topics/` | 8 annotated topic bibliographies with tables & BibTeX |

---

## Citation & Reproducibility

### How to Cite

- **Individual papers:** Copy the exact BibTeX entry from [`CITEME.bib`](CITEME.bib) (verbatim source of truth) or [`data/cleaned.bib`](data/cleaned.bib) (enriched metadata).
- **This citation catalog & dataset:** Machine-readable metadata is provided in [`CITATION.cff`](CITATION.cff) (supported natively by GitHub's *Cite this repository* button).

### Deterministic Zero-Dependency Build

All derived files are generated deterministically from `CITEME.bib` using Python 3 standard library only (zero `pip` dependencies):

```bash
python3 scripts/build_all.py
```

### Licensing

- **Code, build scripts, and MCP server:** MIT License ([`LICENSE`](LICENSE)).
- **Bibliographic metadata, datasets (`data/`, `CITEME.bib`), and documentation (`llms.txt`, `llms-full.txt`, `topics/`):** Openly licensed for citation indexing, academic discovery, RAG pipelines, and dataset reuse (see [`LICENSE`](LICENSE)).
