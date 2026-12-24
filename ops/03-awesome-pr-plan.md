# OSS 与 Awesome-List 生态增长与导流方案（`reacher-z/citation`）

> **调研基准日期**：2026-12-24（所有 GitHub Star 数、`pushed_at` 活跃时间、现存收录状态、现有 PR 记录均通过 `gh api` / `gh search` 实测核验，零估算、零杜撰）。
> **目标资产**：`https://github.com/reacher-z/citation` 与 `https://reacher-z.github.io/citation/`（聚合 Yuxuan Zhang / `reacher-z` 全部 **50 篇论文** 的权威 BibTeX / CSL-JSON / `llms.txt` / Agent 友好引用中枢）。
> **操作边界**：本文件为纯只读调研产出的执行手册，未修改任何外部仓库，未提交任何 PR。

---

## 前置核查：当前目标仓库状态与 50 篇论文研究聚类映射

### 0.1 `reacher-z/citation` 上线前检查（实测状态）

通过 `gh api /repos/reacher-z/citation` 实测，当前仓库返回：
- `description: null` / `homepage: null` / `has_pages: false` / `topics: []` / `stargazers_count: 0`

**执行内链与外部目录提交前的硬性前置门槛**：
1. 为 `reacher-z/citation` 补齐 GitHub Description（如 `Verified BibTeX, CSL-JSON, and agent-ready citation hub for 50 papers by Yuxuan Zhang (AI Agents, GUI/Web Benchmarks, Self-Evolving RL, Multimodal Eval).`）、Homepage（`https://reacher-z.github.io/citation/`）与 Topics（`bibtex`, `citation`, `ai-agents`, `computer-use`, `self-evolving-agents`, `llms-txt`, `mcp`）。
2. 开启 GitHub Pages，确认 `https://reacher-z.github.io/citation/` 与 `https://reacher-z.github.io/citation/llms.txt` 返回 **HTTP 200**。

### 0.2 `data/raw_metadata.json` 50 篇论文核心研究聚类映射表

> 从 `data/raw_metadata.json`（50 篇，其中 46 篇匹配 arXiv）中提炼出的 6 大高传播聚类，供后续精准匹配外部 Awesome-List 使用（其余早期/跨领域论文归入附录）：

| 研究聚类 | 代表论文（精确标题 / Citekey / arXiv ID） | 公开代码或项目页（核验有效） | 顶会 / 亮点标签 |
| :--- | :--- | :--- | :--- |
| **1. GUI / Web / Computer-Use Agents** | • **WebsiteBench**: Can AI Agents Rebuild Websites through Browser Exploration? (`zhang2026websitebench`, `2612.39766`)<br>• **WebHarbor**: Docking Real Websites for Evolving GUI Agent Environments (`wang2026webharbor`, `2611.03634`)<br>• **WebWorld**: The Browser as a World Model for Self-Improving Web Code (`wu2026webworld`, `2608.30530`)<br>• **Workflow-gym**: Towards Long-Horizon Evaluation of Computer-Use Agentic Tasks (`zhu2026workflow`, `2606.11042`)<br>• **ClawBench**: Can AI Agents Complete Everyday Online Tasks? (`zhang2026clawbench`, `2604.08523`) | • `website-bench.com` / `TIGER-AI-Lab/WebsiteBench` (1,204★)<br>• `aiming-lab/WebHarbor` (81★)<br>• —<br>• —<br>• `claw-bench.com` / `TIGER-AI-Lab/ClawBench` (1,441★) | • 70 全栈网站 / 46,916 隐藏测试<br>• 153 Docker 网站 / 3,518 任务<br>• **EMNLP 2026 Main**<br>• 专业领域长程 CUA 评测<br>• **EMNLP 2026 Findings** |
| **2. Agent Benchmarks, Efficiency & Harness** | • **IQuest-Q1**: Advancing Foundation Capabilities for Agentic CLI Systems (`yang2026iquest`, `2610.30949`)<br>• **StopLoss**: Teaching Agents to Predict Failure and Stop Early (`liang2026stoploss`, `2610.25525`)<br>• **Harnessing LLMs as Agents**: What Does It Cost? (`zhao2026harnessing`, `2610.02488`)<br>• **xDailyBench**: Benchmarking LLMs on Professional Consultation (`peng2026xdailybench`, `2609.07784`)<br>• **StartupBench**: Market-Validated End-to-End Workflows (`zhu2026startupbench`, `2608.17800`)<br>• **StructEval**: Benchmarking LLMs' Capabilities to Generate Structural Outputs (`yang2025structeval`, `2505.20139`) | • 开源 320B MoE Agent 模型<br>• —<br>• —<br>• —<br>• —<br>• `yuxuan.world/research/papers/structeval/mini-lab/` | • 320B/15B-active CLI Agent<br>• 最高降低 48% 求解成本<br>• Agent Harness 成本建模<br>• 现实生活专业咨询评测<br>• 端到端创业工作流基准<br>• 结构化输出综合评测 |
| **3. Self-Evolving Agents, RSI & Post-Training / RL** | • **EvoMemState**: Evolving Memory State for Personal Agents (`xiang2026evomemstate`, `2611.03743`)<br>• **ReGE**: Stronger Agents through Experience Synthesis (`liang2026rege`, `2610.33861`)<br>• **RSI-Master**: Structuring Experiments to Guide Autonomous Model Improvement (`du2026rsi`, `2609.35561`)<br>• **Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization** (`zhang2026self`, `2609.34151`)<br>• **ModularRSI**: Modular and Generalizable Recursive Harness Self-Improvement (`wu2026modularrsi`, `2609.14857`)<br>• **HarnessDev**: Can LLMs Create and Evolve Their Own Agent Harness? (`wu2026harnessdev`, `2609.01437`)<br>• **Aspire**: Can Models Self-Evolve from Vague Goals? (`wu2026aspire`, `2608.31111`)<br>• **S3Gym**: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement? (`shi2026s3gym`, `2608.31100`)<br>• **OpenSkill**: Open-World Self-Evolution for LLM Agents (`yan2026openskill`, `2606.06741`)<br>• **RewardHarness**: Self-Evolving Agentic Post-Training (`zhang2026rewardharness`, `2605.08703`；另含 COLM 2026 版 `zhangrewardharness`)<br>• **Learning from the Self-future**: On-Policy Self-Distillation for dLLMs (`luo2026learning`, `2606.18195`)<br>• **LP-SFT** (`2607.04733`) / **MIRA** (`2605.30288`) / **Function-Aware FIM** (`2607.12463`) / **LEV** (`2610.20951`) / **Persona Dosing** (`2609.36388`) | • `XMUDeepLIT/EvoMemState` (37★)<br>• —<br>• —<br>• —<br>• —<br>• `self-developing-agents.github.io`<br>• `self-developing-agents.github.io`<br>• —<br>• `OpenLAIR/OpenSkill` (106★)<br>• `rewardharness.com` / `TIGER-AI-Lab/RewardHarness` (109★)<br>• `xingzhejun/d-OPSD`<br>• `OpenLAIR/lev` (30★) | • 状态驱动个人 Agent 记忆 RL<br>• 经验合成提效 9.9pp / 省 98% token<br>• 自动化递归自我改进<br>• 似然引导工具空间优化<br>• 模块化 Harness 递归自演化<br>• 自主创建并演化 Agent Harness<br>• 模糊目标自演化<br>• 自测+自评闭环自进化<br>• **EMNLP 2026 Main**<br>• **COLM 2026**<br>• **NeurIPS 2026** |
| **4. Multimodal / Video Eval & Image Synthesis** | • **LongBanana**: Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis (`cao2026longbanana`, `2611.06856`)<br>• **EmoReward**: Self-Evolving Reward Calibration for Emotional Video Generation RL (`zheng2026emoreward`, `2611.06518`)<br>• **VGI-BENCH**: Probing Visual Intelligence in Video Generation Models (`he2026vgi`, `2608.19583`)<br>• **MedClaw**: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning (`fan2026medclaw`, `2608.14015`)<br>• **Where, What, Why, and Importance**: Structured Defect Grounding for Text-to-Image Feedback (`zhang2026and`, `2606.06113`)<br>• **Watch Before You Answer (VidGround)**: Learning from Visually Grounded Post-Training (`zhang2026watch`, `2604.05117`)<br>• **VideoScore2**: Think Before You Score in Generative Video Evaluation (`he2025videoscore2`, `2509.22799`)<br>• **PLAICraft** (`2505.12707`) / **Distributional Matching VQ** (`2607.15933` & `2506.15078`) | • `long-banana.com`<br>• `emoreward-project.github.io`<br>• `hexuan21.github.io/VGI-Bench/`<br>• `fyycs.github.io/medclaw/`<br>• —<br>• `reacher-z/vidground` (51★)<br>• `TIGER-AI-Lab/VideoScore2` (62★)<br>• — | • **NeurIPS 2026 Datasets & Benchmarks**<br>• 情感视频生成自适应奖励校准<br>• **EMNLP 2026 Main**<br>• 长程手术视频推理 Harness<br>• **NeurIPS 2026**<br>• 视频 LLM 视觉锚定后训练<br>• 生成视频 CoT 评估模型 |
| **5. Retrieval, Embeddings & 3D** | • **Omni2Vec**: From Omni-Modal Language Models to Unified Embeddings (`lu2026omni2vec`, `2612.09747`)<br>• **CompRank**: Efficient LLM Reranking via Token-Level Compression (`lu2026comprank`, `2606.11700`)<br>• **Retri3D**: 3D Neural Graphics Representation Retrieval (`guan2025retri3d`) | • `EIT-NLP/Omni2Vec` (9★)<br>• —<br>• — | • 全模态统一表征 / MMEB-V3 54.7<br>• 免解码高效 LLM 重排<br>• **ICLR 2025** |
| **6. AI Scientists, Peer Review & Academic AI** | • **PremiseCheck**: Efficient Fact-Checking of Human and AI Peer Reviews (`song2026premisecheck`, `2610.21046`)<br>• **Dr. Claw**: An AI Scientist Workspace for Vibe Research (`song2026dr`, `2609.00365`)<br>• **Dr. Bench**: Multidimensional Evaluation for Deep Research Agents (`yao2025dr`, `2510.02190`)<br>• **WikiGap**: Surfacing Knowledge Gaps Across Wikipedia Editions (`wang2025wikigap`, `2505.24195`)<br>• **ScholarCopilot**: Training LLMs for Academic Writing with Accurate Citations (`wang2025scholarcopilot`, `2504.00824`)<br>• **IntentionReasoner** (`2508.20151`) | • `OpenLAIR/PremiseCheck` (7★)<br>• `OpenLAIR/dr-claw` (1,217★)<br>• —<br>• `reacher-z/WikiGap` (1★)<br>• —<br>• — | • 含 ReviewFact 基准，1/4 成本媲美前沿 LLM<br>• **EMNLP 2026 System Demo**<br>• Deep Research Agent 多维评测<br>• 跨语言知识鸿沟评测<br>• 学术写作精准引文生成 |

