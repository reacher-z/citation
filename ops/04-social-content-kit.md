# Multi-Channel Social & Technical Content Kit (`reacher-z/citation`)

> **Owner Scope**: Multi-channel launch copy, positioning, canonical syndication templates, and 30-day rollout calendar for `https://github.com/reacher-z/citation` and `https://reacher-z.github.io/citation/`.
>
> **Pre-Publish Verification Note**: Every paper title, arXiv ID, venue, quantitative figure, script path, and endpoint below is verified directly against `data/raw_metadata.json`, `AGENTS.md`, `CITATION.cff`, `pyproject.toml`, and `hf_dataset/prepare_hf_dataset.py` (50 BibTeX entries: 46 arXiv-matched preprints + 4 conference proceedings entries, 2021–2026). Before hitting publish on each channel, confirm that GitHub Pages (`reacher-z.github.io/citation/`), the Hugging Face Dataset (`reacher-z/agentic-ai-citations`), and the Zenodo DOI release (`v1.0.0`) are live and returning HTTP 200.

---

## 0. 事实锚点速查表 (Verified Factual Anchor Sheet)

所有渠道文案统一以以下经 `data/raw_metadata.json` 核验的事实为基准，严禁夸大或编造数据：

- **维护者身份**: Yuxuan Zhang（`@ReacherZhang`，UBC PhD & Tiger Lab @ Waterloo；开源项目 `Awesome-REA` 4.2k★、`Awesome-CUA` 1.6k★ 作者；个人站点 `https://yuxuan.world`）。
- **项目地址**:
  - Canonical Web Hub (GitHub Pages): `https://reacher-z.github.io/citation/`
  - Open-Source Repo: `https://github.com/reacher-z/citation`
  - Agent Entrypoints: `https://reacher-z.github.io/citation/llms.txt`, `https://reacher-z.github.io/citation/llms-full.txt`, `https://reacher-z.github.io/citation/api/v1/papers.json`
  - Local MCP / CLI Package (`pyproject.toml`): `yuxuan-citation-hub` (`python3 mcp_server/server.py` / `yuxuan-cite-mcp` / `yuxuan-cite`, Python ≥ 3.9, `dependencies = []`)
  - Hugging Face Dataset: `https://huggingface.co/datasets/reacher-z/agentic-ai-citations`
  - Licensing: Code/scripts/MCP under **MIT**; bibliographic metadata & datasets also dedicated under **CC0 1.0** & **CC-BY-4.0** (`LICENSE`, `CITATION.cff`).
- **收录规模**: `CITEME.bib` 共 **50 条文献条目**（46 篇 arXiv 预印本 + 4 篇会议论文集条目，跨度 2021–2026，其中 2026 年 37 篇、2025 年 9 篇；涵盖 `cs.AI` 17 篇、`cs.CL` 11 篇、`cs.CV` 10 篇、`cs.IR` 3 篇、`cs.LG` 2 篇、`cs.SE` 2 篇、`cs.HC` 1 篇及 4 篇非 arXiv 会议条目）。
- **核心代表作核验卡片**:

| 简称 | arXiv ID / Venue | 完整标题 | 经原文摘要核验的核心看点 |
|---|---|---|---|
| **WebsiteBench** | `arXiv:2612.39766` (Dec 2026) | WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration? | 70 个专家构建全栈网站、46,916 个隐藏测试；8 个前沿模型总体通过率仅 7.3%–26.1%，89.7% 已探索的有状态工作流未能复现 (`website-bench.com`) |
| **ClawBench** | `arXiv:2604.08523` (Apr 2026) | ClawBench: Can AI Agents Complete Everyday Online Tasks? | 144 个真实生产网站、15 个类别、153 个日常在线任务，配请求拦截层保障安全实测；8 个前沿模型中 Claude Sonnet 4.6 仅完成 33.3% (`claw-bench.com`) |
| **RewardHarness** | `arXiv:2605.08703` (May 2026) / COLM | RewardHarness: Self-Evolving Agentic Post-Training | 免训练自演化 Agent 奖励框架，仅用 100 条偏好示范（EditReward 数据的 0.05%）演化工具与技能库，在 EditReward-Bench & GenAI-Bench 达 47.4% 平均准确率（超 GPT-5 5.3 个百分点） (`rewardharness.com`) |
| **ModularRSI** | `arXiv:2609.14857` (Sep 2026) | ModularRSI: Modular and generalizable recursive harness self-improvement | 将 Agent Harness 拆解为 5 个可独立演化模块，在 2,000 个评测集外任务上对比成功/失败轨迹演化，在 TB2.0 与 SWE-Bench Verified 稳定泛化并跨模型迁移 |
| **Dr. Claw** | `arXiv:2609.00365` (EMNLP 2026 Demo) | Dr. Claw: An AI Scientist Workspace for Vibe Research | 开源 Human-in-the-Loop AI 科研工作空间，用持久状态对象、任务图与可复用技能库封装 CLI 编程 Agent，实现可审计、可恢复的科研闭环 (`github.com/OpenLAIR/dr-claw`) |
| **ScholarCopilot** | `arXiv:2504.00824` (Apr 2025) | ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations | 基于 Qwen-2.5-7B 在 50 万篇 arXiv 论文上训练，用动态 `[RET]` 检索词元联合优化学术写作与精准引用（Top-1 检索准确率 40.1%，对比 E5-Mistral-7B-Instruct 15.0% 与 BM25 9.8%） |
| **Omni2Vec** | `arXiv:2612.09747` (Dec 2026) | Omni2Vec: From Omni-Modal Language Models to Unified Embeddings | 首个全开源框架，将 Omni LLM 转化为覆盖文本/图像/视频/音频的统一多模态向量模型；仅用约 300 万公开数据样本在 MMEB-V3 190 项任务上达 54.7 分 (`github.com/EIT-NLP/Omni2Vec`) |
| **LongBanana** | `arXiv:2611.06856` (NeurIPS 2026 Eval & Datasets) | LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis | 90 个专家设计长上下文多图参考生图任务（平均约 32 张参考图、20 条约束，总计 4,670 项原子评估项）及 LongBanana-Gen Agent 框架 (`long-banana.com`) |

---

## 1. 核心叙事定位 (Positioning & Messaging Pillars)

### 为什么「请引用我的 BibTeX」会彻底失败？

在技术与学术社区（X、Hacker News、Reddit、知乎、V2EX），直接发一条「这是我的 50 篇论文合集，欢迎大家引用」几乎必然遭遇三重冷遇：
1. **对读者无直接效用**：路人没有义务收藏一份只服务于作者本人的个人目录；
2. **零自然外链与零 Fork 动机**：没有人会把一份个人宣传页加入 Awesome 列表、技术博客或研究 Agent 工具链；
3. **被算法与社区文化惩罚**：HN 与 `r/MachineLearning` 对纯自我推广极度敏感，踩帖率高，导致曝光归零，进而无法进入高质量外链图谱（Common Crawl PageRank / GitHub 引用 / 检索增强语料）。

### 双引擎叙事架构 (Dual-Narrative Strategy)

我们把 `reacher-z/citation` 的传播定位重构为**两个让开发者与研究者主动 Star、Fork、引用和转发的公共价值**：

#### 叙事支柱 A（内容价值）：开放、结构化的 50 篇 Agentic AI 前沿研究索引
> **一句话定位**：*An open, machine-readable research index of 50 papers spanning Self-Evolving Agent Harnesses, Real-World Web/GUI Benchmarks, Multimodal Evaluation, and AI Scientist Tooling (2021–2026).*

- **为什么有吸引力**：这 50 条记录高度聚焦当下最热的四个硬核研究方向（仅 2026 年就有 37 篇），且自带 `Awesome-REA` (4.2k★) 与 `Awesome-CUA` (1.6k★) 维护者的策展信任背书：
  - **Self-Evolving Agents & Harnesses**：`RewardHarness`、`ModularRSI`、`HarnessDev`、`RSI-Master`、`Aspire`、`S3Gym`、`OpenSkill`、`ReGE`、`StopLoss`、`EvoMemState`、`Harnessing LLMs as Agents: What Does It Cost?`
  - **Web / GUI / Real-World Agent Benchmarks**：`WebsiteBench`、`ClawBench`、`WebHarbor`、`WebWorld` (EMNLP Main)、`Workflow-GYM`、`StartupBench`、`xDailyBench`、`Dr. Bench`、`StructEval`
  - **AI Scientist & Scholarly Retrieval**：`Dr. Claw` (EMNLP 2026 Demo)、`ScholarCopilot`、`PremiseCheck`、`Omni2Vec`、`CompRank`
  - **Multimodal Eval & Post-Training**：`LongBanana` (NeurIPS 2026)、`Watch Before You Answer (VidGround)`、`EmoReward`、`VGI-Bench`、`MedClaw`、`VideoScore2`、`Structured Defect Grounding` (NeurIPS 2026)、`d-OPSD` (NeurIPS 2026)、`IQuest-Q1`
- **传播结果**：做 Agent、评测、Deep Research 的研究者会将其作为**结构化文献数据集与基准速查表**直接接入本地 RAG 或 Research Agent。

#### 叙事支柱 B（工程价值）：开源参考蓝图 —— 把任意裸 `CITEME.bib` 变成 AI Agent 原生知识库
> **一句话定位**：*An open-source, zero-dependency reference blueprint that compiles any single `CITEME.bib` into an AI-Agent-native research hub: SSR HTML + Google Scholar Highwire meta + Schema.org JSON-LD + `llms.txt` + SQLite FTS5 + stdio MCP Server + Hugging Face Dataset.*

