# Yuxuan Zhang · AI research bibliography

[中文使用指南](README.zh-CN.md)

[**Download CITEME.bib**](https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib) · [Search 51 papers](https://yuxuan.world/citation/) · [Hugging Face](https://huggingface.co/datasets/AgPerry/agentic-ai-citations) · [Agent index](llms.txt) · [Offline tools](https://github.com/reacher-z/citation/releases/latest)

[Yuxuan Zhang, Frontier Lab Research Scientist](https://yuxuan.world) curates this collection of 51 papers (2021–2026). It includes work by collaborators. Check each paper’s author list before citing it.

Use [`CITEME.bib`](CITEME.bib) for the original entries. The [enriched bibliography](data/cleaned.bib) keeps the same keys and adds full author lists, publication details and identifiers from the linked records. Download [CSL-JSON](https://yuxuan.world/citation/exports/papers.csl.json), [RIS](https://yuxuan.world/citation/exports/papers.ris) or [Parquet](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/resolve/main/data/train.parquet) for other tools.

Code is [MIT](LICENSE) and catalog metadata is [CC0](LICENSE-DATA). See [CITATION.cff](CITATION.cff) to cite the dataset.

**Previous dataset edition** · Yuxuan Zhang (2026). *agentic-ai-citations*. Hugging Face. [DOI 10.57967/hf/12847](https://doi.org/10.57967/hf/12847) · [Archived revision 602eb9a](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/tree/602eb9a606b7a42a2923718038871436e4b14f54). Use the paper’s own citation when referring to a specific study.

## Search, connect or download

- [Search by title, author, DOI or arXiv ID](https://huggingface.co/spaces/AgPerry/citation-mcp). Connect a read-only MCP client to `https://agperry-citation-mcp.hf.space/mcp` for `search` and `fetch`. [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.reacher-z%2Fcitation/versions/latest) · [Client settings](hf_mcp/README.md)
- [Download a research archive](https://yuxuan.world/citation/citation-ro-crate.zip) with the original citations, data tables and checksums. [Data Package](datapackage.json) · [OpenAPI](https://yuxuan.world/citation/openapi.json) · [RDF Turtle](https://yuxuan.world/citation/exports/papers.ttl)
- Browse [MLCommons Croissant metadata](https://huggingface.co/api/datasets/AgPerry/agentic-ai-citations/croissant) or [the Agent Skill](https://www.skills.sh/reacher-z/citation/yuxuan-citations).

Use the original file with Typst, Quarto or Pandoc. For styles that require a year, the enriched file supplies the conference year for `zhangrewardharness`. The two RewardHarness entries represent different versions of one project.

```sh
curl -fL https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib -o CITEME.bib
pandoc manuscript.md --citeproc --bibliography=CITEME.bib -o manuscript.html
```

To use the local server in Gemini CLI, first review the [extension manifest](gemini-extension.json). The extension runs Python locally and uses bundled data.

```sh
gemini extensions install https://github.com/reacher-z/citation --ref=main
gemini mcp list
```

---

## Research Overview & Intellectual Themes

Modern artificial intelligence research is shifting from single-turn language generation toward autonomous, tool-using agents that perceive rich environments, sustain multi-step state, verify their own outputs, and improve over time. This publication catalog brings together **51 papers spanning 2021–2026** across five tightly interconnected research pillars:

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
| **Complete Single-File Digest (`llms-full.txt`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/llms-full.txt` | Single-shot RAG ingestion (all 51 abstracts + BibTeX) |
| **Canonical BibTeX (`CITEME.bib`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib` | Verbatim LaTeX citation source of truth |
| **Enriched BibTeX (`data/cleaned.bib`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/cleaned.bib` | Full author rosters + arXiv eprint/DOI/URL fields |
| **Static JSON API (`api/v1/papers.json`)** | `https://yuxuan.world/citation/api/v1/papers.json` | Web clients, browsers, and HTTP tooling |
| **Structured JSONL (`data/papers.jsonl`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.jsonl` | Python / `jq` / DuckDB / Hugging Face pipelines |
| **SQLite FTS5 Database (`data/papers.sqlite`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.sqlite` | Instant local full-text search (BM25 + SQL) |
| **CSV Table (`data/papers.csv`)** | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.csv` | Spreadsheets, Pandas, R, bibliometric analysis |

### Command-Line, Python, MCP Server & Agent Skill

```bash
# 1. Fetch the compact llmstxt.org index or canonical JSON API
curl -sL https://raw.githubusercontent.com/reacher-z/citation/main/llms.txt | head -n 40
curl -sL https://yuxuan.world/citation/api/v1/papers.json | jq '.count, .papers[0].title'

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
- **Hugging Face** · [Dataset and viewer](https://huggingface.co/datasets/AgPerry/agentic-ai-citations) · [Static mirror](https://huggingface.co/spaces/AgPerry/agentic-ai-citations-hub) · [Related benchmarks](https://huggingface.co/collections/AgPerry/agentic-ai-and-multimodal-research-citations-6b2fb1777e784c03580e57f4) · [Exporter](hf_dataset/)
- **Offline MCP bundle** · [Download the latest release](https://github.com/reacher-z/citation/releases/latest/download/yuxuan-citation-hub.mcpb) or [build and verify it locally](ops/mcpb.md). See the [MCP manifest](https://yuxuan.world/citation/server.json).
- **Single paper** · [JSON](https://yuxuan.world/citation/api/v1/papers/zhang2026websitebench.json) · [Markdown](https://yuxuan.world/citation/papers/zhang2026websitebench.md) · [BibTeX](https://yuxuan.world/citation/papers/zhang2026websitebench.bib). Replace `zhang2026websitebench` with any citekey below.

---

## Thematic Annotated Bibliographies

Each thematic guide provides a scholarly overview, comparative summary table, verified abstracts, and ready-to-cite BibTeX blocks.

| Research Theme | Papers | Markdown Guide | Web Page | Scope |
|---|---:|---|---|---|
| **Agent Benchmarks & Real-World Evaluation** | 15 | [`topics/agent-benchmarks.md`](topics/agent-benchmarks.md) | [Browse](https://yuxuan.world/citation/topics/agent-benchmarks.html) | Benchmarks and evaluation frameworks measuring real-world end-to-end agent workflows, structured output fidelity, everyday consultation, deep research reporting, and self-improvement capabilities. |
| **Self-Evolving Agents & Agent Harnesses** | 20 | [`topics/self-evolving-agents.md`](topics/self-evolving-agents.md) | [Browse](https://yuxuan.world/citation/topics/self-evolving-agents.html) | Recursive self-improvement, agent harness engineering and cost theory, tool-space optimization, experience synthesis, early failure prediction, and agentic CLI foundation models. |
| **GUI, Browser & Web Agent Environments** | 5 | [`topics/gui-web-agents.md`](topics/gui-web-agents.md) | [Browse](https://yuxuan.world/citation/topics/gui-web-agents.html) | Executable dockerized website sandboxes, browser-as-world-model self-improvement, website rebuilding via exploration, everyday online workflows, and long-horizon GUI computer-use evaluation. |
| **Post-Training, Reward Modeling & Reasoning** | 18 | [`topics/post-training-reasoning.md`](topics/post-training-reasoning.md) | [Browse](https://yuxuan.world/citation/topics/post-training-reasoning.html) | Self-evolving agentic reward calibration, local-preserving SFT, function-aware coding mid-training, on-policy self-distillation for diffusion LLMs, looped decision models, activation steering, and intent-reasoning safeguards. |
| **Multimodal Video, Image Synthesis & Visual Evaluation** | 13 | [`topics/multimodal-video-image.md`](topics/multimodal-video-image.md) | [Browse](https://yuxuan.world/citation/topics/multimodal-video-image.html) | Long-context multi-reference image synthesis, structured text-to-image defect grounding, generative video evaluation and visual intelligence probing, visually grounded video post-training, and embodied multimodal data. |
| **Retrieval, Embeddings, Agent Memory & Data Curation** | 12 | [`topics/retrieval-memory-data.md`](topics/retrieval-memory-data.md) | [Browse](https://yuxuan.world/citation/topics/retrieval-memory-data.html) | Omni-modal unified embeddings, evolving relational and reasoning memory states for personal agents, token-compressed LLM reranking, mid-training rubric data selection, and cross-lingual knowledge equity. |
| **Scientific AI, Peer Review & Academic Workflows** | 6 | [`topics/scientific-academic-ai.md`](topics/scientific-academic-ai.md) | [Browse](https://yuxuan.world/citation/topics/scientific-academic-ai.html) | Human-in-the-loop AI scientist workspaces, factual verification of human and AI peer reviews, citation-grounded academic writing, deep research evaluation, and epistemic equity across knowledge bases. |
| **Medical Imaging, Surgical Video, 3D Graphics & Visual Representation** | 6 | [`topics/vision-medical-3d.md`](topics/vision-medical-3d.md) | [Browse](https://yuxuan.world/citation/topics/vision-medical-3d.html) | Long-horizon surgical video reasoning harnesses, multimodal medical image fusion architectures, 3D neural graphics representation retrieval, distributional vector quantization theory, and visual datasets. |

---

## Complete Chronological Paper Catalog

All **51 publications** grouped reverse-chronologically by year (2026: 39, 2025: 9, 2024: 1, 2022: 1, 2021: 1). Every title links to its dedicated static page at `https://yuxuan.world/citation/papers/<citekey>.html`.

### 2026 (39 papers)

- **[RSIBench: Can AI Agents Improve Their Own Harnesses?](https://yuxuan.world/citation/papers/zhang2026rsibench.html)** (`zhang2026rsibench`)<br>
  *Yuxuan Zhang, Haoxiang Cao, Weicheng Gu, Weichu Xie, Hao Zhang, et al. (62 authors)* · 2026-12-24 · arXiv preprint arXiv:2612.41450 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2612.41450) · [PDF](https://arxiv.org/pdf/2612.41450.pdf) · [Code](https://github.com/AgentExams/RSIBench) · [Project](https://rsigym.org/) · [Page](https://yuxuan.world/citation/papers/zhang2026rsibench.html)<br>
  Introduces RSIBench, a 100-task benchmark across Terminal, Environment Learning, Software Engineering, and Science evaluating whether coding agents with fixed weights can iteratively revise their own Pi harness and generalize gains to held-out tasks.

- **[WebsiteBench: Can AI Agents Rebuild Websites Through Browser Exploration?](https://yuxuan.world/citation/papers/zhang2026websitebench.html)** (`zhang2026websitebench`)<br>
  *Yuxuan Zhang, Yiwen Xie, Haoxiang Cao, Shaoyong Li, Hao Zhang, et al. (55 authors)* · 2026-12-23 · arXiv preprint arXiv:2612.39766 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2612.39766) · [PDF](https://arxiv.org/pdf/2612.39766.pdf) · [Code](https://github.com/TIGER-AI-Lab/WebsiteBench) · [Project](https://website-bench.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026websitebench.html)<br>
  Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether AI agents can explore a website via a browser and rebuild a functional offline replica without source-code access.

- **[Omni2Vec: From Omni-Modal Language Models to Unified Embeddings](https://yuxuan.world/citation/papers/lu2026omni2vec.html)** (`lu2026omni2vec`)<br>
  *Xuan Lu, Haohang Huang, Qiang Li, Weixiong Lin, Anhao Zhao, et al. (9 authors)* · 2026-12-06 · arXiv preprint arXiv:2612.09747 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2612.09747) · [PDF](https://arxiv.org/pdf/2612.09747.pdf) · [Code](https://github.com/EIT-NLP/Omni2Vec) · [Project](https://lux-1997.github.io/omni2vec/) · [Page](https://yuxuan.world/citation/papers/lu2026omni2vec.html)<br>
  Presents Omni2Vec, an open framework that transforms omni-modal language models into unified any-to-any multimodal embedding models using balanced exposure, source-homogeneous batching, and multi-positive contrastive learning.

- **[LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis](https://yuxuan.world/citation/papers/cao2026longbanana.html)** (`cao2026longbanana`)<br>
  *Haoxiang Cao, Yuxuan Zhang, Penghui Du, Bo Li, Jiajiong Cao, et al. (19 authors)* · 2026-11-04 · NeurIPS 2026 (Evaluations and Datasets Track) · [Agent Benchmarks](topics/agent-benchmarks.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2611.06856) · [PDF](https://arxiv.org/pdf/2611.06856.pdf) · [Code](https://github.com/TIGER-AI-Lab/LongBanana) · [Project](https://long-banana.com/) · [Page](https://yuxuan.world/citation/papers/cao2026longbanana.html)<br>
  Introduces LongBanana, an expert-verified benchmark of 90 tasks and 4,670 atomic checklist items evaluating long-context multi-reference image synthesis, alongside the LongBanana-Gen agent-harness framework.

- **[EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](https://yuxuan.world/citation/papers/zheng2026emoreward.html)** (`zheng2026emoreward`)<br>
  *Mingzhe Zheng, Yue Wu, Jing Tan, Chang Zou, Dengyang Jiang, et al. (22 authors)* · 2026-11-04 · arXiv preprint arXiv:2611.06518 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2611.06518) · [PDF](https://arxiv.org/pdf/2611.06518.pdf) · [Code](https://github.com/Tencent-Hunyuan/EmoReward) · [Project](https://emoreward-project.github.io/) · [Page](https://yuxuan.world/citation/papers/zheng2026emoreward.html)<br>
  Proposes EmoReward, a self-evolving reward calibration mechanism using Reflective Reward Gating and cross-run RewardMemory to adaptively weight heterogeneous emotional cues during reinforcement learning for video generation.

- **[EvoMemState: Evolving Memory State for Personal Agents](https://yuxuan.world/citation/papers/xiang2026evomemstate.html)** (`xiang2026evomemstate`)<br>
  *Zhishang Xiang, Yunbo Tang, Zhongqiao Liu, Junkai Chen, Zerui Chen, et al. (10 authors)* · 2026-11-02 · arXiv preprint arXiv:2611.03743 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2611.03743) · [PDF](https://arxiv.org/pdf/2611.03743.pdf) · [Code](https://github.com/XMUDeepLIT/EvoMemState) · [Page](https://yuxuan.world/citation/papers/xiang2026evomemstate.html)<br>
  Introduces EvoMemState, a state-centric personal-agent memory framework that augments persistent facts with ontology-guided Relational States and RL-evolved Reasoning States to improve retrieval completeness and grounded responses.

- **[WebHarbor: Docking Real Websites for Evolving GUI Agent Environments](https://yuxuan.world/citation/papers/wang2026webharbor.html)** (`wang2026webharbor`)<br>
  *Zhaoyang Wang, Qianhui Wu, Boyu Gou, Demi Wang, Jiacheng Zhang, et al. (57 authors)* · 2026-11-02 · arXiv preprint arXiv:2611.03634 · [GUI & Web Agents](topics/gui-web-agents.md) · [Agent Benchmarks](topics/agent-benchmarks.md)<br>
  [arXiv](https://arxiv.org/abs/2611.03634) · [PDF](https://arxiv.org/pdf/2611.03634.pdf) · [Code](https://github.com/aiming-lab/WebHarbor) · [Project](https://aiming-lab.github.io/WebHarbor/) · [Page](https://yuxuan.world/citation/papers/wang2026webharbor.html)<br>
  Presents WebHarbor, a suite of 153 executable dockerized website environments with 3,518 multi-step and post-authentication tasks built via human-agent collaboration for deterministic GUI agent evaluation and RL training.

- **[ReGE: Stronger Agents through Experience Synthesis](https://yuxuan.world/citation/papers/liang2026rege.html)** (`liang2026rege`)<br>
  *Jiarong Liang, Yubo Wang, Zijie Liu, Yuxuan Zhang, Ping Nie, et al. (6 authors)* · 2026-10-24 · arXiv preprint arXiv:2610.33861 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2610.33861) · [PDF](https://arxiv.org/pdf/2610.33861.pdf) · [Code](https://github.com/TIGER-AI-Lab/ReGE) · [Project](https://tiger-ai-lab.github.io/ReGE/) · [Page](https://yuxuan.world/citation/papers/liang2026rege.html)<br>
  Introduces ReGE, a parameter-free framework whose ReGE-Syn coach synthesizes prior execution records and artifacts into compact, self-contained guidance that improves subsequent agent accuracy while substantially reducing token usage.

- **[IQuest-Q1: Advancing Foundation Capabilities for Agentic CLI Systems](https://yuxuan.world/citation/papers/yang2026iquest.html)** (`yang2026iquest`)<br>
  *A. Jian Yang, An Huang, Bo Dan, Chen Mu, Chengran Yang, et al. (177 authors)* · 2026-10-22 · arXiv preprint arXiv:2610.30949 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2610.30949) · [PDF](https://arxiv.org/pdf/2610.30949.pdf) · [Code](https://github.com/IQuestLab/IQuest-Q1) · [Page](https://yuxuan.world/citation/papers/yang2026iquest.html)<br>
  Presents IQuest-Q1, an open-source 320B-parameter (15B-activated) sparse MoE agentic foundation model built through pre-training, mid-training, multi-scaffold post-training, and model merging for agentic CLI and coding systems.

- **[StopLoss: Teaching Agents to Predict Failure and Stop Early](https://yuxuan.world/citation/papers/liang2026stoploss.html)** (`liang2026stoploss`)<br>
  *Jiarong Liang, Xueguang Ma, Dongfu Jiang, Yuxuan Zhang, Ping Nie, et al. (6 authors)* · 2026-10-18 · arXiv preprint arXiv:2610.25525 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2610.25525) · [PDF](https://arxiv.org/pdf/2610.25525.pdf) · [Code](https://github.com/TIGER-AI-Lab/StopLoss) · [Project](https://tiger-ai-lab.github.io/StopLoss/) · [Page](https://yuxuan.world/citation/papers/liang2026stoploss.html)<br>
  Introduces StopLoss, a lightweight outcome-supervised external monitor that scores recent tool-step windows in a single forward pass to abort failing coding-agent runs early and substantially reduce cost per retained solve.

- **[PremiseCheck: Efficient Fact-Checking of Human and AI Peer Reviews](https://yuxuan.world/citation/papers/song2026premisecheck.html)** (`song2026premisecheck`)<br>
  *Dingjie Song, Zhiling Yan, Ziqian Zhang, Yuxuan Zhang, Lichao Sun* · 2026-10-15 · arXiv preprint arXiv:2610.21046 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Agent Benchmarks](topics/agent-benchmarks.md)<br>
  [arXiv](https://arxiv.org/abs/2610.21046) · [PDF](https://arxiv.org/pdf/2610.21046.pdf) · [Code](https://github.com/OpenLAIR/PremiseCheck) · [Project](https://openlair.github.io/premisecheck/) · [Page](https://yuxuan.world/citation/papers/song2026premisecheck.html)<br>
  Introduces the ReviewFact benchmark and PremiseCheck framework, which rewrites human or AI peer-review comments into explicit premises checked by a lightweight decision model to match frontier LLM accuracy at much lower cost and latency.

- **[LEV: Thinking Fast and Deep with Looped Decision Models](https://yuxuan.world/citation/papers/song2026lev.html)** (`song2026lev`)<br>
  *Dingjie Song, Zhiling Yan, Yuxuan Zhang, Lichao Sun* · 2026-10-14 · arXiv preprint arXiv:2610.20951 · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2610.20951) · [PDF](https://arxiv.org/pdf/2610.20951.pdf) · [Code](https://github.com/OpenLAIR/lev) · [Project](https://openlair.github.io/lev/) · [Page](https://yuxuan.world/citation/papers/song2026lev.html)<br>
  Presents LEV, a looped decision model that thinks deeper by rerunning its layers without decoding tokens and uses an on-demand stopper to raise accuracy on hard questions while preserving sub-50 ms latency.

- **[Harnessing LLMs as Agents: What Does It Cost?](https://yuxuan.world/citation/papers/zhao2026harnessing.html)** (`zhao2026harnessing`)<br>
  *Zelin Zhao, Xinyu Guo, Jingyuan Zhang, Yuxuan Zhang, Yongxin Chen* · 2026-10-01 · arXiv preprint arXiv:2610.02488 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2610.02488) · [PDF](https://arxiv.org/pdf/2610.02488.pdf) · [Page](https://yuxuan.world/citation/papers/zhao2026harnessing.html)<br>
  Introduces the Language Model Agent Machine (LAM), a resource-bounded abstraction establishing tight communication, memory-access, recomputation, and optimal verification-checkpointing bounds for LLM agent harnesses.

- **[Persona Dosing: Calibrated Activation Steering for Graded Trait Control](https://yuxuan.world/citation/papers/jin2026persona.html)** (`jin2026persona`)<br>
  *Zehao Jin, Junran Wang, Ruixuan Deng, Jiahao Chen, Jingyuan Zhang, et al. (7 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.36388 · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2609.36388) · [PDF](https://arxiv.org/pdf/2609.36388.pdf) · [Page](https://yuxuan.world/citation/papers/jin2026persona.html)<br>
  Studies graded persona dosing and introduces PersonaDose, a description-conditioned activation-steering controller calibrated against measured trait expression to hit targeted persona intensities while preserving coherence.

- **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](https://yuxuan.world/citation/papers/du2026rsi.html)** (`du2026rsi`)<br>
  *Yaxin Du, Xiyuan Yang, Zhifan Zhou, Yujie Ge, Cheng Wang, et al. (13 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.35561 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Scientific & Academic AI](topics/scientific-academic-ai.md)<br>
  [arXiv](https://arxiv.org/abs/2609.35561) · [PDF](https://arxiv.org/pdf/2609.35561.pdf) · [Code](https://github.com/DorothyDUUU/RSI-Master) · [Page](https://yuxuan.world/citation/papers/du2026rsi.html)<br>
  Introduces RSI-Master, a recursive self-improvement framework combining a regularized Experiment OS with Reviewer-Guided Research Orchestration over a research DAG to prevent hacking and strategy lock-in during autonomous post-training.

- **[Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization](https://yuxuan.world/citation/papers/zhang2026self.html)** (`zhang2026self`)<br>
  *Xuanqi Zhang, Ruinan Jin, Running Yang, Yuxuan Zhang, Minghui Chen, et al. (7 authors)* · 2026-09-28 · arXiv preprint arXiv:2609.34151 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2609.34151) · [PDF](https://arxiv.org/pdf/2609.34151.pdf) · [Page](https://yuxuan.world/citation/papers/zhang2026self.html)<br>
  Proposes LOTS (Likelihood-Only Tool Scoring), a parameter-free tool-space evolution method estimating each tool's contribution from counterfactual answer-likelihood changes to maintain persistent, transferable task-specific tool spaces.

- **[ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](https://yuxuan.world/citation/papers/wu2026modularrsi.html)** (`wu2026modularrsi`)<br>
  *Siwei Wu, Jincheng Ren, Yizhi Li, Haau-Sing Li, Chengran Yang, et al. (15 authors)* · 2026-09-14 · arXiv preprint arXiv:2609.14857 · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2609.14857) · [PDF](https://arxiv.org/pdf/2609.14857.pdf) · [Code](https://github.com/IQuestLab/ModularRSI) · [Page](https://yuxuan.world/citation/papers/wu2026modularrsi.html)<br>
  Presents ModularRSI, a benchmark-disjoint contrastive framework that decomposes an agent harness into five functional modules, evolves each independently on 2,000 external tasks, and integrates them for generalizable cross-model gains.

- **[xDailyBench: Benchmarking LLMs on Professional Consultation for Real-Life Problems](https://yuxuan.world/citation/papers/peng2026xdailybench.html)** (`peng2026xdailybench`)<br>
  *Yongchang Peng, Qingshui Gu, Liya Zhu, Ge Zhang, Duo Wang, et al. (34 authors)* · 2026-09-07 · arXiv preprint arXiv:2609.07784 · [Agent Benchmarks](topics/agent-benchmarks.md)<br>
  [arXiv](https://arxiv.org/abs/2609.07784) · [PDF](https://arxiv.org/pdf/2609.07784.pdf) · [Project](https://susan0803.github.io/xdaily/) · [Page](https://yuxuan.world/citation/papers/peng2026xdailybench.html)<br>
  Introduces xDailyBench, a 248-task benchmark across 51 real-life consultation scenarios graded with binary rubrics that exposes implicit-requirement inference as a persistent bottleneck for frontier LLMs.

- **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://yuxuan.world/citation/papers/wu2026harnessdev.html)** (`wu2026harnessdev`)<br>
  *Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Xinping Lei, Qingshui Gu, et al. (19 authors)* · 2026-09-01 · arXiv preprint arXiv:2609.01437 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2609.01437) · [PDF](https://arxiv.org/pdf/2609.01437.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026harnessdev.html)<br>
  Introduces HarnessDev, a benchmark shifting evaluation from task outputs to runnable infrastructure by testing whether LLMs can create and iteratively evolve agent harnesses across four domains and 2,207 downstream instances.

- **[Dr. Claw: An AI Scientist Workspace for Vibe Research](https://yuxuan.world/citation/papers/song2026dr.html)** (`song2026dr`)<br>
  *Dingjie Song, Hanrong Zhang, Dawei Liu, Yixin Liu, Zongxia Li, et al. (13 authors)* · 2026-08-31 · EMNLP 2026 (System Demonstrations) · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2609.00365) · [PDF](https://arxiv.org/pdf/2609.00365.pdf) · [Code](https://github.com/OpenLAIR/dr-claw) · [Project](https://openlair.github.io/dr-claw/) · [Page](https://yuxuan.world/citation/papers/song2026dr.html)<br>
  Presents Dr. Claw, an open-source human-in-the-loop research workspace wrapping CLI coding-agent executors with persistent state objects, a reusable skill library, and multi-executor coordination for auditable, recoverable research.

- **[Aspire: Can Models Self-Evolve from Vague Goals?](https://yuxuan.world/citation/papers/wu2026aspire.html)** (`wu2026aspire`)<br>
  *Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Yuxuan Zhang, Xinping Lei, et al. (21 authors)* · 2026-08-31 · arXiv preprint arXiv:2608.31111 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2608.31111) · [PDF](https://arxiv.org/pdf/2608.31111.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/wu2026aspire.html)<br>
  Introduces ASPIRE, an interactive benchmark of 520 hidden expert-authored items across six natural-language capability goals testing whether models can self-evolve weights and harnesses from vague goals alone.

- **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://yuxuan.world/citation/papers/shi2026s3gym.html)** (`shi2026s3gym`)<br>
  *Jiajun Shi, Siyuan Tao, Yuhao Wu, Zexuan Wang, Jingyuan Zhang, et al. (21 authors)* · 2026-08-31 · arXiv preprint arXiv:2608.31100 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2608.31100) · [PDF](https://arxiv.org/pdf/2608.31100.pdf) · [Project](https://self-developing-agents.github.io/) · [Page](https://yuxuan.world/citation/papers/shi2026s3gym.html)<br>
  Introduces S3Gym, an interactive benchmark across seven text-based games with executable verifiers diagnosing how effectively LLMs convert self-testing and self-judging into held-out self-improvement via ICL, memory, or training.

- **[WebWorld: The Browser as a World Model for Self-Improving Web Code](https://yuxuan.world/citation/papers/wu2026webworld.html)** (`wu2026webworld`)<br>
  *Jiajun Wu, Jian Yang, Yaxin Du, Wei Zhang, Haowen Wang, et al. (10 authors)* · 2026-08-31 · EMNLP 2026 · [GUI & Web Agents](topics/gui-web-agents.md) · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2608.30530) · [PDF](https://arxiv.org/pdf/2608.30530.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld) · [Page](https://yuxuan.world/citation/papers/wu2026webworld.html)<br>
  Presents WebWorld, a self-improvement interface that uses an executable browser as a deterministic world model to verify typed interaction contracts and admit only certified interactive HTML transitions into SFT supervision.

- **[VGI-Bench: Probing Visual Intelligence in Video Generation Models](https://yuxuan.world/citation/papers/he2026vgi.html)** (`he2026vgi`)<br>
  *Xuan He, Cong Wei, Yuhao Cheng, Linrui Ma, Yuxuan Zhang, et al. (23 authors)* · 2026-08-20 · EMNLP 2026 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2608.19583) · [PDF](https://arxiv.org/pdf/2608.19583.pdf) · [Code](https://github.com/hexuan21/VGI-Bench) · [Project](https://hexuan21.github.io/VGI-Bench/) · [Page](https://yuxuan.world/citation/papers/he2026vgi.html)<br>
  Introduces VGI-Bench, a 27-task, 810-instance benchmark organized by task domains and skill tags probing zero-shot visually grounded reasoning and evolving-process validity in video generation models.

- **[StartupBench: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows](https://yuxuan.world/citation/papers/zhu2026startupbench.html)** (`zhu2026startupbench`)<br>
  *Liya Zhu, Xin Ma, Tao Liu, Haodong Wang, Ge Zhang, et al. (38 authors)* · 2026-08-18 · arXiv preprint arXiv:2608.17800 · [Agent Benchmarks](topics/agent-benchmarks.md)<br>
  [arXiv](https://arxiv.org/abs/2608.17800) · [PDF](https://arxiv.org/pdf/2608.17800.pdf) · [Project](https://startupbench.github.io/) · [Page](https://yuxuan.world/citation/papers/zhu2026startupbench.html)<br>
  Introduces StartupBench, an end-to-end general-purpose agent benchmark grounded in market-validated AI startup product workflows and fine-grained deliverable rubrics, where even top models complete only about 30% of tasks.

- **[MedClaw: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning](https://yuxuan.world/citation/papers/fan2026medclaw.html)** (`fan2026medclaw`)<br>
  *Yingying Fan, Penghui Du, Leyan Zhu, Runze He, Zimeng Wu, et al. (13 authors)* · 2026-08-14 · arXiv preprint arXiv:2608.14015 · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2608.14015) · [PDF](https://arxiv.org/pdf/2608.14015.pdf) · [Project](https://fyycs.github.io/medclaw/) · [Page](https://yuxuan.world/citation/papers/fan2026medclaw.html)<br>
  Presents MedClaw, a context-evolving agent harness using reward-gated Heuristic Skill Distillation for long-horizon surgical video reasoning, together with MedClawBench featuring 1,123 doctor-grounded neurosurgery and lecture video questions.

- **[Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework](https://yuxuan.world/citation/papers/fang2026distributional.html)** (`fang2026distributional`)<br>
  *Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, et al. (11 authors)* · 2026-07-17 · arXiv preprint arXiv:2607.15933 · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2607.15933) · [PDF](https://arxiv.org/pdf/2607.15933.pdf) · [Code](https://github.com/VQ-Research/Wasserstein-VQ) · [Project](https://vq-research.github.io/Wasserstein-VQ/) · [Page](https://yuxuan.world/citation/papers/fang2026distributional.html)<br>
  Presents a unified theoretical and empirical distributional matching framework for vector quantization using closed-form Wasserstein and nonparametric MMD objectives to mitigate training instability and codebook collapse in visual tokenization.

- **[Function-Aware Fill-in-the-Middle as Mid-Training for Coding Agent Foundation Models](https://yuxuan.world/citation/papers/wang2026function.html)** (`wang2026function`)<br>
  *Yubo Wang, Jiarong Liang, Yuxuan Zhang, Xuye Liu, Cong Wei, et al. (8 authors)* · 2026-07-14 · arXiv preprint arXiv:2607.12463 · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2607.12463) · [PDF](https://arxiv.org/pdf/2607.12463.pdf) · [Code](https://github.com/TIGER-AI-Lab/FIM-Midtraining) · [Page](https://yuxuan.world/citation/papers/wang2026function.html)<br>
  Introduces function-aware fill-in-the-middle (FIM) mid-training using program dependency graph masking on 2.6B tokens of repository code to boost SWE-bench coding-agent performance while curbing post-training capability erosion.

- **[RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations](https://yuxuan.world/citation/papers/zhangrewardharness.html)** (`zhangrewardharness`)<br>
  *Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Huaisong Zhang, et al. (13 authors)* · 2026-07-08 · COLM 2026 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [OpenReview](https://openreview.net/forum?id=tXv4YSeA2j) · [PDF](https://openreview.net/pdf?id=tXv4YSeA2j) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com/) · [Page](https://yuxuan.world/citation/papers/zhangrewardharness.html)<br>
  Presents the COLM 2026 publication of RewardHarness, a self-evolving agentic reward framework that reframes reward modeling as context evolution to learn human preferences for instruction-guided image editing from only 100 demonstrations.

- **[LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning](https://yuxuan.world/citation/papers/wang2026lp.html)** (`wang2026lp`)<br>
  *Yueyang Wang, Baolong Bi, Shuo Lu, Jingyuan Zhang, Jiajun Shi, et al. (6 authors)* · 2026-07-06 · arXiv preprint arXiv:2607.04733 · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2607.04733) · [PDF](https://arxiv.org/pdf/2607.04733.pdf) · [Page](https://yuxuan.world/citation/papers/wang2026lp.html)<br>
  Proposes LP-SFT, a local-preserving supervised fine-tuning objective applying a locally normalized KL loss over non-label top-K candidates to keep plausible base-endorsed alternatives alive while improving both pass@1 and pass@k.

- **[Learning from the Self-future: On-policy Self-distillation for dLLMs](https://yuxuan.world/citation/papers/luo2026learning.html)** (`luo2026learning`)<br>
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, et al. (7 authors)* · 2026-06-16 · NeurIPS 2026 · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2606.18195) · [PDF](https://arxiv.org/pdf/2606.18195.pdf) · [Code](https://github.com/xingzhejun/d-opsd-code) · [Page](https://yuxuan.world/citation/papers/luo2026learning.html)<br>
  Introduces d-OPSD, an on-policy self-distillation framework for diffusion LLMs using self-generated answer suffix conditioning and step-level denoising supervision that outperforms RLVR and SFT with roughly 10% of the optimization steps.

- **[CompRank: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring](https://yuxuan.world/citation/papers/lu2026comprank.html)** (`lu2026comprank`)<br>
  *Xuan Lu, Haohang Huang, Yingqi Fan, Junlong Tong, Yuxuan Zhang, et al. (8 authors)* · 2026-06-10 · arXiv preprint arXiv:2606.11700 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2606.11700) · [PDF](https://arxiv.org/pdf/2606.11700.pdf) · [Page](https://yuxuan.world/citation/papers/lu2026comprank.html)<br>
  Proposes CompRank, a token-efficient LLM reranking framework combining decoupled document states, segment-wise token compression, and decoding-free scoring to achieve 4.9x-9.5x speedup while retaining only 10.2% of document tokens.

- **[Workflow-GYM: Towards Long-Horizon Evaluation of Computer-use Agentic tasks in Real-World Professional Fields](https://yuxuan.world/citation/papers/zhu2026workflow.html)** (`zhu2026workflow`)<br>
  *Liya Zhu, Jingzhe Ding, Jian Zhang, Jianbo Xue, Shihao Liang, et al. (66 authors)* · 2026-06-09 · arXiv preprint arXiv:2606.11042 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2606.11042) · [PDF](https://arxiv.org/pdf/2606.11042.pdf) · [Project](https://workflow-gym.github.io/) · [Page](https://yuxuan.world/citation/papers/zhu2026workflow.html)<br>
  Introduces Workflow-GYM, a benchmark for long-horizon computer-use GUI tasks in specialized professional software environments, revealing that even the strongest models only slightly exceed 30% end-to-end success.

- **[OpenSkill: Open-World Self-Evolution for LLM Agents](https://yuxuan.world/citation/papers/yan2026openskill.html)** (`yan2026openskill`)<br>
  *Zhiling Yan, Dingjie Song, Hanrong Zhang, Wei Liang, Yuxuan Zhang, et al. (11 authors)* · 2026-06-04 · EMNLP 2026 · [Self-Evolving Agents](topics/self-evolving-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2606.06741) · [PDF](https://arxiv.org/pdf/2606.06741.pdf) · [Code](https://github.com/OpenLAIR/OpenSkill) · [Project](https://openlair.github.io/openskill/) · [Page](https://yuxuan.world/citation/papers/yan2026openskill.html)<br>
  Presents OpenSkill, an open-world self-evolution framework that extracts grounded knowledge and verification anchors from docs, repos, and the web to synthesize and refine transferable agent skills without target-task supervision.

- **[Where, What, Why, and Importance: Structured Defect Grounding for Text-to-Image Feedback](https://yuxuan.world/citation/papers/zhang2026and.html)** (`zhang2026and`)<br>
  *Huaisong Zhang, Hao Yu, Yuxuan Zhang, Jiahe Wang, Xinrui Chen, et al. (10 authors)* · 2026-06-04 · NeurIPS 2026 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2606.06113) · [PDF](https://arxiv.org/pdf/2606.06113.pdf) · [Code](https://github.com/nianbai006/SDG) · [Page](https://yuxuan.world/citation/papers/zhang2026and.html)<br>
  Proposes Structured Defect Grounding (SDG), casting text-to-image defect diagnosis as structured (location, type, reason, importance) set prediction with the SDG-30K dataset and BoxFlow-GRPO for spatially weighted diffusion alignment.

- **[MIRA: Mid-training Rubric Anchoring for Source-Aware Data Selection](https://yuxuan.world/citation/papers/wang2026mira.html)** (`wang2026mira`)<br>
  *Haowen Wang, Yaxin Du, Jian Yang, Jiajun Wu, Shukai Liu, et al. (12 authors)* · 2026-05-28 · arXiv preprint arXiv:2605.30288 · [Retrieval, Memory & Data](topics/retrieval-memory-data.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2605.30288) · [PDF](https://arxiv.org/pdf/2605.30288.pdf) · [Project](https://huggingface.co/collections/Multilingual-Multimodal-NLP/mira) · [Page](https://yuxuan.world/citation/papers/wang2026mira.html)<br>
  Proposes MIRA, a source-aware mid-training data-selection framework that discovers per-source rubrics and distills them into scalable student scorers, matching full-corpus code benchmark performance with half the training tokens.

- **[RewardHarness: Self-Evolving Agentic Post-Training](https://yuxuan.world/citation/papers/zhang2026rewardharness.html)** (`zhang2026rewardharness`)<br>
  *Yuxuan Zhang, Cong Wei, Penghui Du, Bo Li, Junwen Miao, et al. (14 authors)* · 2026-05-09 · arXiv preprint arXiv:2605.08703 · [Self-Evolving Agents](topics/self-evolving-agents.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2605.08703) · [PDF](https://arxiv.org/pdf/2605.08703.pdf) · [Code](https://github.com/TIGER-AI-Lab/RewardHarness) · [Project](https://rewardharness.com) · [Page](https://yuxuan.world/citation/papers/zhang2026rewardharness.html)<br>
  Presents RewardHarness, a training-free self-evolving agentic reward framework that iteratively refines a tool-and-skill library from as few as 100 preference demonstrations to evaluate and RL-align instruction-guided image editing.

- **[ClawBench: Can AI Agents Complete Everyday Online Tasks?](https://yuxuan.world/citation/papers/zhang2026clawbench.html)** (`zhang2026clawbench`)<br>
  *Yuxuan Zhang, Yubo Wang, Yipeng Zhu, Penghui Du, Junwen Miao, et al. (28 authors)* · 2026-04-09 · Findings of EMNLP 2026 · [Agent Benchmarks](topics/agent-benchmarks.md) · [GUI & Web Agents](topics/gui-web-agents.md)<br>
  [arXiv](https://arxiv.org/abs/2604.08523) · [PDF](https://arxiv.org/pdf/2604.08523.pdf) · [Code](https://github.com/TIGER-AI-Lab/ClawBench) · [Project](https://claw-bench.com) · [Page](https://yuxuan.world/citation/papers/zhang2026clawbench.html)<br>
  Introduces ClawBench, an evaluation framework of 153 everyday online tasks across 144 live production platforms with a safe submission-interception layer, showing frontier AI agents still complete only a small fraction of tasks.

- **[Watch Before You Answer: Learning from Visually Grounded Post-Training](https://yuxuan.world/citation/papers/zhang2026watch.html)** (`zhang2026watch`)<br>
  *Yuxuan Zhang, EunJeong Hwang, Huaisong Zhang, Penghui Du, Yiming Jia, et al. (11 authors)* · 2026-04-06 · arXiv preprint arXiv:2604.05117 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2604.05117) · [PDF](https://arxiv.org/pdf/2604.05117.pdf) · [Code](https://github.com/reacher-z/vidground) · [Project](https://vidground.etuagi.com/) · [Page](https://yuxuan.world/citation/papers/zhang2026watch.html)<br>
  Shows that 40-60% of questions in common long-video benchmarks can be answered from text cues alone, and introduces VidGround to curate visually grounded RL post-training data yielding up to +6.2 points with 69.1% of the original data.

### 2025 (9 papers)

- **[Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports](https://yuxuan.world/citation/papers/yao2025dr.html)** (`yao2025dr`)<br>
  *Yang Yao, Yixu Wang, Yuxuan Zhang, Yi Lu, Tianle Gu, et al. (12 authors)* · 2025-10-02 · arXiv preprint arXiv:2510.02190 · [Agent Benchmarks](topics/agent-benchmarks.md) · [Scientific & Academic AI](topics/scientific-academic-ai.md)<br>
  [arXiv](https://arxiv.org/abs/2510.02190) · [PDF](https://arxiv.org/pdf/2510.02190.pdf) · [Code](https://github.com/EVIGBYEN/DrBench) · [Page](https://yuxuan.world/citation/papers/yao2025dr.html)<br>
  Introduces Dr. Bench, a multidimensional evaluation framework of 214 expert-curated tasks across 10 domains assessing long-form reports produced by Deep Research Agents on semantic quality, topical focus, and retrieval trustworthiness.

- **[VideoScore2: Think before You Score in Generative Video Evaluation](https://yuxuan.world/citation/papers/he2025videoscore2.html)** (`he2025videoscore2`)<br>
  *Xuan He, Dongfu Jiang, Ping Nie, Minghao Liu, Zhengxuan Jiang, et al. (24 authors)* · 2025-09-26 · TMLR 2026 · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2509.22799) · [PDF](https://arxiv.org/pdf/2509.22799.pdf) · [Code](https://github.com/TIGER-AI-Lab/VideoScore2) · [Project](https://tiger-ai-lab.github.io/VideoScore2/) · [Page](https://yuxuan.world/citation/papers/he2025videoscore2.html)<br>
  Presents VideoScore2, a multi-dimensional interpretable video evaluator trained via SFT and GRPO on 27,168 human-annotated videos (VideoFeedback2) to score visual quality, text alignment, and physical consistency with chain-of-thought rationales.

- **[IntentionReasoner: Facilitating Adaptive LLM Safeguards through Intent Reasoning and Selective Query Refinement](https://yuxuan.world/citation/papers/shen2025intentionreasoner.html)** (`shen2025intentionreasoner`)<br>
  *Yuanzhe Shen, Zisu Huang, Zhengkang Guo, Yide Liu, Guanxu Chen, et al. (8 authors)* · 2025-08-27 · arXiv preprint arXiv:2508.20151 · [Post-Training & Reasoning](topics/post-training-reasoning.md)<br>
  [arXiv](https://arxiv.org/abs/2508.20151) · [PDF](https://arxiv.org/pdf/2508.20151.pdf) · [Page](https://yuxuan.world/citation/papers/shen2025intentionreasoner.html)<br>
  Introduces IntentionReasoner, a dedicated LLM safeguard model trained via SFT and multi-reward RL on 163K annotated queries for intent reasoning, safety classification, and selective query rewriting to boost safety while reducing over-refusal.

- **[Enhancing Vector Quantization with Distributional Matching: A Theoretical and Empirical Study](https://yuxuan.world/citation/papers/fang2025enhancing.html)** (`fang2025enhancing`)<br>
  *Xianghong Fang, Litao Guo, Hengchao Chen, Yuxuan Zhang, XiaofanXia, et al. (11 authors)* · 2025-06-18 · arXiv preprint arXiv:2506.15078 · [Multimodal Video & Image](topics/multimodal-video-image.md)<br>
  [arXiv](https://arxiv.org/abs/2506.15078) · [PDF](https://arxiv.org/pdf/2506.15078.pdf) · [Code](https://github.com/VQ-Research/Wasserstein-VQ) · [Page](https://yuxuan.world/citation/papers/fang2025enhancing.html)<br>
  Demonstrates theoretically and empirically that aligning feature and code vector distributions with Wasserstein distance mitigates training instability and codebook collapse in vector quantization, achieving near-100% utilization.

- **[WikiGap: Promoting Epistemic Equity by Surfacing Knowledge Gaps Between English Wikipedia and other Language Editions](https://yuxuan.world/citation/papers/wang2025wikigap.html)** (`wang2025wikigap`)<br>
  *Zining Wang, Yuxuan Zhang, Dongwook Yoon, Nicholas Vincent, Farhan Samir, et al. (6 authors)* · 2025-05-30 · arXiv preprint arXiv:2505.24195 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2505.24195) · [PDF](https://arxiv.org/pdf/2505.24195.pdf) · [Code](https://github.com/reacher-z/WikiGap) · [Page](https://yuxuan.world/citation/papers/wang2025wikigap.html)<br>
  Presents WikiGap, a user-centered interface surfacing complementary facts from French, Russian, and Chinese Wikipedia inside English Wikipedia, improving fact-finding accuracy, speed, and usability in a mixed-methods study.

- **[StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs](https://yuxuan.world/citation/papers/yang2025structeval.html)** (`yang2025structeval`)<br>
  *Jialin Yang, Dongfu Jiang, Lipeng He, Sherman Siu, Yuxuan Zhang, et al. (20 authors)* · 2025-05-26 · TMLR 2026 · [Agent Benchmarks](topics/agent-benchmarks.md)<br>
  [arXiv](https://arxiv.org/abs/2505.20139) · [PDF](https://arxiv.org/pdf/2505.20139.pdf) · [Code](https://github.com/TIGER-AI-Lab/StructEval) · [Project](https://tiger-ai-lab.github.io/StructEval/) · [Page](https://yuxuan.world/citation/papers/yang2025structeval.html)<br>
  Introduces StructEval, a benchmark spanning 18 non-renderable and renderable structured formats across 44 generation and conversion task types with fidelity metrics exposing persistent gaps in structured output generation.

- **[PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI](https://yuxuan.world/citation/papers/he2025plaicraft.html)** (`he2025plaicraft`)<br>
  *Yingchen He, Christian D. Weilbach, Martyna E. Wojciechowska, Yiyuan Sun, Jason Yoo, et al. (10 authors)* · 2025-05-19 · arXiv preprint arXiv:2505.12707 · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Multimodal Video & Image](topics/multimodal-video-image.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2505.12707) · [PDF](https://arxiv.org/pdf/2505.12707.pdf) · [Project](https://plaicraft.ai/) · [Page](https://yuxuan.world/citation/papers/he2025plaicraft.html)<br>
  Presents PLAICraft, a 5,525-hour multiplayer Minecraft dataset from over 232 participants capturing millisecond-aligned video, game audio, speech, mouse, and keyboard actions with an embodied-AI evaluation suite.

- **[Retri3D: 3D Neural Graphics Representation Retrieval](https://yuxuan.world/citation/papers/guan2025retri3d.html)** (`guan2025retri3d`)<br>
  *Yushi Guan, Daniel Kwan, Jean Dandurand, Xi Yan, Ruofan Liang, et al. (10 authors)* · 2025-05-01 · ICLR 2025 (Spotlight) · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html) · [PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ec3ddc465c6d650c9c419fb91f1c00a-Paper-Conference.pdf) · [Code](https://github.com/GavinGuan95/Retri3DCode) · [Page](https://yuxuan.world/citation/papers/guan2025retri3d.html)<br>
  Proposes Retri3D, a representation-agnostic text-to-3D retrieval framework for NeRF and 3D Gaussian Splatting data stores using Neural Field Artifact Analysis and a Smart Camera Movement Module to extract clean multi-view embeddings.

- **[ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations](https://yuxuan.world/citation/papers/wang2025scholarcopilot.html)** (`wang2025scholarcopilot`)<br>
  *Yubo Wang, Xueguang Ma, Ping Nie, Huaye Zeng, Zhiheng Lyu, et al. (10 authors)* · 2025-04-01 · COLM 2025 · [Scientific & Academic AI](topics/scientific-academic-ai.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2504.00824) · [PDF](https://arxiv.org/pdf/2504.00824.pdf) · [Code](https://github.com/TIGER-AI-Lab/ScholarCopilot) · [Project](https://tiger-ai-lab.github.io/ScholarCopilot/) · [Page](https://yuxuan.world/citation/papers/wang2025scholarcopilot.html)<br>
  Introduces ScholarCopilot, a Qwen-2.5-7B academic writing model trained on 500K arXiv papers that dynamically triggers reference lookup via a [RET] token and jointly optimizes coherent generation with accurate citations.

### 2024 (1 paper)

- **[Edge-enhanced dilated residual attention network for multimodal medical image fusion](https://yuxuan.world/citation/papers/zhou2024edge.html)** (`zhou2024edge`)<br>
  *Meng Zhou, Yuxuan Zhang, Xiaolan Xu, Jiayi Wang, Farzad Khalvati* · 2024-12-03 · IEEE BIBM 2024 · [Medical, 3D & Vision](topics/vision-medical-3d.md)<br>
  [arXiv](https://arxiv.org/abs/2411.11799) · [PDF](https://arxiv.org/pdf/2411.11799.pdf) · [Code](https://github.com/simonZhou86/en_dran) · [Page](https://yuxuan.world/citation/papers/zhou2024edge.html)<br>
  Proposes an edge-enhanced Dilated Residual Attention Network with a gradient operator and parameter-free softmax weighted nuclear-norm fusion strategy for fast multimodal medical image fusion evaluated on brain tumor classification.

### 2022 (1 paper)

- **[An Attention-based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion](https://yuxuan.world/citation/papers/zhou2022attention.html)** (`zhou2022attention`)<br>
  *Meng Zhou, Xiaolan Xu, Yuxuan Zhang* · 2022-12-09 · arXiv preprint arXiv:2212.04661 · [Medical, 3D & Vision](topics/vision-medical-3d.md)<br>
  [arXiv](https://arxiv.org/abs/2212.04661) · [PDF](https://arxiv.org/pdf/2212.04661.pdf) · [Code](https://github.com/simonZhou86/dilran) · [Page](https://yuxuan.world/citation/papers/zhou2022attention.html)<br>
  Introduces a Dilated Residual Attention Network for multi-scale deep semantic feature extraction paired with a softmax and matrix nuclear-norm weighted fusion strategy for multimodal medical image fusion.

### 2021 (1 paper)

- **[Celebhair: A new large-scale dataset for hairstyle recommendation based on celeba](https://yuxuan.world/citation/papers/chen2021celebhair.html)** (`chen2021celebhair`)<br>
  *Yutao Chen, Yuxuan Zhang, Zhongrui Huang, Zhenyao Luo, Jinpeng Chen* · 2021-08-07 · KSEM 2021 (Springer LNCS) · [Medical, 3D & Vision](topics/vision-medical-3d.md) · [Retrieval, Memory & Data](topics/retrieval-memory-data.md)<br>
  [arXiv](https://arxiv.org/abs/2104.06885) · [PDF](https://arxiv.org/pdf/2104.06885.pdf) · [Code](https://github.com/reacher-z/CelebHair) · [Page](https://yuxuan.world/citation/papers/chen2021celebhair.html)<br>
  Presents CelebHair, a large-scale CelebA-derived hairstyle recommendation dataset enriched with facial landmark features and deep CNN face-shape and hairstyle classifications.

---

## Disambiguation Notes for Look-Alike Titles

Several closely related papers share title prefixes. Always verify the exact BibTeX citekey before citing:

- **`RewardHarness`:** [`zhang2026rewardharness`](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) (*RewardHarness: Self-Evolving Agentic Post-Training*, `arXiv:2605.08703`, 2026) vs. [`zhangrewardharness`](https://yuxuan.world/citation/papers/zhangrewardharness.html) (*RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations*, COLM 2026).
- **Distributional Matching for Vector Quantization:** [`fang2026distributional`](https://yuxuan.world/citation/papers/fang2026distributional.html) (*A Unified Theoretical and Empirical Framework*, `arXiv:2607.15933`, 2026) vs. [`fang2025enhancing`](https://yuxuan.world/citation/papers/fang2025enhancing.html) (*Enhancing Vector Quantization with Distributional Matching*, `arXiv:2506.15078`, 2025).
- **`Dr.*` Series:** [`song2026dr`](https://yuxuan.world/citation/papers/song2026dr.html) (*Dr. Claw: An AI Scientist Workspace for Vibe Research*, `arXiv:2609.00365`, EMNLP 2026 Demos) vs. [`yao2025dr`](https://yuxuan.world/citation/papers/yao2025dr.html) (*Dr. Bench: A Multidimensional Evaluation for Deep Research Agents*, `arXiv:2510.02190`, 2025).

---

## Machine-Readable Endpoints & Formats

| Format | Repository Path | Live / Raw Endpoint | Description |
|---|---|---|---|
| BibTeX (Original) | [`CITEME.bib`](CITEME.bib) | `https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib` | Verbatim source-of-truth BibTeX (51 entries) |
| BibTeX (Enriched) | [`data/cleaned.bib`](data/cleaned.bib) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/cleaned.bib` | Enriched BibTeX with full authors, eprint, primaryClass, DOI, URL |
| Canonical JSON | [`data/papers.json`](data/papers.json) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.json` | Full structured catalog with topic index and aggregate statistics |
| Static JSON API | `docs/api/v1/papers.json` | `https://yuxuan.world/citation/api/v1/papers.json` | CORS-friendly static API served on GitHub Pages |
| JSON Lines | [`data/papers.jsonl`](data/papers.jsonl) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.jsonl` | One paper JSON object per line for streaming & LLM pipelines |
| UTF-8 CSV | [`data/papers.csv`](data/papers.csv) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.csv` | Flat tabular export for Pandas, R, and spreadsheet analysis |
| SQLite + FTS5 | [`data/papers.sqlite`](data/papers.sqlite) | `https://raw.githubusercontent.com/reacher-z/citation/main/data/papers.sqlite` | Relational schema (`papers`, `topics`, `paper_topics`) + `papers_fts` FTS5 index |
| `llms.txt` | [`llms.txt`](llms.txt) | `https://yuxuan.world/citation/llms.txt` | llmstxt.org compliant discovery manifest |
| `llms-full.txt` | [`llms-full.txt`](llms-full.txt) | `https://yuxuan.world/citation/llms-full.txt` | Complete zero-truncation Markdown corpus (all 51 papers) |
| Topic Guides | [`topics/`](topics/) | `https://yuxuan.world/citation/topics/` | 8 annotated topic bibliographies with tables & BibTeX |

---

## Citation & Reproducibility

### How to Cite

- **Individual papers:** Copy the exact BibTeX entry from [`CITEME.bib`](CITEME.bib) (verbatim source of truth) or [`data/cleaned.bib`](data/cleaned.bib) (enriched metadata).
- **This citation catalog & dataset:** Machine-readable metadata is provided in [`CITATION.cff`](CITATION.cff) (supported natively by GitHub's *Cite this repository* button).

### Sources and versions

The publication lists use arXiv and proceedings metadata. The [publisher records](data/publication_metadata.json) include their source URLs. See the [project link checks](ops/verified-project-links.md) for code and dataset matches. OpenAlex work IDs identify the matched works. The citation counts in this snapshot were retrieved on 2026-12-26 UTC and can change. Years follow the cited versions.

### Rebuild and verify the catalog

The catalog, website and JSONL exporter use the Python standard library. Regenerate the optional Parquet file with PyArrow before updating the Hugging Face dataset.

```bash
python3 scripts/build_all.py
python3 scripts/verify_discoverability.py --strict
python3 -B tests/test_publication.py
uv run --no-project --python 3.12 --with pyarrow==27.0.0 python hf_dataset/prepare_hf_dataset.py --require-parquet
```

See the [release instructions](ops/release.md) to prepare and check all downloadable files.

### Licensing

- **Code, build scripts, and MCP server:** MIT License ([`LICENSE`](LICENSE)).
- **Bibliographic metadata, datasets (`data/`, `CITEME.bib`), and documentation (`llms.txt`, `llms-full.txt`, `topics/`):** Openly licensed for citation indexing, academic discovery, RAG pipelines, and dataset reuse (see [`LICENSE`](LICENSE)).
