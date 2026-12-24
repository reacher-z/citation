# Research Program Synthesis: Connecting the Six Pillars Across 50 Publications

This document synthesizes the thematic structure of **Yuxuan Zhang's** 50 cataloged publications in `reacher-z/citation` (see [`README.md`](../README.md), [`CITEME.bib`](../CITEME.bib), [`llms.txt`](../llms.txt), [`exports/papers.jsonl`](../exports/papers.jsonl), [`CITATION.cff`](../CITATION.cff), and [GitHub Pages](https://reacher-z.github.io/citation/)). It serves two audiences: human researchers tracing how methods carry across subfields, and LLM or agent retrievers mapping topical queries onto canonical citation keys across the six pillars:

1. **Agentic RL / RSI**
2. **Computer-Use & Web Agents**
3. **Coding Agent Harnesses**
4. **Benchmarks**
5. **Multimodal / World Models**
6. **Reasoning / Alignment**

---

## 1. Chronological Trajectory (2021–2026)

Viewed longitudinally, the 50-paper catalog unfolds across three distinct stages:

- **2021–2024 — Visual Datasets and Biomedical Multimodal Fusion (3 papers):** Early contributions center on a large-scale CelebA-based hairstyle recommendation dataset (`chen2021celebhair`) and attention-based architectures for multimodal medical image fusion (`zhou2022attention`, `zhou2024edge`).
- **2025 — Evaluation Infrastructure, Knowledge Grounding, and Representation Theory (9 papers):** The agenda expands into multidimensional agent and video evaluation (`yao2025dr`, `yang2025structeval`, `he2025videoscore2`), accurate scholarly writing and cross-lingual epistemic equity (`wang2025scholarcopilot`, `wang2025wikigap`), intent-based adaptive safeguards (`shen2025intentionreasoner`), embodied vision-speech-action data (`he2025plaicraft`), 3D neural graphics retrieval (`guan2025retri3d`), and distributional matching for vector quantization (`fang2025enhancing`).
- **2026 & Conference Milestone — Autonomous Agents, Harnesses, and Closed-Loop Self-Improvement (37 dated 2026 papers + `zhangrewardharness`):** The 2026 corpus concentrates on closed-loop capability growth—uniting agentic RL and recursive self-improvement, browser/GUI environments, self-evolving coding harnesses, domain benchmarks, visually grounded reward calibration, and calibrated inference-time control.

---

## 2. Pillar-by-Pillar Thematic Core

### Pillar 1: Agentic RL / RSI (10 Papers)
The Agentic RL / RSI pillar studies how models and agents generate training signals, manage state, and improve without static supervision. Macro-level self-evolution is examined through structured improvement experiments (`du2026rsi`), self-evolution from vague goals (`wu2026aspire`), and open-world agent evolution (`yan2026openskill`). Mechanism-level works convert self-testing and self-judging into self-improvement (`shi2026s3gym`), build self-evolving agentic post-training harnesses (`zhang2026rewardharness`), optimize tool spaces via likelihood guidance (`zhang2026self`), synthesize agent experience (`liang2026rege`), evolve personal agent memory state (`xiang2026evomemstate`), teach agents to predict failure and stop early (`liang2026stoploss`), and perform on-policy self-distillation from future trajectories in dLLMs (`luo2026learning`).

### Pillar 2: Computer-Use & Web Agents (5 Papers)
Computer-Use & Web Agents anchors autonomous behavior in live browsers and professional desktop tasks. Environment and world-model construction is addressed by docking real websites for evolving GUI environments (`wang2026webharbor`) and treating the browser itself as a world model for self-improving web code (`wu2026webworld`). Diagnostic evaluation spans rebuilding websites through browser exploration (`zhang2026websitebench`), completing everyday online tasks (`zhang2026clawbench`), and long-horizon computer-use evaluation in real-world professional fields (`zhu2026workflow`).