- **为什么能撬动真实外链与高 Star / Fork**：
  - 每个 PhD、PI、实验室都有一份没人看得懂、AI 经常编造 BibTeX 的 `publications.bib` / `CITEME.bib`；
  - 连我们自己做了 `ScholarCopilot`（训练模型学会检索引用）之后都发现：**单靠模型侧努力不够，学术发布侧依然停留在 1990 年代的裸 `.bib` 与 SPA 个人主页**；
  - 提供一套「保留 `CITEME.bib` 作为唯一事实源，一键产出 6 种面向搜索引擎与 AI Agent 的机器可读产物」的开源模板，读者**为了给自己实验室/个人主页套用**，就会主动 Star、Fork、写教程推荐、提交到 MCP / `llms.txt` 目录，从而反哺主站权重、Common Crawl 收录与大模型召回精度。

### 受众 × 痛点 × 传播切口矩阵

| 目标受众 | 核心痛点 | 我们提供的价值切口 | 主推渠道 | 核心转化动作 |
|---|---|---|---|---|
| **AI 研究者 / PhD / PI** | 论文上线后被 ChatGPT/Perplexity/Claude 编造标题、arXiv 号或错误 citekey | 拿来即用的 `CITEME.bib -> Agent-Native Hub` 开源模板 | X、知乎、微信公众号、Reddit (`r/MachineLearning`) | Fork 模板 + 给自己主页加外链/参考致谢 |
| **Agent / MCP 工程师** | 给 Deep Research / Coding Agent 接学术文献时缺乏干净、免爬虫、确定性的 BibTeX 工具 | 零依赖 Python SQLite FTS5 + stdio MCP Server + `llms.txt` 范例 | Hacker News (`Show HN`)、Reddit (`r/LocalLLaMA`, `r/LLMDevs`)、V2EX | Star + 复用 MCP / `llms.txt` 架构 + 提交目录 |
| **Benchmark & Eval 研究团队** | 需要集中追踪 2025–2026 年 GUI/Web Agent、Harness 自演化、多模态评测最新工作 | 50 篇结构化研究索引 + Hugging Face Dataset + 精确 BibTeX | X、Hugging Face Community、Awesome PRs | 下载 Dataset + 精准引用对应论文 |

---

## 2. X / Twitter (`@ReacherZhang`) 发布素材

### 2.1 Thread A：英文旗舰发布串（6 条，高信号 Builder 叙事）

> **发布策略说明**：
> - **Tweet 1 刻意不放任何外链**，避免 X 推荐算法对带外链主帖降权；配一张高对比度架构图（见下方 Visual Spec）。
> - 每条严格控制在标准 **280 字符以内**（考虑 X 链接按 23 字符计），无需折叠即可在时间线完整阅读。
> - 发布时间建议：北美太平洋时间周二或周三 **08:30–10:00 PT**（兼顾北美早间与欧洲晚间、东亚深夜活跃开发者）。

**Tweet 1 / 6（Hook — 无外链 + 配架构对比图）**
> Even after co-authoring ScholarCopilot to train LLMs to cite accurately, AI agents still hallucinated titles, arXiv IDs & BibTeX for our own papers.
>
> The bottleneck wasn't just the models—it was our bare `CITEME.bib`.
>
> So I rebuilt it into an agent-native citation hub. 🧵

- *配图建议*：16:9 极简深色/浅色架构图——左侧是灰暗的 `bare CITEME.bib (raw text, ignored by crawlers & agents)`，右侧经 `Single Source of Truth` 箭头发散出 6 个清晰模块：`SSR HTML + Highwire Meta`、`JSON-LD`、`llms.txt`、`SQLite FTS5`、`Zero-dep MCP Server`、`HF Dataset`。

**Tweet 2 / 6（工程蓝图：任何研究者都能 Fork 复用）**
> One `CITEME.bib` now compiles into 6 machine-readable artifacts with zero heavy web framework:
>
> • SSR HTML + Google Scholar Highwire meta
> • Schema.org ScholarlyArticle JSON-LD
> • `llms.txt` & `llms-full.txt`
> • SQLite FTS5 index
> • Zero-dep Python stdio MCP server
> • HF Dataset

**Tweet 3 / 6（支柱 A 亮点 1：Web / GUI Agent 与真实世界评测）**
> The hub indexes 50 papers (46 on arXiv, 37 from 2026) across agentic AI & multimodal eval.
>
> Web/GUI agent benchmarks inside:
> • WebsiteBench (`2612.39766`): 70 full-stack sites, 46,916 hidden tests
> • ClawBench (`2604.08523`): 153 tasks on 144 live sites
> • WebHarbor (`2611.03634`)