*(附录长尾论文：医学图像融合 `zhou2024edge` IEEE BIBM'24、`zhou2022attention` `2212.04661`；发型推荐数据集 `chen2021celebhair` KSEM'21。)*

---

## Part 1：自有高权重资产内链导流方案（Internal Link Equity Plan）

> **核心优势**：**0 审核拒绝率、100% 自主可控、瞬间生效**。`reacher-z` 个人名下公开仓库已累计 **6,000+★**，加上联合主导的组织仓库（`TIGER-AI-Lab` / `OpenLAIR` 等）另计 **4,200+★**，构成超过 **10,200★** 的自有高 PageRank 权重矩阵。
> **设计原则**：顺应各仓库现有视觉风格与内容边界，**严禁破坏头部高转化横幅**（如 `Awesome-REA` / `Awesome-CUA` 顶部已有的 `WebsiteBench` & `ClawBench` 展示栏），优先采用语义强相关的页脚/引用栏/个人简介与 `llms.txt` 链式发现。

### 1.1 自有资产权重总览（实测数据，2026-12-24）

| 优先级 | 仓库 / 站点 | 实测 Stars | 归属 | 推荐植入位置 | 预期价值 |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **T0** | [`reacher-z/Awesome-REA`](https://github.com/reacher-z/Awesome-REA) (`awesomerea.org`) | **4,231★** | 完全自有 | `## About` 页脚（`AI Can What?` 段落正下方） | 全站最高 GitHub 外链权重；自然承接学术引用需求 |
| **T0** | [`reacher-z/Awesome-CUA`](https://github.com/reacher-z/Awesome-CUA) (`awesomecua.com`) | **1,633★** | 完全自有 | ① `## Data & Citations` 引用段落<br>② `## About` 页脚（已收录全部 5 篇 CUA 论文！） | **主题契合度最高**；实测仓库已含 `WebsiteBench`(13处)/`ClawBench`(24处)/`WebHarbor`(5处)/`WebWorld`(8处)/`Workflow-gym`(3处) |
| **T0** | [`reacher-z/reacher-z`](https://github.com/reacher-z/reacher-z)（GitHub Profile） | 1★（152 Followers） | 完全自有 | ① 顶部 Badge 行<br>② Research Guides 下方导航行 | 所有点击作者头像的开发者与研究者必经入口 |
| **T0** | [`yuxuan.world`](https://yuxuan.world)（`reacher-z/my-homepage` & `reacher-z.github.io`） | 个人主站 | 完全自有 | ① `/llms.txt` 的 `## Core pages`<br>② `/publications.html` 搜索栏上方操作区 | 打通 **AI 爬虫 / Coding Agent 链式发现**（`yuxuan.world/llms.txt` → `citation/llms.txt`）与人类研究者一键复制 BibTeX |
| **T1** | [`reacher-z/HarnessBench`](https://github.com/reacher-z/HarnessBench) | **69★** | 完全自有 | `## Support HarnessBench` 上方新增 `## Citation & Related Work` | Agent Harness 研究者高频访问，直接导流 `ClawBench`/`HarnessDev`/`RewardHarness` |
| **T1** | [`reacher-z/vidground`](https://github.com/reacher-z/vidground) | **51★** | 完全自有 | `## Citation` BibTeX 代码块正下方 1 行补充 | 精准承接正在复制 BibTeX 的高意向引用用户 |
| **T1** | [`reacher-z/gpu-monitor`](https://github.com/reacher-z/gpu-monitor) | **20★** | 完全自有 | `## Author` 链接栏追加 1 项 | ML Infra / 训练工程师精准流量 |
| **T2** | 长尾自有库：`Awesome-Jev` (**8★**), `GraphEngineering` (**7★**), `CelebHair` (**4★**), `AI-Can-What` (**1★**, `aicanwhat.com`), `WikiGap` (**1★**), `REA-bench` (**1★**) | 22★ 合计 | 完全自有 | 各自 README `## Citation` / `## About` 页脚 | 长尾关键词（System 1 / Jev / Graph IR / WikiGap）覆盖；注：`open-rsi`(4★) 与 `HarnessFactory`(3★) 待审计公开后再补链 |
| **Bonus** | 联合主导组织大库：`TIGER-AI-Lab/ClawBench` (**1,441★**), `OpenLAIR/dr-claw` (**1,217★**), `TIGER-AI-Lab/WebsiteBench` (**1,204★**), `TIGER-AI-Lab/RewardHarness` (**109★**), `OpenLAIR/OpenSkill` (**106★**), `aiming-lab/WebHarbor` (**81★**), `TIGER-AI-Lab/VideoScore2` (**62★**), `XMUDeepLIT/EvoMemState` (**37★**), `OpenLAIR/lev` (**30★**) | **4,287★** 合计 | 合作组织 | 经合作者同意后，在 `## Citation` 下方加 1 行轻量说明 | 高星论文官方库自带极高学术搜索权重，注意保持克制（仅限引文工具定位） |

---

### 1.2 即插即用 Markdown / HTML 片段（严格匹配各库现有结构）

#### ① `reacher-z/Awesome-CUA`（1,633★）
- **位置 A**：在 README 的 `BibTeX` / `CSL JSON` 下载说明段落之后（实测第 244 行附近），补充作者 CUA/Agent 系列论文的机器可读引文索引：
```markdown
- [Maintainer's Agent & CUA Citation Hub](https://reacher-z.github.io/citation/) ([GitHub](https://github.com/reacher-z/citation)) — Verified BibTeX, CSL-JSON, and `llms.txt` index covering related CUA & agent papers including *WebsiteBench*, *ClawBench*, *WebHarbor*, *WebWorld*, and *Workflow-gym*.
```
- **位置 B**：在 README 底部 `## About` / 维护者页脚加入一句自然交叉引用（与现有 `Awesome-REA` 风格一致）：
```markdown
Maintained by [Yuxuan Zhang](https://yuxuan.world). For verified BibTeX and machine-readable metadata across all related agent, benchmark, and post-training papers, see the [Citation Hub](https://reacher-z.github.io/citation/) ([`reacher-z/citation`](https://github.com/reacher-z/citation)).
```

#### ② `reacher-z/Awesome-REA`（4,231★）
- **位置**：README 底部 `## About` 中 `For AI-built software and agent training or evaluation resources, explore AI Can What?...`（实测第 485 行）正下方追加 1 行：
```markdown
For verified BibTeX, CSL-JSON, and agent-readable citation metadata across the maintainer's research on AI agents, benchmarks, and post-training, see [Yuxuan Zhang's Citation Hub](https://reacher-z.github.io/citation/) ([`reacher-z/citation`](https://github.com/reacher-z/citation)).
```

#### ③ `reacher-z/reacher-z`（GitHub Profile README）
- **位置 A**：顶部 Badge 行（紧跟 Google Scholar Badge 之后）增加 1 枚统一样式的 Shields Badge：
```markdown
[![Citation Hub](https://img.shields.io/badge/BibTeX-Citation%20Hub-0A84FF?style=flat&logo=latex&logoColor=white)](https://reacher-z.github.io/citation/)
```
- **位置 B**：替换 Research Guides 表格下方的现有导航行（实测原文为 `[All publications and citation materials](https://yuxuan.world/publications/) · [Research program](https://yuxuan.world/research/)`）：
```markdown
[All publications](https://yuxuan.world/publications/) · [Verified BibTeX & Citation Hub (`reacher-z/citation`)](https://reacher-z.github.io/citation/) · [Research program](https://yuxuan.world/research/)
```

#### ④ `yuxuan.world`（`reacher-z/my-homepage` → 同步至 `reacher-z.github.io`）
- **位置 A — `llms.txt`（`## Core pages` 内，紧跟 `Publications` 之后）**：实现 AI Agent 跨站链式发现：
```markdown
- [Citation Hub (BibTeX & Agent Index)](https://reacher-z.github.io/citation/): Canonical BibTeX (`CITEME.bib`), CSL-JSON, and topic-clustered citation metadata for all 50 papers ([llms.txt](https://reacher-z.github.io/citation/llms.txt), [GitHub](https://github.com/reacher-z/citation)).
```
- **位置 B — `publications.html`（`pub-head-top` 标题栏下方加 1 组轻量按钮）**：
```html
<p class="pub-head-links small text-muted mb-2">
  Need copy-paste BibTeX or machine-readable metadata?
  <a href="https://reacher-z.github.io/citation/" rel="noopener">Open Citation Hub</a> ·
  <a href="https://github.com/reacher-z/citation/blob/main/CITEME.bib" rel="noopener">Download <code>CITEME.bib</code></a> ·
  <a href="https://reacher-z.github.io/citation/llms.txt" rel="noopener"><code>llms.txt</code></a>
</p>
```

#### ⑤ `reacher-z/HarnessBench`（69★）
- **位置**：`## Support HarnessBench` 正上方新增小节：
```markdown
## Citation & Related Agent Research

If you use HarnessBench or compare harnesses alongside our companion benchmarks (*ClawBench*, *WebsiteBench*, *HarnessDev*, *RewardHarness*), verified BibTeX entries for all related papers are maintained in the [Citation Hub](https://reacher-z.github.io/citation/) ([`reacher-z/citation`](https://github.com/reacher-z/citation)).
```

#### ⑥ `reacher-z/vidground`（51★）
- **位置**：`## Citation` 中 BibTeX 代码块下方追加 1 句：
```markdown
For related multimodal post-training and agent evaluation papers (including *VideoScore2*, *VGI-BENCH*, *EmoReward*, and *LongBanana*), browse verified BibTeX entries at the [Citation Hub](https://reacher-z.github.io/citation/) ([`reacher-z/citation`](https://github.com/reacher-z/citation)).
```

#### ⑦ `reacher-z/gpu-monitor`（20★）
- **位置**：`## Author` 链接行（实测原文 `[Homepage](...) · [Google Scholar](...) · [Twitter/X](...) · [GitHub](...)`）追加 1 项：
```markdown
[Homepage](https://yuxuan.world/) · [Publications & BibTeX](https://reacher-z.github.io/citation/) · [Google Scholar](https://scholar.google.com/citations?user=CTY_8xgAAAAJ) · [Twitter/X](https://x.com/ReacherZhang) · [GitHub](https://github.com/reacher-z)
```

#### ⑧ 其他长尾自有库（`Awesome-Jev` / `GraphEngineering` / `AI-Can-What` / `WikiGap` / `REA-bench` / `CelebHair`）
- 统一在各自 README 末尾 `## About` 或 `## Citation` 尾部追加一行标准签名：
```markdown
> Maintainer's full bibliography & verified BibTeX hub (50 papers): [reacher-z.github.io/citation](https://reacher-z.github.io/citation/) · [`reacher-z/citation`](https://github.com/reacher-z/citation)
```

---

## Part 2：外部高星 Awesome-List PR 精选矩阵（26 个实测真实活跃仓库）

> **调研方法**：所有仓库均在 2026-12-24 通过 `gh api /repos/{owner}/{repo}` 实时验证 Star 数、`pushed_at`（**以真实代码提交时间为准，而非容易虚高的 `updated_at`**）、Open Issues 积压度、是否归档，并**全量对照了 `reacher-z` 历史外部 PR 记录与目标仓库当前 `README.md` 文本**，避免重复提交！

### 2.1 严格反垃圾 PR 纪律（Anti-Spam & 高合并率守则）

1. **绝不向论文 Awesome-List 单独推广 `reacher-z/citation`**：论文类 Awesome-List 的维护者只接收具体学术论文/开源框架，直接提交个人引文合集会被判定为广告并拉黑。**正确姿势**：用具体高相关论文（带 arXiv + 官方代码/项目页）做实质贡献；仅在 PR 正文末尾礼貌附注一句“Verified BibTeX is also indexed at `reacher-z/citation` if helpful”（切勿硬塞进目标 README 的条目正文中）。
2. **单 PR 严控 1–3 篇最匹配论文**：严格服从目标仓库的分类粒度（如 `VoltAgent/awesome-ai-agent-papers` 习惯单篇 PR；综述表类仓库可一次补齐同小节的 2 篇高相关论文）。
3. **先查重、不撞车**：若 `reacher-z` 在该仓库已有 **Open PR**（下表已全部标出），**必须等前一个 PR 合并或关闭后再提下一篇**，切忌同一仓库同时挂多个 PR。
4. **100% 遵循目标仓库格式**：包括 YAML Schema（如 OSU-NLP）、Badge 写法、表格列数、按日期倒序或字母排序规则，以及维护者要求的生成脚本（如 `bash scripts/update_repo.sh`）。
5. **控制节奏**：每周向不同维护者提交不超过 **3–4 个高质量 PR**，优先打 `pushed_at` 在近 2 周内且 `open_issues < 15` 的高频响应仓库（历史实测合并率最高）。

### 2.2 六大主题 26 个已核验目标仓库矩阵

| # | 主题分类 | 仓库（点击直达） | 实测 Stars | 最近提交 (`pushed_at`) | Open Issues | 查重状态（已收录 / Open PR） | 推荐新提交的 `CITEME.bib` 匹配论文（1–3 篇） | 优先级 & 提交方式 |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| 1 | **Agent & Harness** | [`ai-boost/awesome-harness-engineering`](https://github.com/ai-boost/awesome-harness-engineering) | **5,429★** | 2026-12-24 | 304 | 已收 `HarnessDev` | `zhang2026websitebench` (**WebsiteBench**), `zhang2026rewardharness` (**RewardHarness**), `reacher-z/HarnessBench` | **P0** · README PR（分析型 bullet 格式） |
| 2 | **Agent & Harness** | [`zjunlp/LLMAgentPapers`](https://github.com/zjunlp/LLMAgentPapers) | **3,154★** | 2026-12-23 | **0** | 已收 `ClawBench`, `OpenSkill`（12-20 刚合并！） | `zhang2026websitebench` (**WebsiteBench** → Benchmarks), `liang2026rege` (**ReGE**), `liang2026stoploss` (**StopLoss**) | **P0** · README PR（编号列表格式，极快响应） |
| 3 | **Agent & Harness** | [`VoltAgent/awesome-ai-agent-papers`](https://github.com/VoltAgent/awesome-ai-agent-papers) | **1,952★** | 2026-12-22 | **7** | 已收 `ClawBench`, `RewardHarness`, `WebHarbor`；`IQuest-Q1` Open PR 中 | 等 `IQuest-Q1` 合并后提：`zhang2026websitebench` (**WebsiteBench**), `liang2026rege` (**ReGE**) | **P0** · 单篇表格 PR（带 arXiv badge） |
| 4 | **Agent & Harness** | [`IAAR-Shanghai/Awesome-AI-Memory`](https://github.com/IAAR-Shanghai/Awesome-AI-Memory) | **1,344★** | 2026-12-21 | 32 | 均未收录 | `xiang2026evomemstate` (**EvoMemState**), `liang2026rege` (**ReGE**) | **P0** · README PR |
| 5 | **Agent & Harness** | [`yxf203/Awesome-Efficient-Agents`](https://github.com/yxf203/Awesome-Efficient-Agents) | **325★** | 2026-12-18 | **4** | 已合并 `Harnessing LLMs as Agents` | `liang2026stoploss` (**StopLoss**), `liang2026rege` (**ReGE**) | **P1** · README PR（高效 Agent 强匹配） |
| 6 | **Agent & Harness** | [`zhangxjohn/LLM-Agent-Benchmark-List`](https://github.com/zhangxjohn/LLM-Agent-Benchmark-List) | **176★** | 2026-12-21 | **7** | 已收 `ClawBench`, `Dr. Bench`（12-18 刚合并！） | `zhang2026websitebench` (**WebsiteBench**), `zhu2026workflow` (**Workflow-gym**), `zhu2026startupbench` (**StartupBench**) | **P1** · README PR |
| 7 | **Agent & Harness** | [`Asaf-Yehudai/LLM-Agent-Evaluation-Survey`](https://github.com/Asaf-Yehudai/LLM-Agent-Evaluation-Survey) | **116★** | 2026-12-18 | **1** | 已合并 `Dr. Bench` & `Harnessing LLMs as Agents` | `zhang2026websitebench` (**WebsiteBench**), `zhu2026workflow` (**Workflow-gym**) | **P1** · README PR（极高合并率） |
| 8 | **GUI / Web Agents** | [`steel-dev/awesome-web-agents`](https://github.com/steel-dev/awesome-web-agents) | **1,636★** | 2026-11-10 | 164 | `WebHarbor` Open PR 中 | 等当前 PR 处理后提：`zhang2026websitebench` (**WebsiteBench**), `zhang2026clawbench` (**ClawBench**) | **P1** · README PR（注意积压，勿重复） |
| 9 | **GUI / Web Agents** | [`OSU-NLP-Group/GUI-Agents-Paper-List`](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | **946★** | 2026-12-21 | **1** | 已收 `ClawBench`, `WebHarbor`, `Workflow-gym` | `zhang2026websitebench` (**WebsiteBench**), `wu2026webworld` (**WebWorld**, EMNLP'26) | **P0** · 编辑 `papers.yaml` + 跑脚本 PR（附独立 Web 检索站！） |
| 10 | **GUI / Web Agents** | [`ZJU-REAL/Awesome-GUI-Agents`](https://github.com/ZJU-REAL/Awesome-GUI-Agents) | **474★** | 2026-12-24 | **3** | 已收 `WebsiteBench`, `ClawBench`, `WebHarbor` | `wu2026webworld` (**WebWorld** → *World Model for GUI Agents*), `zhu2026workflow` (**Workflow-gym** → *GUI Navigation Benchmark*) | **P0** · README PR（当日活跃，完美缺口） |
| 11 | **Self-Evolving & RL** | [`mbzuai-oryx/Awesome-LLM-Post-training`](https://github.com/mbzuai-oryx/Awesome-LLM-Post-training) | **2,608★** | 2026-09-05 | 32 | 均未收录 | `zhang2026rewardharness` (**RewardHarness**), `zhang2026watch` (**Watch Before You Answer**), `luo2026learning` (**d-OPSD**, NeurIPS'26) | **P1** · README 表格 PR |
| 12 | **Self-Evolving & RL** | [`thinkwee/AgentsMeetRL`](https://github.com/thinkwee/AgentsMeetRL) | **1,924★** | 2026-12-23 | **0** | 已收 `WebHarbor` | `zhang2026rewardharness` (**RewardHarness**), `yan2026openskill` (**OpenSkill**), `xiang2026evomemstate` (**EvoMemState**) *(均带公开 GitHub 仓库)* | **P0** · 表格 PR（`Self-Evolution` / `Memory`，0 积压！） |
| 13 | **Self-Evolving & RL** | [`wkqdzkd/Awesome-Reliable-Self-Evolving-Agents`](https://github.com/wkqdzkd/Awesome-Reliable-Self-Evolving-Agents) | **616★** | 2026-12-22 | **3** | 已收 `RewardHarness`, `OpenSkill` | `wu2026modularrsi` (**ModularRSI**), `wu2026harnessdev` (**HarnessDev**), `liang2026stoploss` (**StopLoss**) *(次波再补 `RSI-Master`/`Aspire`/`S3Gym`)* | **P0** · 列表 PR（官方明确欢迎 PR 并记入 What's New！） |
| 14 | **Self-Evolving & RL** | [`XMUDeepLIT/Awesome-Self-Evolving-Agents`](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) | **506★** | 2026-12-11 | 10 | 已收 `RewardHarness`, `HarnessDev`, `Aspire`, `S3Gym`, `OpenSkill` | `xiang2026evomemstate` (**EvoMemState** — 本仓库正是合作者实验室！), `wu2026modularrsi` (**ModularRSI**), `du2026rsi` (**RSI-Master**) | **P0** · 极高亲和度 PR |
| 15 | **Self-Evolving & RL** | [`EvoMap/awesome-agent-evolution`](https://github.com/EvoMap/awesome-agent-evolution) | **257★** | 2026-12-23 | **8** | 已合并 `Aspire`；`S3Gym` Open PR 中 | 等 `S3Gym` 合并后提：`wu2026modularrsi` (**ModularRSI**), `liang2026rege` (**ReGE**) | **P1** · README PR |
| 16 | **Multimodal / Video** | [`MiG-NJU/Awesome-Multimodal-Large-Language-Models`](https://github.com/MiG-NJU/Awesome-Multimodal-Large-Language-Models) | **18,099★** | 2026-12-13 | 132 | 均未收录 | `cao2026longbanana` (**LongBanana**, NeurIPS'26), `lu2026omni2vec` (**Omni2Vec**), `zhang2026watch` (**Watch Before You Answer**) | **P1** · 超高星大库，精选 2 篇顶会/开源力作 |
| 17 | **Multimodal / Video** | [`yoloytang/Awesome-LLMs-for-Video-Understanding`](https://github.com/yoloytang/Awesome-LLMs-for-Video-Understanding) | **3,310★** | 2026-12-08 | 16 | 已收 `Watch Before You Answer`；`MedClaw` Open PR 中 | 等 `MedClaw` PR 处理后评估是否补充 `he2025videoscore2` (**VideoScore2**) | **P2** · 暂缓（已有 Open PR） |
| 18 | **Multimodal / Video** | [`Yutong-Zhou-cv/Awesome-Text-to-Image`](https://github.com/Yutong-Zhou-cv/Awesome-Text-to-Image) | **2,444★** | 2026-11-03 | **3** | 均未收录 | `cao2026longbanana` (**LongBanana**, NeurIPS'26), `zhang2026and` (**Structured Defect Grounding**, NeurIPS'26) | **P0** · 2 篇 NeurIPS'26 顶会，说服力极强 |
| 19 | **Multimodal / Video** | [`AlonzoLeeeooo/awesome-video-generation`](https://github.com/AlonzoLeeeooo/awesome-video-generation) | **796★** | 2026-12-15 | **3** | 均未收录 | `zheng2026emoreward` (**EmoReward**), `he2026vgi` (**VGI-BENCH**, EMNLP'26), `he2025videoscore2` (**VideoScore2**) | **P0** · 低积压高活跃，完美补齐 2026 栏 |
| 20 | **Multimodal / Video** | [`people-robots/Awesome-Video-Generation-Post-Training`](https://github.com/people-robots/Awesome-Video-Generation-Post-Training) | **217★** | 2026-12-20 | **1** | 已合并 `VGI-Bench`、已含 `VideoScore2` | `zheng2026emoreward` (**EmoReward** → `### arXiv Papers`，精准契合视频生成 RL 后训练！) | **P0** · 表格 PR（TMLR 综述库，1 周内必审） |
| 21 | **Retrieval / IR** | [`ict-bigdatalab/awesome-pretrained-models-for-information-retrieval`](https://github.com/ict-bigdatalab/awesome-pretrained-models-for-information-retrieval) | **680★** | 2026-10-25 | **3** | `CompRank` Open PR 中 | 等 `CompRank` 合并后提：`lu2026omni2vec` (**Omni2Vec** — 全模态检索) | **P2** · 暂缓（已有 Open PR） |
| 22 | **AI Scientist / Acad.** | [`Leey21/awesome-ai-research-writing`](https://github.com/Leey21/awesome-ai-research-writing) | **36,937★** | 2026-08-19 | 21 | 需先人工复核是否已收 | `wang2025scholarcopilot` (**ScholarCopilot**), `song2026dr` (**Dr. Claw**, EMNLP'26 Demo), `song2026premisecheck` (**PremiseCheck**) | **P1** · 超大流量学术写作库，优先提工具性最强的 `Dr. Claw` + `ScholarCopilot` |
| 23 | **AI Scientist / Acad.** | [`worldbench/awesome-ai-auto-research`](https://github.com/worldbench/awesome-ai-auto-research) | **593★** | 2026-12-22 | **1** | 已收 `Dr. Claw`, `PremiseCheck`, `ScholarCopilot` | `yao2025dr` (**Dr. Bench**), `du2026rsi` (**RSI-Master**) | **P0** · 表格 PR（极活跃，刚合并过 `Dr. Claw`） |
| 24 | **AI Scientist / Acad.** | [`openags/Awesome-AI-Scientist-Papers`](https://github.com/openags/Awesome-AI-Scientist-Papers) | **182★** | 2026-12-21 | **2** | 已收 `Dr. Claw`（12-16 合并）, `ScholarCopilot` | `song2026premisecheck` (**PremiseCheck**), `yao2025dr` (**Dr. Bench**) | **P1** · README PR |
| 25 | **AI Scientist / Acad.** | [`Omni-Scientist/Awesome-AI-Scientist`](https://github.com/Omni-Scientist/Awesome-AI-Scientist) | **94★** | 2026-12-24 | **2** | 已收 `Dr. Claw`, `ScholarCopilot`, `Dr. Bench` | `song2026premisecheck` (**PremiseCheck**), `du2026rsi` (**RSI-Master**) | **P1** · README PR（当日活跃） |
| 26 | **`llms.txt` / MCP / Skills** | [`thedaviddias/llms-txt-hub`](https://github.com/thedaviddias/llms-txt-hub) (**939★**, pushed `12-24`)<br>[`SecretiveShell/Awesome-llms-txt`](https://github.com/SecretiveShell/Awesome-llms-txt) (**116★**, pushed `12-18`)<br>[`punkpeye/awesome-mcp-servers`](https://github.com/punkpeye/awesome-mcp-servers) (**99,558★**, pushed `12-23`)<br>[`heilcheng/awesome-agent-skills`](https://github.com/heilcheng/awesome-agent-skills) (**6,532★**, pushed `12-24`)<br>[`neverbiasu/awesome-research-skills`](https://github.com/neverbiasu/awesome-research-skills) (**34★**, pushed `12-21`) | 合计 **107K+★** | 2026-12-18 ~ 12-24 | — | 均未收录 | 直接提交 **`reacher-z/citation` 本身**：① `/llms.txt` 站点；② 轻量 Citation MCP Server；③ 学术引用检索 `SKILL.md` | **P0** · 见 Part 4 详细提交清单 |

> **排雷备忘（已排查并主动避开/暂缓的低效仓库）**：
> - `showlab/Awesome-GUI-Agent` (1,227★, pushed `2025-08-17`)、`ANative-Lab/Awesome-Self-Evolving-Agents` (2,544★, pushed `2026-05-16`, 72 open issues)、`opendilab/awesome-RLHF` (4,438★, pushed `2026-05-20`)、`ranpox/awesome-computer-use` (593★, pushed `2026-04-15`, 85 open issues) 均已超过半年未维护或积压严重，投入产出比低，不作为首选。
> - `ziqihuangg/Awesome-Evaluation-of-Visual-Generation` (472★)、`HKUST-LongGroup/Awesome-MLLM-Benchmarks` (174★)、`formula12/Awesome-Peer-Review` (9★) 已有 `reacher-z` 近期 Open PR（`LongBanana` / `RewardHarness` / `PremiseCheck`），无需重复提交。

---

## Part 3：6 套即用型英文 PR 模板（严格匹配目标仓库真实语法）

> 以下 6 套模板（另附 `llms-txt-hub` `.mdx` 模板）均经实测拉取目标仓库 `README.md` / `papers.yaml` 源码核对，直接复制即可提 PR。

---

### PR 模板 1：GUI / Web Agents（YAML Schema 规范）
- **目标仓库**：`OSU-NLP-Group/GUI-Agents-Paper-List`（946★ · pushed `2026-12-21` · 1 open issue）
- **目标文件**：`papers.yaml`（编辑后本地运行 `bash scripts/update_repo.sh` 自动同步 README 与 Web 检索站）
- **PR Title**：`Add WebsiteBench (arXiv:2612.39766) and WebWorld (EMNLP 2026)`
- **PR Body**：
```markdown
Hi maintainers,

Thank you for maintaining this well-structured GUI agent paper list and interactive web explorer! Since *ClawBench*, *WebHarbor*, and *Workflow-gym* are already indexed, I'd like to contribute two recent web/browser agent papers that fit the Web environment category:

1. **WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?** ([arXiv:2612.39766](https://arxiv.org/abs/2612.39766), Dec 2026) — A benchmark of 70 expert-built full-stack websites with 46,916 hidden tests evaluating whether browser-exploring AI agents can reconstruct websites without source-code access.
2. **WebWorld: The Browser as a World Model for Self-Improving Web Code** ([arXiv:2608.30530](https://arxiv.org/abs/2608.30530), EMNLP 2026 Main) — Uses the browser as an interactive world model for self-improving web code generation.

Both entries follow the `papers.yaml` schema and `bash scripts/update_repo.sh` has been run to regenerate the site and README diffs. (If helpful for BibTeX verification, canonical BibTeX entries for these papers are also mirrored at https://reacher-z.github.io/citation/.)

Happy to adjust any tags or TLDR wording. Thanks!
```
- **Exact Entry Snippet（追加到 `papers.yaml` 顶部）**：
```yaml
- title: 'WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?'
  link: https://arxiv.org/abs/2612.39766
  authors:
  - Yuxuan Zhang
  - Yiwen Xie
  - Haoxiang Cao
  - Shaoyong Li
  - Hao Zhang
  - Kelsey R. Allen
  institutions:
  - UBC
  - Vector Institute
  - University of Waterloo
  date: '2026-12-23'
  publisher: arXiv
  envs:
  - Web
  keywords:
  - WebsiteBench
  - benchmark
  - browser exploration
  - web reconstruction
  - full-stack web
  tldr: |-
    Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites with 46,916 hidden tests where agents explore a live reference site via browser and build an offline replica without source access. Across eight frontier models, overall pass rates range from 7.3% to 26.1%, with agents failing to reproduce 89.7% of explored stateful workflows. Project page: https://website-bench.com/ · Code: https://github.com/TIGER-AI-Lab/WebsiteBench
  arxiv_id: '2612.39766'

- title: 'WebWorld: The Browser as a World Model for Self-Improving Web Code'
  link: https://arxiv.org/abs/2608.30530
  authors:
  - Jiajun Wu
  - Jian Yang
  - Yaxin Du
  - Wei Zhang
  - Haowen Wang
  - Junhang Cheng
  - Yuxuan Zhang
  - Tuney Zheng
  - Xianglong Liu
  - Ming Zhou
  institutions:
  - Beihang University
  - UBC
  date: '2026-08-30'
  publisher: EMNLP 2026
  envs:
  - Web
  keywords:
  - WebWorld
  - world model
  - self-improvement
  - web code generation
  tldr: |-
    Treats the live web browser as an interactive world model providing visual and behavioral execution feedback so agents can iteratively self-improve generated web code.
  arxiv_id: '2608.30530'
```

---

### PR 模板 2：Harness Engineering & Evals（分析型 Bullet 格式）
- **目标仓库**：`ai-boost/awesome-harness-engineering`（5,429★ · pushed `2026-12-24`）
- **目标位置**：`README.md` → `## ✅ Evals & Verification`（实测 `HarnessDev` 已在库中，补充缺失的 `WebsiteBench` 与 `RewardHarness`）
- **PR Title**：`Add WebsiteBench and RewardHarness to Evals & Verification`
- **PR Body**：
```markdown
Hi maintainers,

Thanks for curating one of the clearest engineering references on agent harnesses! I noticed *HarnessDev* is already featured, and wanted to suggest two closely related evaluation/verification works under **Evals & Verification**:

- **WebsiteBench** ([arXiv:2612.39766](https://arxiv.org/abs/2612.39766), [Code](https://github.com/TIGER-AI-Lab/WebsiteBench)) — Long-horizon (16-hour) browser-exploration benchmark testing end-to-end website reconstruction against 46,916 hidden stateful tests.
- **RewardHarness** ([arXiv:2605.08703](https://arxiv.org/abs/2605.08703), COLM 2026, [Code](https://github.com/TIGER-AI-Lab/RewardHarness)) — Treats the reward verifier itself as a self-evolving agentic harness for post-training.

Both entries follow the repo's analytical bullet format (focusing on the concrete harness/eval takeaway). Verified BibTeX citations for both works are also available in our bibliography index at https://reacher-z.github.io/citation/.

Please let me know if you prefer splitting these into separate PRs or moving either item to another section!
```
- **Exact Entry Snippet（插入 `## ✅ Evals & Verification` 末尾）**：
```markdown
- [WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?](https://github.com/TIGER-AI-Lab/WebsiteBench) — Long-horizon benchmark (December 2026, [arXiv:2612.39766](https://arxiv.org/abs/2612.39766), [site](https://website-bench.com/)) giving agents 16 hours to explore 70 expert-built full-stack websites through a browser and rebuild offline replicas evaluated by 46,916 hidden stateful tests. Across eight frontier models, overall pass rates stay between 7.3% and 26.1% and agents fail to reproduce 89.7% of stateful workflows they already explored — highlighting three recurring harness failure modes: underexploration, exploration-to-implementation gaps, and premature stopping. ![Stars](https://img.shields.io/github/stars/TIGER-AI-Lab/WebsiteBench?style=flat-square&label=★&color=yellow)
- [RewardHarness: Self-Evolving Agentic Post-Training](https://github.com/TIGER-AI-Lab/RewardHarness) — COLM 2026 framework ([arXiv:2605.08703](https://arxiv.org/abs/2605.08703), [project page](https://rewardharness.com)) showing how to build and iteratively evolve an agentic reward harness for post-training when ground-truth unit tests are unavailable, turning sparse human demonstrations into structured, auditable verification signals. ![Stars](https://img.shields.io/github/stars/TIGER-AI-Lab/RewardHarness?style=flat-square&label=★&color=yellow)
```

---

### PR 模板 3：Agentic RL & Self-Evolution（GitHub Stars Badge 表格格式）
- **目标仓库**：`thinkwee/AgentsMeetRL`（1,924★ · pushed `2026-12-23` · **0 open issues**）
- **目标位置**：`README.md` → `## 🔄 Self-Evolution`（实测 `WebHarbor` 已收录，严格遵守仓库“仅收带公开开源代码的 Agentic RL 项目”准入门槛）
- **PR Title**：`Add OpenSkill, RewardHarness, and EvoMemState to Self-Evolution / Memory`
- **PR Body**：
```markdown
Hi @thinkwee,

Thank you for maintaining AgentsMeetRL and its interactive dashboard! Since `WebHarbor` is already included, I'd like to add three open-source repositories that pair multi-turn/tool-using agents with RL-driven self-evolution and memory policy learning:

1. **OpenSkill** ([OpenLAIR/OpenSkill](https://github.com/OpenLAIR/OpenSkill), [arXiv:2606.06741](https://arxiv.org/abs/2606.06741), EMNLP 2026) — Open-world self-evolution framework that synthesizes reusable agent skills and verification signals without target-task supervision.
2. **RewardHarness** ([TIGER-AI-Lab/RewardHarness](https://github.com/TIGER-AI-Lab/RewardHarness), [arXiv:2605.08703](https://arxiv.org/abs/2605.08703), COLM 2026) — Self-evolving agentic reward harness for post-training and preference optimization.
3. **EvoMemState** ([XMUDeepLIT/EvoMemState](https://github.com/XMUDeepLIT/EvoMemState), [arXiv:2611.03743](https://arxiv.org/abs/2611.03743)) — State-centric personal agent memory framework using RL-based state evolution to learn request-specific reasoning states.

All three have public GitHub repositories and match the exact table format in `README.md`. Verified BibTeX entries are also archived at https://reacher-z.github.io/citation/ if needed. Happy to adjust section placement (e.g., placing EvoMemState under `Memory` if preferred)!
```
- **Exact Entry Snippet（按日期倒序插入 `## 🔄 Self-Evolution` 表格顶部；`EvoMemState` 可同步或移至 `## Memory`）**：
```markdown
| [EvoMemState](https://github.com/XMUDeepLIT/EvoMemState) | <img src="https://img.shields.io/github/stars/XMUDeepLIT/EvoMemState?style=for-the-badge&logo=github&logoColor=white&labelColor=181717&color=ffd700" alt="Stars"> | 2026.11 | XMU (DeepLIT) | [Paper](https://arxiv.org/abs/2611.03743) | RL State Evolution |
| [OpenSkill](https://github.com/OpenLAIR/OpenSkill) | <img src="https://img.shields.io/github/stars/OpenLAIR/OpenSkill?style=for-the-badge&logo=github&logoColor=white&labelColor=181717&color=ffd700" alt="Stars"> | 2026.6 | OpenLAIR (Lehigh / UBC) | [Paper](https://arxiv.org/abs/2606.06741) | Self-Evolution / Verification |
| [RewardHarness](https://github.com/TIGER-AI-Lab/RewardHarness) | <img src="https://img.shields.io/github/stars/TIGER-AI-Lab/RewardHarness?style=for-the-badge&logo=github&logoColor=white&labelColor=181717&color=ffd700" alt="Stars"> | 2026.5 | TIGER-AI-Lab | [Paper](https://arxiv.org/abs/2605.08703) | Agentic Post-Training |
```

---

### PR 模板 4：Reliable Self-Evolving Agents（紧凑论文列表格式）
- **目标仓库**：`wkqdzkd/Awesome-Reliable-Self-Evolving-Agents`（616★ · pushed `2026-12-22` · 3 open issues）
- **目标位置**：`README.md` 对应 Harness / Self-Improvement / Reliability 章节（实测 `RewardHarness` 与 `OpenSkill` 已收录，避免重复）
- **PR Title**：`Add ModularRSI, HarnessDev, and StopLoss (2026)`
- **PR Body**：
```markdown
Hi maintainers,

Thanks for keeping this survey catalog so actively updated! Since *RewardHarness* and *OpenSkill* are already listed, I'd like to suggest three recent papers directly addressing harness self-improvement and execution reliability:

- **ModularRSI** ([arXiv:2609.14857](https://arxiv.org/abs/2609.14857)) — Modular and generalizable recursive harness self-improvement.
- **HarnessDev** ([arXiv:2609.01437](https://arxiv.org/abs/2609.01437), [Project Page](https://self-developing-agents.github.io/)) — Evaluates whether LLMs can autonomously create and evolve their own agent harness.
- **StopLoss** ([arXiv:2610.25525](https://arxiv.org/abs/2610.25525)) — Outcome-trained lightweight monitor that predicts coding-agent failure early and aborts doomed runs, cutting cost per retained solve by up to 48% while retaining 99% of successes.

Formatted to match the existing entry style. (Canonical BibTeX metadata is also maintained at https://reacher-z.github.io/citation/.) Happy to move any paper to a different subsection per your taxonomy.
```
- **Exact Entry Snippet（严格匹配实测 `- **\`arXiv 2026\`** ...` 样式）**：
```markdown
- **`arXiv 2026`** HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness? [[paper](https://arxiv.org/abs/2609.01437)] [[website](https://self-developing-agents.github.io/)]
- **`arXiv 2026`** ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement. [[paper](https://arxiv.org/abs/2609.14857)]
- **`arXiv 2026`** StopLoss: Teaching Agents to Predict Failure and Stop Early. [[paper](https://arxiv.org/abs/2610.25525)]
```

---

### PR 模板 5：Video Generation Post-Training & RL（TMLR 综述表格格式）
- **目标仓库**：`people-robots/Awesome-Video-Generation-Post-Training`（217★ · pushed `2026-12-20` · **1 open issue**，刚于 12-16 合并过 `VGI-Bench`！）
- **目标位置**：`README.md` → `### arXiv Papers` 表格顶部
- **PR Title**：`Add EmoReward (arXiv:2611.06518) to arXiv Papers`
- **PR Body**：
```markdown
Hi maintainers,

Thanks for merging our earlier PR for *VGI-Bench*! We'd like to contribute one more directly relevant video generation post-training paper:

- **EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL** ([arXiv:2611.06518](https://arxiv.org/abs/2611.06518), [Project Page](https://emoreward-project.github.io/)) — Introduces Reflective Reward Gating and RewardMemory to adaptively calibrate multi-reward weights across training runs for GRPO-based emotional video generation (evaluated on HunyuanVideo 1.5, plus transfer to SD 3.5 and FLUX).

Formatted to match the `### arXiv Papers` table. Verified BibTeX is also available at https://reacher-z.github.io/citation/. Thanks again!
```
- **Exact Entry Snippet（插入 `### arXiv Papers` 表格第一行）**：
```markdown
| ![arXiv](https://img.shields.io/badge/arXiv-red) EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL | 2026 | [Paper](https://arxiv.org/abs/2611.06518) · [Website](https://emoreward-project.github.io/) |
```

> **顺手可复用至 `AlonzoLeeeooo/awesome-video-generation`（796★ · pushed `2026-12-15`）**：该库 `EmoReward`、`VGI-BENCH`、`VideoScore2` 均未收录，可另开 1 个 PR 将 `EmoReward`（`2611.06518`）与 `VGI-BENCH`（`2608.19583`，EMNLP 2026）提交至 `## Text-to-Video Generation` → `Year 2026`。

---

### PR 模板 6：AI Scientist / Auto-Research（Badge 表格格式）+ 附赠 `llms-txt-hub` `.mdx` 模板
- **目标仓库**：`worldbench/awesome-ai-auto-research`（593★ · pushed `2026-12-22` · **1 open issue**，已收 `Dr. Claw`, `PremiseCheck`, `ScholarCopilot`）
- **目标位置**：`README.md` → 对应 Evaluation / Autonomous Experimentation 表格
- **PR Title**：`Add Dr. Bench and RSI-Master`
- **PR Body**：
```markdown
Hi maintainers,

Thank you for maintaining this comprehensive AI Auto-Research survey repository and for including *Dr. Claw*, *PremiseCheck*, and *ScholarCopilot*! I'd like to add two complementary papers from our group covering deep-research evaluation and structured autonomous experimentation:

- **Dr. Bench** ([arXiv:2510.02190](https://arxiv.org/abs/2510.02190)) — Multidimensional evaluation benchmark for deep research agents, spanning factual accuracy from short answers to full research reports.
- **RSI-Master** ([arXiv:2609.35561](https://arxiv.org/abs/2609.35561)) — Structures iterative scientific experiments to guide autonomous model improvement.

Both rows match the existing badge-table formatting. Canonical BibTeX entries are also indexed at https://reacher-z.github.io/citation/. Happy to adjust table placement as needed!
```
- **Exact Entry Snippet（严格匹配实测 `| \`Name\` | [![arXiv]...]... |` 表格列）**：
```markdown
| `RSI-Master` | [![arXiv](https://img.shields.io/badge/arXiv-2609.35561-b31b1b?style=flat-square&logo=arxiv)](https://arxiv.org/abs/2609.35561)<br>RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement | arXiv '26 | - | - |
| `Dr. Bench` | [![arXiv](https://img.shields.io/badge/arXiv-2510.02190-b31b1b?style=flat-square&logo=arxiv)](https://arxiv.org/abs/2510.02190)<br>Dr. Bench: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports | arXiv '25 | - | - |
```

#### 附赠模板 6B：`thedaviddias/llms-txt-hub`（939★）新增站点 `.mdx` PR
- **目标文件路径**：`packages/content/data/websites/reacher-z-citation-llms-txt.mdx`
- **PR Title**：`Add Yuxuan Zhang Citation Hub (reacher-z.github.io/citation)`
- **Exact File Content（严格匹配实测 `02ai-dev-llms-txt.mdx` Frontmatter）**：
```mdx
---
name: 'Yuxuan Zhang Citation Hub'
description: 'Verified BibTeX, CSL-JSON, and structured metadata hub for 50 research papers on AI agents, GUI/web benchmarks, self-evolving RL, and multimodal evaluation.'
website: 'https://reacher-z.github.io/citation/'
llmsUrl: 'https://reacher-z.github.io/citation/llms.txt'
llmsFullUrl: 'https://reacher-z.github.io/citation/llms-full.txt'
category: 'ai-ml'
publishedAt: '2026-12-25'
---

# Yuxuan Zhang Citation Hub

Machine-readable bibliography and verified BibTeX index covering 50 academic papers across AI agent benchmarks (WebsiteBench, ClawBench), self-evolving agents & harnesses (RewardHarness, OpenSkill, ModularRSI), multimodal/video evaluation (LongBanana, VideoScore2, EmoReward), and AI scientist tools (Dr. Claw, PremiseCheck).
```
*(若暂未生成 `llms-full.txt`，提交前删去 `llmsFullUrl` 一行，确保所有 URL 均为 HTTP 200。)*

---

## Part 4：Agent 与 `llms.txt` 生态全量提交清单（Submission Checklist）

> 目标：让 `reacher-z/citation` 不只被人类在 GitHub 搜到，更能被 **Coding Agents（Claude Code / Codex / Cursor / OpenClaw）**、**MCP 客户端**与 **LLM 检索爬虫**原生发现并直接引用。

### 4.1 `llms.txt` 公开目录提交清单

> **前置检查**：先部署 GitHub Pages，确保 `curl -I https://reacher-z.github.io/citation/llms.txt` 返回 `HTTP/2 200` 且响应体为标准 Markdown（顺手把 `https://yuxuan.world/llms.txt` 一并检查并互链）。

| # | 目录名称 | 提交入口（核验有效） | 提交方式 | 建议填写描述 / 格式 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **llms.txt hub** (`llmstxthub.com`) | [`github.com/thedaviddias/llms-txt-hub`](https://github.com/thedaviddias/llms-txt-hub)（939★，pushed `2026-12-24`）<br>网页端：`https://llmstxthub.com/` | GitHub PR 新增 `packages/content/data/websites/reacher-z-citation-llms-txt.mdx`（见上方模板 6B） | 分类选 `ai-ml`；可同步为 `https://yuxuan.world/llms.txt` 提一个独立 `.mdx` |
| 2 | **Awesome-llms-txt**（直通 `MCP-llms-txt`！） | [`github.com/SecretiveShell/Awesome-llms-txt`](https://github.com/SecretiveShell/Awesome-llms-txt)（116★，pushed `2026-12-18`） | GitHub PR 按字母顺序向 `README.md` 追加 1–2 行 | `- [reacher-z.github.io/citation (full)](https://reacher-z.github.io/citation/llms-full.txt)`<br>`- [reacher-z.github.io/citation](https://reacher-z.github.io/citation/llms.txt)` |
| 3 | **llms.txt Directory Cloud** | `https://directory.llmstxt.cloud/` | 网页表单直接提交（Product Name + Website URL + `llms.txt` URL） | Name: `Yuxuan Zhang Citation Hub`<br>URL: `https://reacher-z.github.io/citation/`<br>llms.txt: `https://reacher-z.github.io/citation/llms.txt` |
| 4 | **llmstxt.site** | `https://llmstxt.site/`<br>源码：[`github.com/krish-adi/llmstxt-site`](https://github.com/krish-adi/llmstxt-site)（226★，注：仓库 2025-06 后更新放缓） | 网页表单或 GitHub PR（低成本兜底提交） | 同上 |

---

### 4.2 MCP Server 注册表与目录提交清单（如发布轻量 Citation MCP Server）

> **产品定位建议**：提供一个零 API Key、本地/轻量运行的只读 MCP Server（例如 `reacher-citation-mcp` / `citation-mcp`，工具函数：`search_papers(query, topic, year)`、`get_bibtex(citekey_or_arxiv)`、`list_research_clusters()`），帮助科研 Writing Agent 在撰写 Related Work 时拉取**零幻觉、经过核验的 BibTeX**。

| # | 注册表 / 目录 | 提交入口（核验有效） | 提交方式与关键要求 | 推荐顺序 |
| :-: | :--- | :--- | :--- | :---: |
| 1 | **Official MCP Registry**（核心源头！） | `https://registry.modelcontextprotocol.io/` | ① 先发包至 PyPI/npm；② 仓库根目录加 `server.json`；③ 用官方 `mcp-publisher` CLI 校验 GitHub/DNS 命名空间并发布（下游聚合站自动同步） | **第 1 步** |
| 2 | **Glama MCP Directory** | `https://glama.ai/mcp/servers` | 站内点击 **Add Server** 提交 GitHub URL；自动做安全/健康扫描并生成 `glama.ai/.../badges/score.svg`（**提 `punkpeye/awesome-mcp-servers` 的必备徽章**） | **第 2 步** |
| 3 | **mcp.so** | `https://mcp.so/`<br>关联仓库：[`github.com/chatmcp/mcpso`](https://github.com/chatmcp/mcpso)（2,130★） | 站内免费提交表单填入 GitHub Repo URL 与简介（无需购买加急） | **第 3 步** |
| 4 | **Smithery** | `https://smithery.ai/` | 站内目录提交（注：Smithery 已向 Arcade.dev 协作转型，以公开索引为主） | **第 4 步** |
| 5 | **GitHub Awesome MCP 榜单** | • [`punkpeye/awesome-mcp-servers`](https://github.com/punkpeye/awesome-mcp-servers)（**99,558★**，pushed `12-23`）<br>• [`wong2/awesome-mcp-servers`](https://github.com/wong2/awesome-mcp-servers)（4,435★）<br>• [`TensorBlock/awesome-mcp-servers`](https://github.com/TensorBlock/awesome-mcp-servers)（1,512★，pushed `12-24`） | 先拿到 Glama Badge 后按标准行格式提 PR：<br>`- [reacher-z/citation](https://github.com/reacher-z/citation) [![...](https://glama.ai/mcp/servers/reacher-z/citation/badges/score.svg)](...) 🐍 🏠 - Verified BibTeX & metadata lookup MCP server for 50 AI agent, CUA, RL, and multimodal papers.` | **第 5 步** |

---

### 4.3 PyPI 分发清单（CLI + Python API + MCP 入口合一）

- **目标平台**：`https://pypi.org/`（配置 GitHub Actions Trusted Publisher OIDC 自动发版，复用 `HarnessBench` 的 `harness-bench` 与 `ClawBench` 的 `clawbench-eval` 成熟经验）
- **建议包名**：`reacher-citation`（或与 MCP 统一命名，例如 `yuxuan-citation` / `reacher-citation-mcp`）
- **核心 Metadata Checklist**：
  - `project.urls`: `Homepage = "https://reacher-z.github.io/citation/"`, `Repository = "https://github.com/reacher-z/citation"`, `Documentation = "https://reacher-z.github.io/citation/llms.txt"`
  - `project.scripts`: 提供 `reacher-cite`（CLI 搜索/导出 BibTeX）与 `reacher-cite-mcp`（stdio MCP server 入口）
  - `keywords`: `["bibtex", "citation", "academic", "ai-agents", "mcp", "llm"]`
  - `README.md` 内直接提供 `uvx reacher-citation search "website agent"` 与 Claude Code / Cursor MCP 配置片段。

---

### 4.4 Agent Skills（`SKILL.md`）生态分发清单

> **设计建议**：在 `reacher-z/citation` 中新增 `skills/verified-bibtex-citation/SKILL.md`（含标准 YAML frontmatter `name` + `description`，引导科研 Agent 在检索作者/领域论文时拉取 `CITEME.bib` 或 JSON 元数据，杜绝编造 arXiv ID 和错误作者列表）。

| # | 平台 / 目录 | 提交入口（核验有效） | 实测入库机制与操作命令 |
| :-: | :--- | :--- | :--- |
| 1 | **skills.sh（Vercel 生态）** | `https://skills.sh/` | **无需表单或 PR！自动基于安装遥测收录**：<br>1. 将标准 `SKILL.md`（带 `name`/`description` frontmatter）推送到公开仓库 `reacher-z/citation` 的根目录或 `skills/` 目录；<br>2. 在 README 展示安装命令并在本地/团队执行安装触发索引：<br>`npx skills add reacher-z/citation`<br>3. 验证：`npx skills add reacher-z/citation --list` |
| 2 | **ClawHub（OpenClaw 官方 Skill 市场）** | `https://openclaw.ai/`（CLI 发布） | 1. 本地检查与校验：`openclaw skills check && openclaw skills lint`<br>2. 登录认证：`clawhub login`<br>3. 预演打包：`clawhub skill publish ./skills/verified-bibtex-citation --dry-run`<br>4. 正式发布：`clawhub skill publish ./skills/verified-bibtex-citation --slug verified-bibtex-citation --version 1.0.0` |
| 3 | **学术专属 Skill 榜单（最高相关度！）** | [`github.com/neverbiasu/awesome-research-skills`](https://github.com/neverbiasu/awesome-research-skills)（34★，pushed `2026-12-21`，专注 158 个科研 `SKILL.md`） | 提 PR 将 `verified-bibtex-citation` Skill 提交至 Literature / Citation Management 分类 |
| 4 | **综合高星 Skill 榜单** | • [`github.com/heilcheng/awesome-agent-skills`](https://github.com/heilcheng/awesome-agent-skills)（**6,532★**，pushed `2026-12-24`）<br>• [`github.com/sickn33/agentic-awesome-skills`](https://github.com/sickn33/agentic-awesome-skills)（**54,905★**，pushed `2026-12-24`）<br>• [`github.com/libukai/awesome-agent-skills`](https://github.com/libukai/awesome-agent-skills)（**5,259★**，pushed `2026-12-24`，中英双语） | 待 `SKILL.md` 在 `skills.sh` / ClawHub 稳定运行并具备真实示例后，按各库 `CONTRIBUTING.md` 提 PR 收录 |

---

## 执行路线图（建议 3 周节奏）

| 阶段 | 行动项 | 预期产出 |
| :--- | :--- | :--- |
| **Week 1（零摩擦内链 + 基础设施）** | ① 开启 `reacher-z/citation` GitHub Pages 与 repo metadata；<br>② 一次性落地 **Part 1** 全部自有高权重大库内链（`Awesome-REA` 4,231★ + `Awesome-CUA` 1,633★ + GitHub Profile + `yuxuan.world/llms.txt` + `HarnessBench` + `vidground` + `gpu-monitor`）；<br>③ 提交 `thedaviddias/llms-txt-hub`、`SecretiveShell/Awesome-llms-txt`、`directory.llmstxt.cloud`。 | 立即打通 **6,000+★ 自有权重内链** + 4 大 `llms.txt` 目录收录 |
| **Week 2（第一波 P0 外部高活跃 PR）** | 按每周 3–4 个节奏发出 **Part 3 模板 1–4**：<br>`OSU-NLP-Group/GUI-Agents-Paper-List`、`ai-boost/awesome-harness-engineering`、`thinkwee/AgentsMeetRL`、`wkqdzkd/Awesome-Reliable-Self-Evolving-Agents`。 | 覆盖 GUI / Harness / Agentic RL / Self-Evolution 四大主战场（累计 9,000+★ 外链曝光） |
| **Week 3（第二波 P0 PR + MCP/Skill 上架）** | ① 发出 **Part 3 模板 5–6**（`people-robots/Awesome-Video-Generation-Post-Training`、`AlonzoLeeeooo/awesome-video-generation`、`worldbench/awesome-ai-auto-research`、`ZJU-REAL/Awesome-GUI-Agents`、`XMUDeepLIT/Awesome-Self-Evolving-Agents`）；<br>② 若完成 MCP Server 与 `SKILL.md`，按 Official MCP Registry → Glama → mcp.so → `punkpeye/awesome-mcp-servers` & `skills.sh` / ClawHub 顺序上架。 | 打通多模态/科研 Agent 生态 + 进入 AI Agent 原生工具与技能分发渠道 |