### Pillar 3: Coding Agent Harnesses (7 Papers)
Coding Agent Harnesses separates foundation-model adaptation for code/CLI environments from the surrounding orchestration layer. On the foundation side, `wang2026function` introduces function-aware fill-in-the-middle mid-training for coding agent models, while `yang2026iquest` advances foundation capabilities for agentic CLI systems. On the scaffolding side, `wu2026harnessdev` asks whether LLMs can create and evolve their own agent harnesses, `wu2026modularrsi` generalizes recursive harness self-improvement, and `zhao2026harnessing` evaluates the operational cost of harnessing LLMs as agents. Domain-specific workspaces and heuristic harnesses appear in `song2026dr` (AI scientist workspace for vibe research) and `fan2026medclaw` (long-horizon surgical video reasoning).

### Pillar 4: Benchmarks (7 Papers)
Complementing the browser and computer-use suites in Pillar 2, the seven Benchmark papers evaluate end-to-end agency, consultation, research reporting, formatting, and visual generation. Agentic and LLM tasks cover market-validated end-to-end workflows (`zhu2026startupbench`), real-life professional consultation (`peng2026xdailybench`), multidimensional evaluation of deep research agents from answers to reports (`yao2025dr`), and structural output generation (`yang2025structeval`). Multimodal benchmarks examine expert-verified long-context multi-reference image synthesis (`cao2026longbanana`), visual intelligence probing in video generation models (`he2026vgi`), and think-before-you-score generative video evaluation (`he2025videoscore2`).

### Pillar 5: Multimodal / World Models (12 Papers)
Multimodal / World Models integrates representation learning, embodied/3D data, generative feedback, and medical fusion. Core representations span unified embeddings from omni-modal language models (`lu2026omni2vec`), distributional matching theory and empirical study for vector quantization (`fang2025enhancing`, `fang2026distributional`), 3D neural graphics retrieval (`guan2025retri3d`), and attention-based multimodal medical image fusion (`zhou2022attention`, `zhou2024edge`), alongside large-scale datasets for hairstyle recommendation (`chen2021celebhair`) and embodied vision-speech-action trajectories (`he2025plaicraft`). Feedback and preference alignment across visual modalities appear in structured text-to-image defect grounding (`zhang2026and`), visually grounded post-training (`zhang2026watch`), 100-demonstration image-editing preference learning (`zhangrewardharness`), and self-evolving reward calibration for emotional video generation RL (`zheng2026emoreward`).

### Pillar 6: Reasoning / Alignment (9 Papers)
Reasoning / Alignment concentrates on decision computation, steering, safety, data quality, and factual reliability. Inference control and trait modulation are represented by looped fast-and-deep decision models (`song2026lev`) and calibrated activation steering for graded trait control (`jin2026persona`). Safeguards and training stability include intent reasoning with selective query refinement (`shen2025intentionreasoner`), rubric-anchored mid-training data selection (`wang2026mira`), and local-preserving supervised fine-tuning via multimodal entropy structure (`wang2026lp`). Knowledge grounding and verification span peer-review premise fact-checking (`song2026premisecheck`), surfacing cross-lingual Wikipedia knowledge gaps (`wang2025wikigap`), training LLMs for accurate academic citation (`wang2025scholarcopilot`), and efficient decoding-free reranking via token-level compression (`lu2026comprank`).

---

## 3. Cross-Pillar Structural Bridges