**Tweet 4 / 6（支柱 A 亮点 2：Self-Evolving Harnesses & AI Scientist）**
> Self-evolving harnesses & AI scientist tooling inside:
> • RewardHarness (`2605.08703`): self-evolving agentic reward from 100 demos
> • ModularRSI (`2609.14857`): 5-module recursive harness evolution
> • Dr. Claw (`2609.00365`, EMNLP'26 Demo)
> • ScholarCopilot (`2504.00824`)

**Tweet 5 / 6（支柱 A 亮点 3：多模态表征与长上下文评测）**
> Plus multimodal retrieval & generation eval:
> • Omni2Vec (`2612.09747`): open Omni LLM -> unified embeddings (54.7 across 190 MMEB-V3 tasks)
> • LongBanana (`2611.06856`, NeurIPS'26): 90 multi-ref image synthesis tasks, 4,670 expert items
> • VidGround (`2604.05117`)

**Tweet 6 / 6（CTA + 双链接收口：主站 + 开源仓库）**
> If you're building research agents—or want your own lab's BibTeX to stop getting mangled by LLMs—feel free to fork the pipeline or plug in the MCP server / `llms.txt`.
>
> Live catalog: https://reacher-z.github.io/citation/
> Repo + blueprint: https://github.com/reacher-z/citation

---

### 2.2 Thread B：短平快高收藏钩子帖（1–2 条 + 回复挂链策略）

> **适用场景**：旗舰串发布 5–7 天后，或配合中文/HN 二次传播时发出。专门针对**书签率（Bookmark Rate）**优化：主帖 0 外链 + 强对比视觉图，全部外链放在 10 秒内发出的第一条自回复里。

**Tweet 1（主帖 — 严格 0 外链 + 配一张「Before / After」截图）**
> A bare `CITEME.bib` on GitHub is nearly invisible to Google Scholar & AI agents.
>
> I open-sourced a zero-dep Python blueprint turning any `.bib` into SSR HTML + Scholar meta + JSON-LD + `llms.txt` + SQLite FTS5 + stdio MCP + HF Dataset—tested on 50 agentic AI papers.
>
> Links 👇

- *配图建议*：左右分屏实景截图——左图是 GitHub 上密密麻麻的纯文本 `CITEME.bib`，右图是 `reacher-z.github.io/citation/` 页面 + 终端里 Claude Code / Cursor 调用 `python3 mcp_server/server.py` 精准返回 `zhang2026websitebench` 完整 BibTeX 的动图/截图。

**Tweet 2（紧跟自回复 — Reply Link Strategy）**
> Forkable blueprint + live 50-paper catalog:
>
> • Web hub: https://reacher-z.github.io/citation/
> • GitHub + MCP (`mcp_server/server.py`): https://github.com/reacher-z/citation
> • Agent feed: https://reacher-z.github.io/citation/llms.txt
> • HF Dataset: https://huggingface.co/datasets/reacher-z/agentic-ai-citations

---

### 2.3 Paper-Drop Micro-Template（每次 `CITEME.bib` 新增论文的 1 条复用模板）

每当有新论文上 arXiv 或中会，在发完论文主宣发串后，顺手发一条「Catalog + Agent Feed 更新」微动态，持续给 `reacher-z.github.io/citation/` 喂新鲜信号与外链：

**通用模板：**
```text
Added [Paper Short Name] (`arXiv:[ID]`) to our open agent-native catalog—now [N] papers with verified BibTeX, `llms.txt`, SQLite FTS5 & MCP lookup.

Takeaway: [Concrete verified metric or mechanism, <= 80 chars].

Catalog + BibTeX: https://reacher-z.github.io/citation/
```

**填充示范（以 `WebsiteBench` 为例）：**
```text
Added WebsiteBench (`arXiv:2612.39766`) to our open agent-native catalog—now 50 papers with verified BibTeX, `llms.txt`, SQLite FTS5 & MCP lookup.

Takeaway: 70 full-stack sites, 46,916 hidden tests; frontier agents pass 7.3%–26.1%.

Catalog + BibTeX: https://reacher-z.github.io/citation/
```

---

## 3. Hacker News (`Show HN`) 完整投稿包

### 3.1 三个克制、无营销味的 Show HN 标题（均严格 ≤ 80 字符）

> **投稿 URL 选择建议**：
> - **首选**：`https://github.com/reacher-z/citation`（HN 读者习惯第一时间看源码、架构和零依赖实现，GitHub README 顶部第一行再指向 Live Demo `https://reacher-z.github.io/citation/`）。
> - **备选**：`https://reacher-z.github.io/citation/`（如果希望直接让 HN 流量打到静态站提升外链与收录，但请确保静态站首屏有清晰源码链接与架构说明，不让读者觉得只是个人简历页）。

1. **方案 A（推荐 · 强调工程转化与工具属性，77 chars）**
   `Show HN: Turn a BibTeX file into an agent-native site, llms.txt, SQLite & MCP`
2. **方案 B（强调零依赖与完整学术元数据链路，78 chars）**
   `Show HN: Zero-dep pipeline from BibTeX to Scholar HTML, llms.txt, FTS5 and MCP`
3. **方案 C（强调解决 LLM 引用幻觉的具体工程问题，73 chars）**
   `Show HN: Compile CITEME.bib into a static citation hub, llms.txt, and MCP`

### 3.2 真实、冷静的作者首条评论 (Maker's First Comment)

> **发布操作**：提交 Show HN 后 **2 分钟内**由本人账号发布首评，语气保持克制、工程导向、坦诚边界，绝不吹嘘「revolutionary / game-changing」。

```text
Hi HN — I built this after noticing an annoying pattern: even though I co-authored a paper on training LLMs to cite accurately (ScholarCopilot, arXiv:2504.00824), coding agents and web-search LLMs kept hallucinating titles, arXiv IDs, and BibTeX keys when looking up our own papers.

Part of the problem is on the publisher side. Like many researchers, I just dumped 50 entries into a bare `CITEME.bib` file on GitHub. Raw `.bib` files have no abstracts, no canonical HTML pages, no Google Scholar Highwire Press tags, no Schema.org metadata, and no clean tool interface for agents to query without scraping or guessing.

So I turned the repo into a small, zero-dependency Python pipeline that treats `CITEME.bib` as the single source of truth and generates everything downstream:

1. **Metadata enrichment**: Matches entries against the arXiv API (46 of 50 entries; the remaining 4 are non-arXiv conference proceedings like ICLR/BIBM/KSEM/COLM) to fetch full author lists, abstracts, categories, dates, and project URLs into a structured JSON catalog.
2. **Static SSR site + academic metadata**: Generates plain static HTML pages (no JS bundle required to read content) with Google Scholar `citation_*` Highwire Press meta tags and Schema.org `ScholarlyArticle` JSON-LD, plus `sitemap.xml` and `robots.txt`.
3. **Agent-readable flat files**: Emits `llms.txt` (compact index) and `llms-full.txt` (full abstracts + exact BibTeX) so web-fetching agents don't burn context parsing HTML navigation.
4. **Local search & zero-dep MCP server**: Builds a SQLite FTS5 index (`data/papers.sqlite`) and exposes a stdlib-only Python stdio MCP server (`python3 mcp_server/server.py` / `yuxuan-cite-mcp`, Python >= 3.9, `dependencies = []`) plus an `AGENTS.md` and skill spec so local coding/research agents (Claude Code, Cursor, Codex, etc.) can search by topic/author/year and pull verbatim BibTeX without hitting external APIs or making up citekeys.
5. **Open dataset packaging & static JSON API**: Exports structured JSONL/Parquet records (`hf_dataset/prepare_hf_dataset.py` -> `reacher-z/agentic-ai-citations`) and a static `api/v1/papers.json` endpoint, with `CITATION.cff` and dual MIT (code) + CC0/CC-BY-4.0 (bibliographic data) licensing.

Why zero external runtime dependencies for the core build/MCP layer? Academic personal repos rot fast when they depend on heavyweight frontend toolchains or external vector DBs. Plain Python stdlib + SQLite FTS5 + static HTML on GitHub Pages costs $0 to host and should still build cleanly years from now.

The 50 papers currently in the repo are my own co-authored corpus (mostly 2025–2026 work on agentic AI, self-evolving harnesses, web/GUI benchmarks like WebsiteBench and ClawBench, and multimodal evaluation like Omni2Vec and LongBanana), which served as a realistic dogfooding set. If you maintain a lab publication list or reading list in BibTeX, you can swap in your own `.bib` and regenerate the whole hub.

Live site: https://reacher-z.github.io/citation/
Agent feed: https://reacher-z.github.io/citation/llms.txt

A few things I'm curious to get HN's take on:
- For those running production RAG or research agents, are you actually consuming `llms.txt` in the wild, or is clean SSR HTML + JSON-LD still doing 95% of the work?
- Are there specific SQLite FTS5 / MCP tool schemas you've found most reliable for preventing LLMs from silently altering BibTeX keys?
- Any gotchas with Google Scholar indexing static GitHub Pages sites using Highwire `citation_*` meta tags?
```

### 3.3 HN 评论区常见质疑应对要点 (Pre-Mortem FAQ)

- **质疑 1：「`llms.txt` 根本没人用 / 只是炒作」**
  - *冷静回应*：完全同意 `llms.txt` 在通用搜索引擎中远未普及；所以我没有只做 `llms.txt`，而是把它作为极低成本的副产物，真正扛收录主力的是 **SSR 静态 HTML + Google Scholar Highwire meta + Schema.org JSON-LD + `sitemap.xml`**，而面向本地 Agent 则是 **SQLite FTS5 + stdio MCP**。
- **质疑 2：「这不是在给自己的论文做 SEO 吗？」**
  - *冷静回应*：实话实说，一半动机确实是让自己的 50 篇论文被检索和引用时不再出错（尤其是 arXiv 预印本频繁更新版本、多作者截断成 `and others` 导致引用错乱）；另一半动机是把这套零依赖构建链路开源出来，任何维护 `.bib` 的研究者或开源项目都能直接复用。
- **质疑 3：「为什么不用 Semantic Scholar / Crossref / OpenAlex API？」**
  - *冷静回应*：那些图谱非常棒，也是应该同步覆盖的；但新 arXiv 论文在第三方图谱往往有数天到数周延迟，且常缺 project page URL 或作者偏好的标准 citekey。本地静态 FTS5 + MCP 提供的是零网络延迟、确定性、由作者直接校验的 canonical source。

---

## 4. Reddit 社区发帖模板

### 4.1 `r/LocalLLaMA` & `r/LLMDevs` 技术展示帖

> **发帖原则**：严禁同一小时在多个 Subreddit 群发完全相同的文字。建议优先发 `r/LLMDevs`（对 MCP / `llms.txt` / 零依赖 Python 架构接受度最高），间隔 2–3 天再发微调后的 `r/LocalLLaMA` 版本（侧重本地离线 SQLite FTS5 + 零 API 费用 + 50 篇 Agent/Post-training 论文数据集）。

**标题选项 A（用于 `r/LLMDevs`）：**
`I built a zero-dependency Python pipeline that turns any BibTeX file into an agent-native hub (SSR HTML, JSON-LD, llms.txt, SQLite FTS5, stdio MCP + HF Dataset)`

**标题选项 B（用于 `r/LocalLLaMA`）：**
`Open-source local citation MCP + FTS5 pipeline (zero deps) — dogfooded on a 50-paper dataset of Agentic AI, Self-Evolving Harnesses & Multimodal Eval`

**正文（Markdown，直接可发）：**
```markdown
If you use local coding/research agents (Claude Code, Cursor, custom MCP loops, etc.) to help with literature reviews or related-work sections, you've probably seen them silently mangle arXiv IDs, author lists, or BibTeX citekeys.

I ran into this constantly with my own papers—even though I previously co-authored *ScholarCopilot* (`arXiv:2504.00824`) on training LLMs to cite accurately. Looking at our own repo, it was obvious why: we just threw 50 entries into a bare `CITEME.bib` file with no abstracts, no structured web pages, and no tool endpoint.

So I turned it into an open-source, zero-dependency reference blueprint you can fork for any `.bib` file (lab publications, reading list, survey repo):

**What the pipeline generates from a single `CITEME.bib`:**
- **Enriched catalog** (`data/raw_metadata.json`): pulls full abstracts, complete author lists, arXiv categories, publication dates, and extracted project URLs (46/50 entries matched to arXiv; 4 non-arXiv conference entries preserved cleanly).
- **Static SSR HTML + academic metadata**: Google Scholar Highwire Press meta tags (`citation_title`, `citation_author`, `citation_arxiv_id`, etc.) + Schema.org `ScholarlyArticle` JSON-LD + `sitemap.xml`.
- **`llms.txt` & `llms-full.txt`**: token-efficient flat markdown indexes for web-fetching agents.
- **SQLite FTS5 + zero-dep Python stdio MCP server**: runs completely locally using Python stdlib—no vector DB, no API keys, no embeddings required—so an agent can search papers and return *verbatim* BibTeX instead of hallucinating keys.
- **Hugging Face Dataset export** + `CITATION.cff` + open license.

**What's in the included 50-paper dataset (2021–2026, 37 papers from 2026):**
If you're building or evaluating agents, the catalog doubles as a structured index across:
- **Web / GUI Agent Benchmarks**: *WebsiteBench* (`2612.39766`, 70 full-stack sites / 46,916 hidden tests), *ClawBench* (`2604.08523`, 153 tasks on 144 live websites), *WebHarbor* (`2611.03634`), *Workflow-GYM* (`2606.11042`).
- **Self-Evolving Harnesses & Agentic Post-Training**: *RewardHarness* (`2605.08703`), *ModularRSI* (`2609.14857`), *HarnessDev* (`2609.01437`), *RSI-Master* (`2609.35561`), *StopLoss* (`2610.25525`), *ReGE* (`2610.33861`).
- **AI Scientist & Multimodal Retrieval / Eval**: *Dr. Claw* (`2609.00365`), *Omni2Vec* (`2612.09747`), *LongBanana* (`2611.06856`), *Watch Before You Answer* (`2604.05117`), *IQuest-Q1* (`2610.30949`).

**Links:**
- Repo & forkable pipeline: https://github.com/reacher-z/citation
- Live static hub: https://reacher-z.github.io/citation/
- Direct `llms.txt`: https://reacher-z.github.io/citation/llms.txt
- Static JSON API: https://reacher-z.github.io/citation/api/v1/papers.json
- Hugging Face Dataset: https://huggingface.co/datasets/reacher-z/agentic-ai-citations

Curious how folks here ground citations in local research-agent workflows—are you using local FTS5/BM25 over BibTeX/arXiv caches, or calling external APIs like Semantic Scholar / OpenAlex on the fly?
```

---

### 4.2 `r/MachineLearning` `[P]` 项目帖

> **合规提醒**：`r/MachineLearning` 对 `[P]`（Project）帖要求简洁、技术信息密度高、禁止宣传口号、必须附带可直接验证的代码与数据。切勿出现「please star / please cite」。

**标题：**
`[P] Open-source pipeline turning any BibTeX file into an agent-native citation hub (SSR + Scholar meta, JSON-LD, llms.txt, SQLite FTS5, stdio MCP)`

**正文（Markdown）：**
```markdown
**Repo:** https://github.com/reacher-z/citation  
**Live demo (50-paper corpus):** https://reacher-z.github.io/citation/  
**Agent feed:** https://reacher-z.github.io/citation/llms.txt

### Motivation
Most lab and personal publication lists live as bare `.bib` files on GitHub or JS-heavy personal pages. When researchers use LLM-based research assistants or coding agents for literature lookup, agents frequently hallucinate citekeys, truncate author lists (`and others`), or miss project URLs because raw BibTeX lacks abstracts, canonical web metadata, and a deterministic query interface.

### What This Project Does
This is a lightweight, zero-dependency Python pipeline that takes a single `CITEME.bib` file as the source of truth and builds:

1. **Structured metadata enrichment**: Parses BibTeX and enriches arXiv entries via the arXiv API (full author lists, abstracts, primary categories, timestamps, extracted project/code URLs), while preserving non-arXiv conference entries.
2. **Static SSR HTML with academic schema**: Emits static HTML pages containing Google Scholar Highwire Press meta tags (`citation_*`) and Schema.org `ScholarlyArticle` JSON-LD for crawler and scholarly indexer compatibility.
3. **LLM-friendly static exports**: Generates `llms.txt` and `llms-full.txt` so web-fetching tools can read clean Markdown instead of HTML boilerplate.
4. **Local SQLite FTS5 + stdio MCP server**: Builds a local full-text search index and provides a stdlib-only Python MCP server so agents (Claude Code, Cursor, etc.) can search by topic/author/year and retrieve exact, unmodified BibTeX entries.
5. **Dataset export**: Packages the enriched catalog for Hugging Face Datasets alongside `CITATION.cff`.

### Included Dogfooding Corpus
The repository currently indexes 50 entries (46 arXiv preprints + 4 proceedings entries, 2021–2026) primarily covering agentic AI, self-evolving harnesses, web/GUI benchmarks (e.g., *WebsiteBench* `2612.39766`, *ClawBench* `2604.08523`, *ModularRSI* `2609.14857`, *RewardHarness* `2605.08703`), multimodal retrieval/evaluation (*Omni2Vec* `2612.09747`, *LongBanana* `2611.06856`), and scholarly tooling (*ScholarCopilot* `2504.00824`, *Dr. Claw* `2609.00365`).

You can fork the repo, replace `CITEME.bib` with your own lab or survey `.bib`, and rebuild the full static site, FTS5 index, and MCP server with no external runtime services. Feedback on schema coverage (e.g., OpenAlex/DOI cross-linking or CSL-JSON export) is very welcome.
```

---

## 5. 中文技术社区深度长文完整初稿（知乎 / 微信公众号 / V2EX / 即刻）

> **用途说明**：下方正文为**可直接发布的高质量完整技术长文**（适配知乎专栏与微信公众号深度阅读），文末附 **V2EX 极简分享帖** 与 **即刻短动态** 适配版。

---

### 【知乎 / 微信公众号 完整主稿】

# 从裸 `CITEME.bib` 到 AI Agent 原生知识库：如何让你的学术论文被大模型与 Research Agent 准确检索引用？

去年我们合作做过一篇论文叫 **ScholarCopilot**（`arXiv:2504.00824`），核心想法是在 Qwen-2.5-7B 上引入动态检索词元 `[RET]`，用 50 万篇 arXiv 论文联合训练学术写作与精准引用。当时我们主要盯的是**模型侧**——怎么让大模型知道「什么时候该查文献、该引哪一篇」。

但过去一年，随着 Deep Research、Claude Code、Cursor 和各种 AI Scientist 工作流（包括我们后来开源的 EMNLP 2026 Demo 项目 **Dr. Claw**，`arXiv:2609.00365`）真正进入日常科研写作，我撞上了一个非常讽刺的现实：

**哪怕模型已经很强、联网搜索也很快，AI Agent 在检索和引用我们自己组里发过的论文时，依然频繁翻车。**

常见的翻车现场包括：
- 把一篇新发的 arXiv 论文标题张冠李戴，拼出根本不存在的副标题；
- BibTeX 里的 `citekey` 随手瞎编，或者作者列表被粗暴截断成 `and others`；
- 找不到论文对应的项目主页、代码仓库和准确版本号；
- 甚至在问「2026 年有哪些测真实网页或自演化 Harness 的评测基准」时，明明我们已经发了 `WebsiteBench`、`ClawBench`、`RewardHarness`、`ModularRSI`，Agent 却完全漏召回。

回头检查了一下我自己在 GitHub 上维护的 `reacher-z/citation` 仓库，问题瞬间破案了：

**它从头到尾只有一个裸文件——`CITEME.bib`。**

这几乎是今天 90% 研究者、PhD 和实验室主页的缩影：我们每天在研究最前沿的 Agentic AI，但对外发布自己研究成果的基础设施，却还停留在 1990 年代的「裸 `.bib` 文件 + 纯前端渲染的个人简历页」。

于是我花了点时间，把这个只有单个 `CITEME.bib` 的仓库彻底重构成了一套**零重型框架依赖、任何研究者都可以直接 Fork 套用的「AI Agent 原生学术知识库」开源蓝图**，并用我参与的 **50 篇论文条目**（46 篇 arXiv 预印本 + 4 篇会议论文集条目，其中 2026 年 37 篇、2025 年 9 篇）做了完整跑通：

- 在线知识库：`https://reacher-z.github.io/citation/`
- 开源仓库与可复用模板：`https://github.com/reacher-z/citation`
- Agent 直读索引：`https://reacher-z.github.io/citation/llms.txt`

下面把背后的核心问题、完整 8 步工程清单，以及这套方案为什么既能让爬虫和搜索引擎买单、又能让本地 Coding/Research Agent 零幻觉调用，一次拆解清楚。

---

### 一、为什么一份裸 `CITEME.bib` 在 AI 时代几乎等于「隐身」？

很多人觉得：「我把论文传上 arXiv 了，又在 GitHub 放了 `CITEME.bib`，搜索引擎和大模型自然会抓到吧？」

实际情况远比想象骨感。裸 `.bib` 对现代信息分发链路至少有 **5 个硬伤**：

1. **信息残缺，无语义上下文**：标准 BibTeX 只有标题、作者、年份和一句 `arXiv preprint arXiv:xxxx`，**没有摘要（Abstract）、没有研究分类、没有核心指标、没有代码和项目主页链接**。当用户或 Agent 按主题（例如「浏览器探索复刻网站」「100 条示范做图像编辑奖励演化」）检索时，纯标题根本匹配不到。
2. **对搜索引擎与 Google Scholar 不友好**：GitHub 上的 raw 文件既不是规范的学术 HTML 页面，也没有 `citation_title` / `citation_author` / `citation_arxiv_id` 等 Highwire Press 元标签，更没有 Schema.org 的 `ScholarlyArticle` 结构化数据，几乎拿不到独立的网页索引权重。
3. **对联网 Agent 极其浪费上下文**：如果个人主页是 React/Vue 客户端渲染（CSR），很多轻量级抓取器直接拿到一个空 `<div id="root"></div>`；即便抓到了页面，HTML 导航栏、CSS 和无关样式也会吞掉大量 Token，而裸 `.bib` 一旦超过几十篇，Agent 很容易在长文本里截断或改写 citekey。
4. **缺少工具调用接口（Tool Interface）**：今天越来越多科研人员直接在 Claude Code、Cursor、Codex 或自建 Agent 里写 LaTeX。如果外部知识库不能通过 MCP 等协议提供「按关键词检索 → 返回原样 BibTeX」的确定性工具，模型就只能靠参数记忆去「默写」引用——一默写就必有幻觉。
5. **缺少机器合规授权与持久化身份**：没有 `LICENSE` 的仓库在很多合规语料清洗管线里会被直接跳过；没有 `CITATION.cff` 和 Zenodo DOI，整个文献集合本身也无法进入学术知识图谱（OpenAlex / DataCite）。

---

### 二、核心架构思路：保留 `CITEME.bib` 为唯一事实源，一键编译 6 种机器可读形态

改造最忌讳的事情，是「每次发新论文都要手动改 6 个地方」。只要维护成本一高，三个月后肯定烂尾。

因此整个工程遵循一条铁律：**`CITEME.bib` 依然是唯一的手动编辑入口（Single Source of Truth）**。你以后发新论文，依然只需要往 `CITEME.bib` 顶部贴一条 BibTeX，剩下的全部交给零外部重型依赖的自动化流水线编译生成：

```text
                       ┌──► 1. SSR 静态 HTML + Google Scholar Highwire Meta
                       ├──► 2. Schema.org ScholarlyArticle JSON-LD + sitemap.xml
CITEME.bib             ├──► 3. llms.txt & llms-full.txt (面向联网大模型/AI 搜索)
   │  (arXiv API 富化) ├──► 4. SQLite FTS5 全文索引 (毫秒级离线关键词检索)
   ▼                   ├──► 5. 零依赖 Python stdio MCP Server (本地 Agent 直连)
data/raw_metadata.json └──► 6. Hugging Face Dataset + CITATION.cff + Zenodo DOI
```

为什么刻意选用 **纯 Python 标准库 + SQLite FTS5 + 静态 HTML（GitHub Pages）**，而不是 Next.js + 向量数据库？
- **零托管成本**：GitHub Pages 永久免费、全球 CDN、无冷启动；
- **零依赖腐烂**：学术仓库动辄维护 5–10 年，前端脚手架每两年一换代，但静态 HTML、SQLite 和 Python stdlib 十年后照样一键跑通；
- **零检索幻觉**：对于几十到几千篇论文规模的个人/实验室知识库，SQLite FTS5（BM25 排序）比搞一套外部 Embedding API 更快、完全离线、结果 100% 可复现。

---

### 三、8 步完整工程清单（可直接照抄到你自己的仓库）

#### Step 1：`LICENSE` + `CITATION.cff` + `AGENTS.md` —— 先把「合法可抓取」与「原生可引用」补齐
- 明确双层开源协议（仓库代码、脚本与 MCP Server 采用 **MIT**；文献元数据、结构化数据集、`llms.txt` 与 `CITEME.bib` 同步在 `LICENSE` 中以 **CC0 1.0 Universal** 与 **CC-BY-4.0** 开放），让社区开发者放心 Fork，也让合规数据与检索管线明确授权边界。
- 根目录加入 `CITATION.cff` 与 `AGENTS.md`：前者在 GitHub 右侧激活官方 **"Cite this repository"** 按钮，后者为 Claude Code / Codex / Cursor 等 Agent 写明严格防幻觉引用规则与同名论文消歧说明（如区分两篇 `RewardHarness` 与 `Dr. Claw` vs `Dr. Bench`）。

#### Step 2：用 arXiv API 自动富化元数据（告别残缺 BibTeX）
- 解析 `CITEME.bib` 中的每条记录，对包含 arXiv ID 的条目自动调用 arXiv API 补全：
  - 完整作者列表（修复 BibTeX 中常见的 `and others` 截断）；
  - 完整 `abstract`、精确发布/更新时间戳、`primary_category` 与全部分类标签；
  - 从摘要和 comment 中提取的官方项目主页 / GitHub 代码链接（例如 `https://website-bench.com/`、`https://claw-bench.com`、`https://rewardharness.com/`、`https://github.com/EIT-NLP/Omni2Vec`、`https://github.com/OpenLAIR/dr-claw`）。
- 对于未上 arXiv 的会议论文集条目（如我们库里的 ICLR 2025 `Retri3D`、IEEE BIBM 2024、KSEM 2021、COLM `RewardHarness`），原样保留 `booktitle` / `pages` / `venue`，绝不强行丢弃或编造字段。

#### Step 3：静态 SSR HTML + Google Scholar Highwire Press Meta Tags
不要只放一个空壳 SPA！为总览页和每篇论文生成服务端/构建期渲染好的静态 HTML，并在 `<head>` 写入学术爬虫最认的 **Highwire Press 元标签**：

```html
<meta name="citation_title" content="WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?">
<meta name="citation_author" content="Yuxuan Zhang">
<meta name="citation_publication_date" content="2026/12/23">
<meta name="citation_arxiv_id" content="2612.39766">
<meta name="citation_pdf_url" content="https://arxiv.org/pdf/2612.39766.pdf">
```

同时配齐 `sitemap.xml`、`robots.txt` 和 `<link rel="canonical">`，让 Google Search、Google Scholar 与 Common Crawl 爬虫能够无障碍遍历全部 50 个条目。

#### Step 4：Schema.org `ScholarlyArticle` + `Dataset` JSON-LD 结构化数据
在页面内嵌标准 JSON-LD，把每篇论文的标题、作者、发布日期、摘要、arXiv 标识符（`sameAs` 指向 `https://arxiv.org/abs/...`）和代码仓库用机器原生理解的语义图谱串起来：

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ScholarlyArticle",
  "name": "ClawBench: Can AI Agents Complete Everyday Online Tasks?",
  "identifier": "arXiv:2604.08523",
  "sameAs": "https://arxiv.org/abs/2604.08523",
  "datePublished": "2026-04-09",
  "url": "https://claw-bench.com"
}
</script>
```

相比只靠纯文本抽取，JSON-LD 极大降低了搜索引擎和 AI 搜索（Perplexity / ChatGPT Search / Gemini）混淆同名项目或错误归因作者的概率。

#### Step 5：`llms.txt` 与 `llms-full.txt` —— 给联网大模型和 AI 搜索的「高信噪比直通道」
- **`/llms.txt`**：精简目录，按研究主题分组，每篇论文 1–2 行概括 + arXiv ID + 规范链接，方便 Agent 在极低 Token 成本下先做粗筛；
- **`/llms-full.txt`**：完整版纯 Markdown 语料，包含全部 50 篇论文的完整摘要、项目链接与**经校验的原始 BibTeX**，一次抓取即可直接用于精准回答或文献综述生成。

#### Step 6：SQLite FTS5 全文检索引擎
构建期把富化后的标题、作者、摘要、分类、年份与原始 BibTeX 写入单个轻量级 SQLite 文件，并建立 FTS5 虚拟表（支持 BM25 相关性排序与短语/前缀查询）。整个索引体积只有几百 KB，随仓库或构建产物携带，无需启动任何数据库服务。

#### Step 7：零依赖 Python stdio MCP Server —— 让 Claude Code / Cursor 精准查文献
这是整个改造里**个人日常体验提升最大的一步**。利用 Python ≥ 3.9 标准库实现了一个零第三方依赖（`pyproject.toml` 中 `dependencies = []`）的 stdio JSON-RPC MCP Server（`mcp_server/server.py`，安装后提供 `yuxuan-cite-mcp` 与 `yuxuan-cite` 命令），直接读取 `data/papers.sqlite` 索引，向本地 Agent 暴露检索、按 citekey/arXiv ID 获取原样 BibTeX、按主题列举论文等工具，同时附带可复用的 Agent Skill（`skills/yuxuan-citations/SKILL.md`）。

当你在写论文 Related Work 或写技术博客时，只需一行 `python3 mcp_server/server.py` 接入，Agent 不再靠记忆瞎猜 citekey，而是直接调用本地 MCP 工具，毫秒级拿回 100% 原样的 BibTeX 与真实实验数据。

#### Step 8：Hugging Face Dataset + Zenodo DOI —— 打通 AI 社区与学术持久化图谱
- **Hugging Face Dataset**：通过零依赖导出脚本 `hf_dataset/prepare_hf_dataset.py` 生成标准 JSONL/Parquet 记录，发布至 `reacher-z/agentic-ai-citations`，方便社区做 Agentic AI 领域趋势分析、RAG 评测或直接用 `datasets.load_dataset()` 加载；
- **Zenodo DOI**：通过 GitHub Release 关联 Zenodo，给整个开源索引与工具链铸造永久可引用的 DOI，进入 DataCite / OpenAlex 学术引用网络。

---

### 四、实战样例：`reacher-z/citation` 收录的 50 篇 Agentic AI & 多模态评测论文索引

这套架构已经在我的 `reacher-z/citation` 上完整跑通。如果你本身在关注 **Agent 评测、Harness 自演化、AI Scientist 或多模态表征与生图评测**，这 50 条记录本身就是一份可以直接检索、直接接入本地 Agent 的专题索引（其中 2026 年最新论文 37 篇，2025 年 9 篇）：

1. **Web / GUI 与真实世界 Agent 评测基准**
   - **WebsiteBench**（`arXiv:2612.39766`）：70 个专家构建的全栈网站、46,916 项隐藏测试，要求 Agent 仅靠 16 小时浏览器探索（无源码）离线复刻完整网站；8 个前沿模型总体通过率仅 7.3%–26.1%，高达 89.7% 已探索的有状态交互流程未能复现。
   - **ClawBench**（`arXiv:2604.08523`）：直接在 144 个真实生产网站上测试 153 个日常在线任务（网购、预约、投递简历等），通过请求拦截层阻止最终提交实现安全实测；8 个前沿模型中 Claude Sonnet 4.6 完成率为 33.3%。
   - 同方向还包括 **WebHarbor**（`2611.03634`，153 个可运行 Docker 真实网站环境）、**WebWorld**（`2608.30530`，EMNLP Main，把浏览器当作网页代码自演化的世界模型）、**Workflow-GYM**（`2606.11042`）、**StartupBench**（`2608.17800`）、**xDailyBench**（`2609.07784`）、**Dr. Bench**（`2510.02190`）与 **StructEval**（`2505.20139`）。

2. **自演化 Agent Harness 与 Agentic 后训练**
   - **RewardHarness**（`arXiv:2605.08703` / COLM）：把奖励建模重构为上下文与工具/技能库演化而非权重训练；仅用 100 条人类偏好示范（EditReward 数据的 0.05%），在 EditReward-Bench & GenAI-Bench 达到 47.4% 平均准确率，超过 GPT-5 5.3 个百分点。
   - **ModularRSI**（`arXiv:2609.14857`）：将 Agent Harness 拆解为 5 个功能模块（Agent Loop / Tool Use / Observation / Context / Task Completion），在 2,000 个评测集外任务上对比成败轨迹独立演化再整合，在 TB2.0 与 SWE-Bench Verified 上展现跨任务与跨模型泛化。
   - 同方向还包括 **HarnessDev**（`2609.01437`）、**RSI-Master**（`2609.35561`）、**Aspire**（`2608.31111`）、**S3Gym**（`2608.31100`）、**OpenSkill**（`2606.06741`）、**ReGE**（`2610.33861`）、**StopLoss**（`2610.25525`）、**EvoMemState**（`2611.03743`）以及理论剖析 Harness 成本的 **Harnessing LLMs as Agents: What Does It Cost?**（`2610.02488`）。

3. **AI Scientist、学术检索与评测工具**
   - **Dr. Claw**（`arXiv:2609.00365`，EMNLP 2026 System Demonstrations）：面向 Vibe Research 的开源 AI 科研工作空间，用持久状态对象、任务图和可复用技能库封装 CLI 编程 Agent。
   - **ScholarCopilot**（`arXiv:2504.00824`）：用 `[RET]` 词元联合优化学术写作与精准引用。
   - 同方向还包括面向同行评审事实核查的 **PremiseCheck**（`2610.21046`）、高效重排 **CompRank**（`2606.11700`）与多语言知识鸿沟发现 **WikiGap**（`2505.24195`）。

4. **多模态统一表征、长上下文生成评测与视觉后训练**
   - **Omni2Vec**（`arXiv:2612.09747`）：全开源框架，把 Omni LLM 转化为支持文本/图像/视频/音频任意跨模态检索的统一向量模型，仅用约 300 万公开数据样本就在 MMEB-V3 190 项任务上拿到 54.7 分。
   - **LongBanana**（`arXiv:2611.06856`，NeurIPS 2026 Evaluations and Datasets Track）：90 个专家设计的长上下文多图参考生图任务（单任务约 32 张参考图、20 条约束，总计 4,670 项原子评估项）。
   - 同方向还包括 **Watch Before You Answer / VidGround**（`2604.05117`，揭示长视频问答评测中 40%–60% 问题仅靠文本即可作答）、**EmoReward**（`2611.06518`）、**VGI-Bench**（`2608.19583`）、**MedClaw**（`2608.14015`）、**VideoScore2**（`2509.22799`）、**Structured Defect Grounding**（`2606.06113`，NeurIPS 2026）与 **d-OPSD**（`2606.18195`，NeurIPS 2026）。

---

### 五、3 分钟 Fork 复用到你自己的个人主页或实验室

如果你也在维护一份个人论文列表、实验室 Publications 页面或某细分方向的 Awesome Reading List，可以直接把这套架构拿去用：

1. Fork `https://github.com/reacher-z/citation`；
2. 用你自己的论文条目替换根目录的 `CITEME.bib`；
3. 运行 `python3 scripts/build_all.py && python3 scripts/verify_discoverability.py`（自动生成静态 SSR 页面、JSON-LD、`llms.txt`、静态 API 与 `data/papers.sqlite`，并做全量 schema 与完整性校验；CI 流水线 `.github/workflows/build-and-publish.yml` 也会自动执行相同步骤）；
4. 开启 GitHub Pages，并在本地 Claude Code / Cursor 中配置 `python3 mcp_server/server.py`（或 `yuxuan-cite-mcp`）；
5. 之后每次有新论文上 arXiv，只需往 `CITEME.bib` 追加一条记录、推一次代码，Web 站、搜索引擎元标签、`llms.txt` 与 MCP 索引自动同步更新。

在 AI Agent 逐渐成为学者和工程师「第一道文献入口」的今天，**把研究成果做成人类和 Agent 同样好读、好检、好引用的开放基础设施，本身就是一种长期复利。**

- 在线浏览与检索：`https://reacher-z.github.io/citation/`
- 开源仓库（欢迎 Star / Fork / 提 Schema 改进建议）：`https://github.com/reacher-z/citation`
- Agent 直连入口：`https://reacher-z.github.io/citation/llms.txt`

*(完)*

---

### 【平台差异化适配短版】

#### A. 微信公众号排版与引流提示
- 公众号正文内**不要堆裸外链**（微信不支持外部链接直接点击）；将文末的「阅读原文」固定指向 `https://reacher-z.github.io/citation/`，并在正文最后放一块清晰的代码框展示 GitHub 仓库路径 `github.com/reacher-z/citation` 方便读者长按复制。
- 封面图建议：极简深色科技风图，大字标题《把裸 BibTeX 改造成 AI Agent 原生知识库》，副标 `llms.txt + JSON-LD + SQLite FTS5 + 零依赖 MCP`。

#### B. V2EX (`/go/share` 或 `/go/programmer`) 极简分享帖

**标题：**
`开源了一个零依赖 Python 流水线：把裸 CITEME.bib 自动编译成静态学术站 + llms.txt + SQLite FTS5 + MCP Server`

**正文：**
```markdown
平时用 Claude Code / Cursor 或联网大模型辅助查文献、写 Related Work 的时候，经常遇到模型把 arXiv ID、作者列表或 BibTeX key 瞎编一通的问题。

排查了一下发现发布侧也有锅——大多数研究者和实验室仓库都只放了一个裸 `.bib` 文件，没有摘要、没有结构化 HTML，也没法给本地 Agent 当确定性工具调用。

周末把自己维护的 50 篇论文列表（主要是 2025–2026 年 Agentic AI、Web/GUI Benchmark、自演化 Harness 和多模态评测方向）做成了一套零重型依赖的开源模板，以单个 `CITEME.bib` 为唯一数据源，自动生成：

1. 静态 SSR HTML + Google Scholar Highwire Press meta tags + Schema.org `ScholarlyArticle` JSON-LD + `sitemap.xml`（零前端框架，直接放 GitHub Pages）
2. `llms.txt` / `llms-full.txt`（给联网 Agent 省 Token 的纯文本索引）
3. SQLite FTS5 本地全文检索 + 零外部依赖的 Python stdio MCP Server（本地 Agent 直接查论文、原样返回 BibTeX，不走任何外部 API）
4. Hugging Face Dataset 格式导出 + `CITATION.cff`

如果你也在维护个人论文页、实验室目录或者某个方向的 Reading List，可以直接 Fork 替换 `CITEME.bib` 套用。

- 开源仓库：https://github.com/reacher-z/citation
- 在线 Demo：https://reacher-z.github.io/citation/
- `llms.txt` 示例：https://reacher-z.github.io/citation/llms.txt

顺便想听听 V 站做 Agent / RAG 的朋友怎么看：目前你们线上或者本地工作流里，会真正消费 `llms.txt` 吗，还是主要靠干净的静态 HTML + MCP 工具调用？
```

#### C. 即刻（AI 探索站 / 独立开发 / 学术科研圈子）短动态

```text
之前一起写过论文 ScholarCopilot 训练大模型学会精准引用，结果最近发现 AI Agent 查我们自己组里的论文时还是经常编造 arXiv 号和 BibTeX……

回头一看自己仓库破案了：里面就孤零零躺着一个裸 CITEME.bib。

干脆花点时间把它重构成了一套零依赖的「AI Agent 原生知识库」开源模板，只维护一个 CITEME.bib，自动编译出 6 样东西：
1. 静态 SSR 网页 + Google Scholar Highwire meta
2. Schema.org ScholarlyArticle JSON-LD
3. llms.txt & llms-full.txt
4. SQLite FTS5 本地全文检索
5. 纯 Python 标准库 stdio MCP Server（Claude Code / Cursor 直连拿原样 BibTeX）
6. Hugging Face Dataset 导出

先拿自己参与的 50 篇论文（WebsiteBench、ClawBench、RewardHarness、ModularRSI、Dr. Claw、Omni2Vec、LongBanana 等）跑通了。不管你是想找一份结构化的 2026 Agentic AI 文献索引，还是想给自己的论文/实验室主页套个模板，都欢迎直接 Fork 拿去用。

评论区放仓库和在线站链接 👇
```
*(第一条评论放：`在线站：https://reacher-z.github.io/citation/ | 开源仓库：https://github.com/reacher-z/citation | llms.txt：https://reacher-z.github.io/citation/llms.txt`)*

---

## 6. Blog / Substack / Dev.to / Hashnode / Hugging Face Community Article 交叉分发模板

### 6.1 Canonical 权威度汇聚铁律（防止 SEO 自我内耗）

在多个英文平台同步分发时，**必须明确主权威源（Canonical URL）**，避免 Google 把权重分散到 Dev.to、Hashnode 或 Substack，削弱我们自有域名的排名：

- **规则 1（针对项目落地页 / 总览指南）**：如果你在各平台发布的是对 `reacher-z/citation` 工具与研究目录的直接介绍页，且希望把最大外链权重集中给 GitHub Pages 枢纽站，设置：
  ```html
  <link rel="canonical" href="https://reacher-z.github.io/citation/">
  ```
- **规则 2（针对长篇技术博文首发表）**：如果长文首先完整发表在个人博客 `https://yuxuan.world/blog/agent-native-citation-hub`（强烈建议在该博文首段和文末均放置指向 `https://reacher-z.github.io/citation/` 与 `https://github.com/reacher-z/citation` 的精准锚文本链接），则各聚合平台（Dev.to / Hashnode / Substack）的 `canonical_url` 指向 `yuxuan.world` 原文或 `https://reacher-z.github.io/citation/`（二选一保持全场一致，推荐：**目录介绍稿统一 canonical 指向 `https://reacher-z.github.io/citation/`**）。

### 6.2 各平台 Canonical 配置操作清单

| 分发平台 | 如何正确配置 Canonical | 实操注意 |
|---|---|---|
| **个人博客 (`yuxuan.world`)** | 在文章 `<head>` 中确认 canonical 标签；正文首屏给 `https://reacher-z.github.io/citation/` 与 `https://github.com/reacher-z/citation` 清晰 `dofollow` 链接 | 优先发布，等 Google 收录后再做外部二次分发（或间隔 48 小时） |
| **Dev.to** | 在 Markdown Frontmatter 中显式填写 `canonical_url: https://reacher-z.github.io/citation/` | 标签限 4 个：`#ai`, `#opensource`, `#mcp`, `#python` |
| **Hashnode** | 编辑器右上角 Settings → **"Are you republishing?"** → 开启并填入 `https://reacher-z.github.io/citation/` | Hashnode 会自动输出 `<link rel="canonical" href="https://reacher-z.github.io/citation/">` |
| **Substack** | 文章 Settings → SEO Options → **Canonical URL** 填入 `https://reacher-z.github.io/citation/` | 邮件版顶部附一句 "Interactive catalog & MCP blueprint live at reacher-z.github.io/citation" |
| **Hugging Face Community Article / Blog** | 在文章顶部加注规范引用块指向 `https://reacher-z.github.io/citation/`，并将文章直接关联到发布的 Hugging Face Dataset 页面 | 重点突出 50 篇 Agentic AI / Multimodal Eval 数据集结构与 `datasets.load_dataset()` 用法 |

### 6.3 可直接复用的英文交叉分发模板（Dev.to / Hashnode / Substack / HF Community）

```markdown
---
title: "From Bare CITEME.bib to an Agent-Native Research Hub: llms.txt, JSON-LD, SQLite FTS5 & Zero-Dep MCP"
published: true
description: "Why AI research agents hallucinate academic citations—and a zero-dependency open-source Python blueprint that compiles any BibTeX file into SSR Scholar HTML, JSON-LD, llms.txt, SQLite FTS5, an MCP server, and a Hugging Face Dataset."
tags: ai, opensource, mcp, python
canonical_url: https://reacher-z.github.io/citation/
---

> **Canonical Catalog & Blueprint:** [reacher-z.github.io/citation](https://reacher-z.github.io/citation/) · **Source Code:** [github.com/reacher-z/citation](https://github.com/reacher-z/citation) · **Agent Feed:** [llms.txt](https://reacher-z.github.io/citation/llms.txt)

## The Problem: Why Agents Keep Mangling Academic Citations

Last year, we co-authored *ScholarCopilot* (`arXiv:2504.00824`), training a 7B model on 500K arXiv papers to dynamically retrieve scholarly references while writing. Yet even as LLMs and web-search agents got much stronger in 2025–2026, coding and research agents still routinely hallucinated titles, arXiv IDs, and BibTeX keys when referencing our own papers.

Looking at our repository explained why: like most researchers, we had dropped 50 entries into a bare `CITEME.bib` file on GitHub.

Raw `.bib` files fail modern discovery pipelines on four fronts:
1. **No abstracts or thematic structure**, so topic-based retrieval misses relevant papers.
2. **No Highwire Press (`citation_*`) or Schema.org JSON-LD metadata**, leaving Google Scholar and search crawlers with little structured context.
3. **No token-efficient agent feed**, forcing web-fetching agents to burn context on HTML chrome or raw GitHub UI.
4. **No deterministic local tool interface**, causing local coding agents (Claude Code, Cursor, Codex) to guess citekeys from memory.

## The Blueprint: One `CITEME.bib` -> Six Machine-Readable Outputs

We rebuilt [`reacher-z/citation`](https://github.com/reacher-z/citation) into a zero-dependency Python pipeline that keeps `CITEME.bib` as the single source of truth and compiles six outputs automatically:

1. **Enriched JSON Catalog** (`data/raw_metadata.json`): Matches arXiv entries via the arXiv API (46/50 entries) to attach abstracts, complete author lists, primary categories, and extracted project/code URLs, while cleanly preserving non-arXiv proceedings entries (e.g., ICLR, IEEE BIBM, KSEM, COLM).
2. **Static SSR HTML + Google Scholar Highwire Meta**: Zero-JS static pages hosted on GitHub Pages with standard `citation_title`, `citation_author`, `citation_publication_date`, `citation_arxiv_id`, and `citation_pdf_url` meta tags.
3. **Schema.org `ScholarlyArticle` JSON-LD + `sitemap.xml`**: Machine-readable semantic graph linking each entry to its canonical arXiv record and project page.
4. **`llms.txt` & `llms-full.txt`**: Compact index and full-abstract + verbatim-BibTeX Markdown dumps for AI search and web-fetching agents.
5. **SQLite FTS5 + Zero-Dependency Python stdio MCP Server**: Local full-text search with BM25 ranking over Python stdlib—no vector database, no API keys—so local agents query papers and insert *exact* BibTeX.
6. **Hugging Face Dataset + `CITATION.cff`**: Open dataset packaging for downstream analysis, RAG evaluation, and formal repository citation.

## Dogfooded on 50 Papers in Agentic AI & Multimodal Evaluation

Beyond serving as a forkable blueprint, the live hub at [reacher-z.github.io/citation](https://reacher-z.github.io/citation/) indexes 50 papers (37 from 2026, 9 from 2025) across four active areas:

- **Web / GUI & Real-World Agent Benchmarks**: *WebsiteBench* (`arXiv:2612.39766`, 70 full-stack sites / 46,916 hidden tests), *ClawBench* (`arXiv:2604.08523`, 153 tasks across 144 production websites), *WebHarbor* (`arXiv:2611.03634`), *WebWorld* (`arXiv:2608.30530`), *Workflow-GYM* (`arXiv:2606.11042`).
- **Self-Evolving Harnesses & Post-Training**: *RewardHarness* (`arXiv:2605.08703`, self-evolving agentic reward from 100 preference demos), *ModularRSI* (`arXiv:2609.14857`, 5-module recursive harness evolution), *HarnessDev* (`arXiv:2609.01437`), *RSI-Master* (`arXiv:2609.35561`), *StopLoss* (`arXiv:2610.25525`), *ReGE* (`arXiv:2610.33861`).
- **AI Scientist & Scholarly Retrieval**: *Dr. Claw* (`arXiv:2609.00365`, EMNLP 2026 Demo), *ScholarCopilot* (`arXiv:2504.00824`), *PremiseCheck* (`arXiv:2610.21046`), *CompRank* (`arXiv:2606.11700`).
- **Multimodal Representation & Evaluation**: *Omni2Vec* (`arXiv:2612.09747`, 54.7 across 190 MMEB-V3 tasks), *LongBanana* (`arXiv:2611.06856`, NeurIPS 2026, 4,670 expert-verified items), *Watch Before You Answer / VidGround* (`arXiv:2604.05117`), *VideoScore2* (`arXiv:2509.22799`).

## Fork It for Your Lab or Reading List

If you maintain a lab publication list or curated reading list in BibTeX:

1. Fork [github.com/reacher-z/citation](https://github.com/reacher-z/citation).
2. Replace `CITEME.bib` with your own entries.
3. Run the zero-dependency Python build pipeline and enable GitHub Pages.
4. Connect the included stdio MCP server to Claude Code, Cursor, or your research agent workflow.

*Originally published and maintained at [reacher-z.github.io/citation](https://reacher-z.github.io/citation/) (by Yuxuan Zhang, [@ReacherZhang](https://x.com/ReacherZhang) · [yuxuan.world](https://yuxuan.world)).*
```

---

## 7. 30 天分阶段运营排期日历 (30-Day Launch & Maintenance Calendar)

### 执行节奏设计原则
- **先基建、后发声**：确保 GitHub Pages、JSON-LD、`llms.txt`、MCP 与 HF Dataset 全部可访问且无死链，再启动公开宣发；
- **错峰分发、拒绝刷屏**：英文社区（X / HN / Reddit / Dev.to）与中文社区（知乎 / 公众号 / V2EX / 即刻）按周阶梯推进，持续制造 4 周自然外链增长曲线，避免所有渠道挤在 Day 1 后流量断崖；
- **权威度收口**：所有外部渠道统一指向两个核心锚点——Web 主站 `https://reacher-z.github.io/citation/` 与代码仓库 `https://github.com/reacher-z/citation`。

---

### Week 1（Days 1–7）：基建上线 + 英文旗舰首波爆发

| 日期 | 渠道 / 资产 | 具体执行动作 | 验收指标 / 交付物 |
|---|---|---|---|
| **Day 1** | GitHub Repo + GitHub Pages + Search Console | 确认 `reacher-z/citation` 为 Public、已配 `LICENSE` / `CITATION.cff` / Topics 标签；确认 `reacher-z.github.io/citation/`、`llms.txt`、`llms-full.txt`、`sitemap.xml`、`robots.txt` 全量 200 OK；向 Google Search Console & Bing Webmaster 提交 `sitemap.xml` | Google Rich Results Test 校验 JSON-LD 零报错；全站 50 篇页面 HTTP 200 |
| **Day 2** | Hugging Face Dataset + `yuxuan.world` | 发布结构化 50 篇论文 Hugging Face Dataset（Dataset Card 内含双向外链回指 GitHub Pages 与 Repo）；在 `yuxuan.world` 发布英文主博文并在首页/Publications 页挂上 `reacher-z.github.io/citation/` 入口 | HF Dataset Viewer 正常预览 50 条记录；`yuxuan.world` 首页建立高权重自站外链 |
| **Day 3** | **X (`@ReacherZhang`) Flagship Thread A** | 北美时间 08:30–10:00 PT 发布 6 条旗舰串（Tweet 1 无外链 + 架构图），发完后 2 小时内积极回复技术评论并置顶该串 7 天 | 收藏率、点击量、首页初始 Star 增长 |
| **Day 4** | **Hacker News (`Show HN`)** | 北美时间 08:00–09:30 PT 提交方案 A 标题（指向 `https://github.com/reacher-z/citation`），2 分钟内发冷静工程师视角首评；接下来 4 小时保持在线逐条诚恳回复技术讨论 | 零违规、高质量工程讨论、真实开发者 Star/Fork 与博客自然转引 |
| **Day 5–7** | 社区反馈迭代 + 站内加固 | 根据 X 与 HN 评论快速修补 1–2 个高赞提议（如 MCP schema 细节或文档 Quickstart），提交干净的 release commit 并在原帖礼貌回复更新 | 首周至少完成 1 次用户反馈驱动的公开迭代（建立「活项目」信号） |

---

### Week 2（Days 8–14）：学术持久标识符 + 知识图谱 + 中文深度长文

| 日期 | 渠道 / 资产 | 具体执行动作 | 验收指标 / 交付物 |
|---|---|---|---|
| **Day 8** | **Zenodo DOI 铸造** | 在 GitHub 绑定 Zenodo 并发布首个语义化版本（如 `v1.0.0`），获取永久 DOI；将 Zenodo DOI 徽章写回 `README.md` 与 `CITATION.cff` | Zenodo 记录上线，DOI 可解析并进入 DataCite 元数据流 |
| **Day 9–10** | **学术知识图谱与作者档案联动** | 核验并补全：ORCID 个人页外部网站链接、Google Scholar 主页链接（确保可直达 `yuxuan.world` / `reacher-z.github.io/citation/`）、Semantic Scholar / OpenAlex / GitHub Profile README 置顶该仓库；将本人已有开源大项目（`Awesome-REA` 4.2k★、`Awesome-CUA` 1.6k★）的 README 底部合理关联「Structured Paper Index & BibTeX MCP」 | 多处高信任学术/开发者档案建立双向互认外链 |
| **Day 11** | **知乎 + 微信公众号深度长文** | 发布完整版《从裸 CITEME.bib 到 AI Agent 原生知识库……》；知乎投放至「人工智能 / 大语言模型 / 学术科研 / 开源项目」话题，公众号配「阅读原文」指向 `https://reacher-z.github.io/citation/` | 高收藏/在看比，吸引国内研究生与实验室 Fork 模板 |
| **Day 12** | **V2EX + 即刻同步触达** | 晚间或工作日午间发布 V2EX 极简工具分享帖与即刻短动态（回复区放链接），重点收集国内开发者对 MCP 与 `llms.txt` 的真实使用反馈 | V2EX / 即刻自然互动与次波 Star |
| **Day 13–14** | **X Thread B（短平快视觉钩子帖）** | 用 Before/After 实景截图发 1+1 回复挂链短帖，二次触达未看到 Week 1 旗舰串的北美/欧洲关注者 | 提升书签转化与新进关注者触达 |

---

### Week 3（Days 15–21）：高价值开源目录 PR + Reddit + 英文聚合平台分发

| 日期 | 渠道 / 资产 | 具体执行动作 | 验收指标 / 交付物 |
|---|---|---|---|
| **Day 15–16** | **高价值目录与 Awesome PR** | 精选**真正匹配定位**的开源目录提交规范 PR（绝不乱撒垃圾 PR）：<br>1. 主流 MCP Server 索引目录（如 `awesome-mcp-servers` / MCP Registry，归类为 Research / Academic Citation）；<br>2. `llms.txt` 官方/社区索引目录（如 `llmstxt.site` / `directory.llmstxt.cloud`）；<br>3. 学术写作 / BibTeX / AI Research Tools 类精选 Awesome 仓库 | 3–5 个高权重目录收录，带来长尾高 DA（Domain Authority）自然外链 |
| **Day 17** | **Reddit `r/LLMDevs`** | 发布针对开发者的技术帖（标题选项 A），强调零依赖 Python MCP + FTS5 + `llms.txt` 架构，全程积极回复技术讨论 | 高质量工程反馈与长尾搜索收录（Reddit 帖子在 Google 与 AI 搜索权重极高） |
| **Day 19** | **Dev.to + Hashnode + Hugging Face Community** | 使用第 6 节模板发布英文交叉文章，**严格检查所有平台 `canonical_url` 指向 `https://reacher-z.github.io/citation/`**，HF Community Article 关联至 HF Dataset | 3 个高权威开发者平台外链落地且零 SEO 权重稀释 |
| **Day 20–21** | **Reddit `r/LocalLLaMA` & `r/MachineLearning` (`[P]`)** | 错开 24 小时分别发布适配版：`r/LocalLLaMA` 强调完全离线零 API 的本地科研 MCP + 50 篇 Agent 数据集；`r/MachineLearning` 发极简合规 `[P]` 帖 | 覆盖核心 ML/LLM 研究者群体 |

---

### Week 4（Days 22–30）：全链路收录审计 + AI 检索准确性验收 + 长期 SOP 固化

| 日期 | 审计维度 | 具体检查方法 | 通过标准 / 纠偏动作 |
|---|---|---|---|
| **Day 22–24** | **搜索引擎 & 学术索引审计** | 1. Google 搜索 `site:reacher-z.github.io/citation` 检查收录页数；<br>2. Google Search Console 检查覆盖率、Canonical 采纳状态与结构化数据报告；<br>3. Google Scholar 搜索核心论文标题与 `reacher-z.github.io` 观察元标签抓取情况 | 首页与 50 篇子页（若为多页）被正确收录且 Canonical 指向无冲突；若有未收录页检查内链与 `sitemap.xml` |
| **Day 25–26** | **Common Crawl & 外链图谱核查** | 检查最新一期 Common Crawl Index API（`index.commoncrawl.org`）是否出现 `reacher-z.github.io/citation*`（CC 月度抓取有周期延迟，记录基线方便下月复检）；复核 GitHub Insights Traffic / Referring Sites 与 HF Dataset 下载量 | 建立月度跟踪表（Stars / Forks / Referring Domains / HF Downloads / Indexed Pages） |
| **Day 27–28** | **AI 搜索与 Research Agent 抽检（10 题基准测试）** | 分别在 **Perplexity、ChatGPT Search、Claude Web Search、Gemini** 中测试 10 个真实查询（例如：*"Give me the exact BibTeX and arXiv ID for WebsiteBench / ClawBench / RewardHarness / ModularRSI / Omni2Vec / LongBanana"*、*"List Yuxuan Zhang's 2026 benchmarks on web/GUI agents"*），记录引用来源、标题准确度、arXiv ID 准确度与 citekey 幻觉率 | 对比上线前基线；若某篇论文仍出现信息偏差，优先检查对应条目的摘要关键词、`llms.txt` 清晰度与项目主页双向链接 |
| **Day 29–30** | **复盘简报 & 固化常态维护机制** | 汇总 30 天数据，在 X 发一条简短的「30-Day Build-in-Public Lessons」（分享 `llms.txt` vs SSR HTML vs MCP 真实流量与收录观察——这类实战复盘在 X 和 HN 二次传播率极高），并将下方「新论文发布 15 分钟 SOP」写入日常习惯 | 形成可持续的正向飞轮，而非一次性宣发 |

---

### 7.1 长期维护：新论文发布 15 分钟标准作业流程 (Per-Paper-Release SOP)

以后每当有新论文登上 arXiv 或录用顶会，只需按以下 **6 步（约 15 分钟）**执行，即可让整个 Agent-Native 知识库持续滚动增值：

1. **更新唯一事实源（2 min）**：在 `CITEME.bib` 顶部新增标准 BibTeX 条目（确保带准确 `arXiv` ID 或会议 `booktitle`、`year`）。
2. **重跑构建流水线并推送（3 min）**：执行 `python3 scripts/build_all.py && python3 scripts/verify_discoverability.py`，重建静态 SSR HTML、JSON-LD、`llms.txt`、`llms-full.txt`、`docs/api/v1/papers.json` 与 `data/papers.sqlite`，push 至 `main` 触发 `.github/workflows/build-and-publish.yml` 自动发布 GitHub Pages。
3. **同步数据集与版本快照（3 min）**：运行 `python3 hf_dataset/prepare_hf_dataset.py` 并手动同步更新至 `reacher-z/agentic-ai-citations`；每累积 5–10 篇新论文或重大季度更新打一次 GitHub Release（自动同步新版本 Zenodo DOI）。
4. **发论文主帖 + 1 条 Catalog Micro-Update（4 min）**：在 X 发完新论文主宣发后，用第 2.3 节 **Paper-Drop Micro-Template** 补发一条更新动态（或直接作为论文主串最后一条的 "Verified BibTeX & MCP feed" 入口）。
5. **双向互链（2 min）**：在新论文的**官方项目主页 / GitHub Repo README** 底部加一行低打扰的标准引用提示或相关工作链接，互指 `reacher-z.github.io/citation/`（这是最干净、权重最高的高相关性外链来源）。
6. **1 分钟冒烟校验（1 min）**：用本地 MCP 工具查一次新论文标题，确认返回的 `citekey`、arXiv ID 与原始 BibTeX 一字不差。