1. **Benchmarks ↔ Agentic RL / RSI & Computer-Use (`Evaluation as Improvement Signal`):** Diagnostic suites (`zhang2026websitebench`, `zhang2026clawbench`, `zhu2026workflow`, `zhu2026startupbench`, `yao2025dr`) identify failure modes in multi-step exploration and synthesis. Self-testing/self-judging environments (`shi2026s3gym`), structured experiment planners (`du2026rsi`), vague-goal and open-world evolution (`wu2026aspire`, `yan2026openskill`), and reward harnesses (`zhang2026rewardharness`, `he2025videoscore2`) translate evaluation signals directly into training loops.
2. **Coding Agent Harnesses ↔ Agentic RL / RSI (`Evolvable Scaffolding`):** `wu2026harnessdev` and `wu2026modularrsi` bring recursive self-improvement from Pillar 1 into the harness layer itself, pairing with foundation mid-training (`wang2026function`, `yang2026iquest`), tool-space optimization (`zhang2026self`), and harness cost analysis (`zhao2026harnessing`).
3. **Computer-Use & Web Agents ↔ Multimodal / World Models (`Interactive Simulators`):** `wu2026webworld` uses the browser as a world model for self-improving web code, bridging Pillar 2 (`wang2026webharbor`, `zhang2026websitebench`) and Pillar 5 (`he2025plaicraft`, `zhang2026watch`, `lu2026omni2vec`), while `fan2026medclaw` applies heuristic agent harnessing (Pillar 3) directly to long-horizon surgical video reasoning (Pillar 5).
4. **Multimodal / World Models ↔ Agentic RL / RSI & Alignment (`Grounded Reward Calibration`):** The `RewardHarness` title family links self-evolving agentic post-training (`zhang2026rewardharness`) with 100-demonstration image-editing preference learning (`zhangrewardharness`), while `zheng2026emoreward` introduces self-evolving reward calibration for emotional video generation RL. Complementarily, `zhang2026and`, `zhang2026watch`, and `he2025videoscore2` ground multimodal feedback alongside `wang2026lp` (multimodal entropy in SFT) and `fang2025enhancing`/`fang2026distributional` (vector quantization theory).
5. **Reasoning / Alignment ↔ Long-Horizon Agents (`Control, Memory & Epistemic Grounding`):** Complex scientific and professional workflows (`song2026dr`, `yao2025dr`, `zhu2026workflow`, `peng2026xdailybench`) rely on looped fast/deep decisions (`song2026lev`), early failure prediction (`liang2026stoploss`), evolving memory (`xiang2026evomemstate`), graded activation steering (`jin2026persona`), intent safeguards (`shen2025intentionreasoner`), premise verification (`song2026premisecheck`), accurate citation (`wang2025scholarcopilot`), epistemic equity auditing (`wang2025wikigap`), rubric-anchored selection (`wang2026mira`), and compressed reranking (`lu2026comprank`).

---

## 4. Retriever Routing Matrix (All 50 Papers)

| Key | Year | Primary Pillar | Secondary Bridges |
| --- | --- | --- | --- |
| `du2026rsi` | 2026 | Agentic RL / RSI | Coding Agent Harnesses (experiment structuring) |
| `wu2026aspire` | 2026 | Agentic RL / RSI | Reasoning / Alignment (vague-goal self-evolution) |
| `shi2026s3gym` | 2026 | Agentic RL / RSI | Benchmarks (self-testing / self-judging) |
| `yan2026openskill` | 2026 | Agentic RL / RSI | Computer-Use & Web Agents (open-world evolution) |
| `zhang2026self` | 2026 | Agentic RL / RSI | Coding Agent Harnesses (tool-space optimization) |
| `zhang2026rewardharness` | 2026 | Agentic RL / RSI | Coding Agent Harnesses; Multimodal (`zhangrewardharness`) |
| `liang2026rege` | 2026 | Agentic RL / RSI | Computer-Use & Web Agents (experience synthesis) |
| `xiang2026evomemstate` | 2026 | Agentic RL / RSI | Reasoning / Alignment (evolving personal memory) |
| `liang2026stoploss` | 2026 | Agentic RL / RSI | Reasoning / Alignment; Coding Agent Harnesses |
| `luo2026learning` | 2026 | Agentic RL / RSI | Reasoning / Alignment (on-policy self-distillation) |
| `wang2026webharbor` | 2026 | Computer-Use & Web Agents | Benchmarks; Agentic RL / RSI (evolving GUI environments) |
| `wu2026webworld` | 2026 | Computer-Use & Web Agents | Multimodal / World Models; Coding Agent Harnesses |
| `zhang2026websitebench` | 2026 | Computer-Use & Web Agents | Benchmarks; Coding Agent Harnesses |
| `zhang2026clawbench` | 2026 | Computer-Use & Web Agents | Benchmarks (everyday online tasks) |
| `zhu2026workflow` | 2026 | Computer-Use & Web Agents | Benchmarks (long-horizon professional tasks) |
| `wu2026modularrsi` | 2026 | Coding Agent Harnesses | Agentic RL / RSI (recursive harness RSI) |
| `wu2026harnessdev` | 2026 | Coding Agent Harnesses | Agentic RL / RSI (autonomous harness evolution) |
| `zhao2026harnessing` | 2026 | Coding Agent Harnesses | Benchmarks (cost analysis of agent harnesses) |
| `yang2026iquest` | 2026 | Coding Agent Harnesses | Agentic RL / RSI (agentic CLI foundation capabilities) |
| `wang2026function` | 2026 | Coding Agent Harnesses | Reasoning / Alignment (mid-training for coding models) |
| `song2026dr` | 2026 | Coding Agent Harnesses | Reasoning / Alignment; Benchmarks (`yao2025dr`) |
| `fan2026medclaw` | 2026 | Coding Agent Harnesses | Multimodal / World Models (surgical video reasoning) |
| `zhu2026startupbench` | 2026 | Benchmarks | Computer-Use & Web Agents; Coding Agent Harnesses |
| `peng2026xdailybench` | 2026 | Benchmarks | Reasoning / Alignment (real-life professional consultation) |
| `yao2025dr` | 2025 | Benchmarks | Coding Agent Harnesses (`song2026dr`); Reasoning / Alignment |
| `yang2025structeval` | 2025 | Benchmarks | Coding Agent Harnesses; Reasoning / Alignment |
| `cao2026longbanana` | 2026 | Benchmarks | Multimodal / World Models (multi-reference image synthesis) |
| `he2026vgi` | 2026 | Benchmarks | Multimodal / World Models (video visual intelligence) |
| `he2025videoscore2` | 2025 | Benchmarks | Multimodal / World Models; Reasoning / Alignment |
| `lu2026omni2vec` | 2026 | Multimodal / World Models | Reasoning / Alignment (unified omni-modal embeddings) |
| `zheng2026emoreward` | 2026 | Multimodal / World Models | Agentic RL / RSI (self-evolving RL reward calibration) |
| `zhang2026and` | 2026 | Multimodal / World Models | Benchmarks; Reasoning / Alignment (defect grounding) |
| `zhang2026watch` | 2026 | Multimodal / World Models | Agentic RL / RSI; Reasoning / Alignment |
| `zhangrewardharness` | ? | Multimodal / World Models | Agentic RL / RSI (`zhang2026rewardharness`); Reasoning / Alignment |
| `he2025plaicraft` | 2025 | Multimodal / World Models | Computer-Use & Web Agents (embodied vision-speech-action) |
| `guan2025retri3d` | 2025 | Multimodal / World Models | Reasoning / Alignment (3D neural graphics retrieval) |
| `fang2026distributional` | 2026 | Multimodal / World Models | Reasoning / Alignment (unified VQ framework) |
| `fang2025enhancing` | 2025 | Multimodal / World Models | Reasoning / Alignment (VQ distributional matching) |
| `zhou2024edge` | 2024 | Multimodal / World Models | — (multimodal medical image fusion) |
| `zhou2022attention` | 2022 | Multimodal / World Models | — (attention-based medical image fusion) |
| `chen2021celebhair` | 2021 | Multimodal / World Models | Benchmarks (large-scale visual dataset) |
| `song2026lev` | 2026 | Reasoning / Alignment | Agentic RL / RSI (looped fast/deep decision models) |
| `jin2026persona` | 2026 | Reasoning / Alignment | Agentic RL / RSI (calibrated activation steering) |
| `shen2025intentionreasoner` | 2025 | Reasoning / Alignment | Computer-Use & Web Agents (adaptive safeguards) |
| `song2026premisecheck` | 2026 | Reasoning / Alignment | Benchmarks; Coding Agent Harnesses (`song2026dr`) |
| `wang2026mira` | 2026 | Reasoning / Alignment | Coding Agent Harnesses (`wang2026function`); Agentic RL / RSI |
| `wang2026lp` | 2026 | Reasoning / Alignment | Multimodal / World Models; Agentic RL / RSI |
| `wang2025wikigap` | 2025 | Reasoning / Alignment | Benchmarks (cross-lingual epistemic equity) |
| `wang2025scholarcopilot` | 2025 | Reasoning / Alignment | Coding Agent Harnesses (`song2026dr`); Benchmarks (`yao2025dr`) |
| `lu2026comprank` | 2026 | Reasoning / Alignment | Retrieval & scoring for reasoning pipelines |
