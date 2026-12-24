# 学术知识图谱、Hugging Face 与全网爬虫索引运维手册

本手册面向 **Yuxuan Zhang (`reacher-z`)** 的 50 篇论文引用语料库（GitHub: `https://github.com/reacher-z/citation` · Citation Hub: `https://reacher-z.github.io/citation/` · 个人主页: `https://yuxuan.world` · X: `@ReacherZhang`），提供一套**可直接复制执行、零水分**的索引落地操作指南。

核心目标：将全部 50 篇论文（46 篇 arXiv + 4 篇顶会论文）及结构化元数据永久沉淀到 **AI 实验室训练数据源**（Hugging Face Hub、Software Heritage / The Stack v2、Common Crawl）、**实时 AI 搜索入口**（Bing / IndexNow → ChatGPT Search & Perplexity、Google Search）以及 **开放学术知识图谱**（Zenodo DOI → DataCite → OpenAIRE → OpenAlex、Semantic Scholar、ORCID、Google Scholar、DBLP、Wikidata）。

---

## 0. 执行总览与优先级路线图

| 阶段 | 渠道 | 预计耗时 | 核心收益 |
| :--- | :--- | :---: | :--- |
| **Day 1（最高优先级）** | **ORCID + arXiv 绑定 & BibTeX 导入** | 15 分钟 | 解决同名“Yuxuan Zhang”身份消歧总枢纽，自动联动 OpenAlex / DataCite / Crossref |
| **Day 1（最高优先级）** | **Hugging Face Dataset 发布 + 旗舰论文认领** | 25 分钟 | 进入 AI 实验室（OpenAI / Anthropic / Google / DeepSeek / Qwen）与研究 Agent 高频索引源 |
| **Day 1（最高优先级）** | **Zenodo + GitHub 绑定 & 发布 `v1.0.0`** | 15 分钟 | 铸造永久 Concept DOI，自动传播至 DataCite → OpenAIRE → OpenAlex → Google Scholar |
| **Day 1（最高优先级）** | **Software Heritage Save Code Now** | 5 分钟 | 永久代码归档，进入 BigCode **The Stack v2 / StarCoder** 预训练上游 |
| **Day 2** | **Google Search Console + Bing Webmaster + IndexNow** | 20 分钟 | 48 小时内加速收录 `reacher-z.github.io/citation/` 并直达 ChatGPT Search / Copilot / Perplexity |
| **Day 2** | **Wayback Machine 批量归档 + Common Crawl 验证** | 15 分钟 | 永久网页快照 + 种子外链引导 Common Crawl 收录 |
| **Week 1** | **HF Daily Papers 全量 46 篇认领 + 代码链接关联** | 30 分钟 | 每篇论文在 HF Hub 均展示作者徽章与项目/GitHub 链接 |
| **Week 1** | **Semantic Scholar / OpenAlex / Google Scholar / DBLP 清洗** | 30 分钟 | 合并同名碎片画像、补全缺少年份/会议版本 |
| **Week 2** | **Wikidata 旗舰基准与系统实体构建（QuickStatements）** | 30 分钟 | 为 `WebsiteBench`、`ClawBench`、`RewardHarness`、`LongBanana` 等建立结构化知识图谱节点 |

---

## 1. Hugging Face Hub：发布数据集 + 全量 46 篇 arXiv 论文认领

Hugging Face Hub 是当前大模型研究社区与 AI Research Agent 检索论文、基准和元数据的第一入口。需要同步完成**两部分**：① 发布结构化数据集 `reacher-z/agentic-ai-citations`；② 在 Hugging Face Papers 认领全部 46 篇 arXiv 论文并关联 GitHub/项目主页。

### 1.1 发布 `reacher-z/agentic-ai-citations` 数据集

> **前置检查**：确保已在本地成功生成 `hf_dataset/data/train.jsonl`（50 条记录，340+ KB）。如需同时生成本地 Parquet，可先安装 `pyarrow`（不装也没关系，HF Hub 会自动在后台转 Parquet）。

```bash
# 1) 安装 / 升级 Hugging Face CLI（可选同时安装 pyarrow 以生成本地 Parquet）
pip install -U huggingface_hub
# pip install pyarrow   # 可选：若安装了 pyarrow，prepare_hf_dataset.py 会同时写出 data/train.parquet

# 2) 重新生成最新数据集分片（优先读取 data/papers.json，自动回退 data/raw_metadata.json）
cd /path/to/citation
python3 hf_dataset/prepare_hf_dataset.py

# 3) 登录 Hugging Face（建议使用带 write 权限的 Fine-grained Token）
huggingface-cli login

# 4) 首次创建公开 Dataset 仓库
huggingface-cli repo create agentic-ai-citations --repo-type dataset

# 5) 上传 Dataset Card（README.md）与数据文件（不上传构建脚本）
huggingface-cli upload reacher-z/agentic-ai-citations hf_dataset/ . \
  --repo-type dataset \
  --include "README.md" "data/*" \
  --commit-message "Publish Agentic AI & Multimodal Research Citation Corpus (50 papers)"
```

> **注**：在 `huggingface_hub >= 0.34` 中，官方也支持更短的 `hf upload` 别名（参数完全一致）；`huggingface-cli upload` 仍兼容可用。

**发布后必查 3 件事**：
1. 打开 `https://huggingface.co/datasets/reacher-z/agentic-ai-citations`，确认 **Dataset Viewer** 正常预览 50 行记录且 YAML 标签无报错。
2. 在 Hugging Face 个人主页创建一个公开 **Collection**（例如 `Yuxuan Zhang — Agentic AI & Multimodal Benchmarks`），把 `reacher-z/agentic-ai-citations`、你的模型/数据集以及所有已认领的旗舰论文收进同一个 Collection，提升站内交叉推荐权重。
3. 在本仓库 `README.md` 与 `https://yuxuan.world` 添加双向链接指向 `https://huggingface.co/datasets/reacher-z/agentic-ai-citations`。

---

### 1.2 在 Hugging Face Daily Papers 认领全部 46 篇 arXiv 论文并关联代码/项目

**为什么必须做**：
- 访问任意 `https://huggingface.co/papers/<arxiv_id>` 时，如果该论文尚未被 HF 索引，访问页面（或通过 `https://huggingface.co/papers` 点击 **Submit a paper**）会自动从 arXiv 拉取元数据建页。
- 点击论文页作者栏你的名字 → **Claim authorship**，经 HF 审核通过后，论文会绑定到你的 HF Profile（`https://huggingface.co/reacher-z`），并允许你在页面直接编辑 **GitHub Repo URL**、**Project Page**、关联 HF Models / Datasets / Spaces！
- 在 **Dataset Card / Model Card** 的 YAML 里写入 `arxiv:2612.39766` 等标签（或在论文页点击 **Link model/dataset**）可双向打通流量。

**步骤 A：批量检测 46 篇 arXiv 论文在 Hugging Face Papers 的收录状态**

在仓库根目录运行以下零依赖单行脚本，查看哪些论文已在 HF 建页、哪些尚未建页或缺少 GitHub 链接：

```bash
python3 - <<'PY'
import json, urllib.request, urllib.error, time

rows = [json.loads(line) for line in open("hf_dataset/data/train.jsonl", encoding="utf-8")]
arxiv_rows = [r for r in rows if r["arxiv_id"]]
print(f"Checking {len(arxiv_rows)} arXiv papers on Hugging Face Papers API...\n")

missing = []
for r in arxiv_rows:
    aid = r["arxiv_id"]
    url = f"https://huggingface.co/api/papers/{aid}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "citation-indexer/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            gh = data.get("githubRepo") or "-"
            upvotes = data.get("upvotes", 0)
            print(f"[OK]      {aid} | upvotes={upvotes:3d} | gh={gh} | https://huggingface.co/papers/{aid}")
    except urllib.error.HTTPError as e:
        print(f"[MISSING] {aid} | HTTP {e.code} | Submit: https://huggingface.co/papers/{aid}")
        missing.append(aid)
    except Exception as e:
        print(f"[ERROR]   {aid} | {e}")
    time.sleep(0.3)

print(f"\nDone. Missing on HF Papers: {len(missing)} -> {missing}")
PY
```

**步骤 B：全部 46 篇 arXiv 论文认领 & 关联清单**

按发布时间倒序排列（带 ⭐ 为你第一作者或核心旗舰基准，建议优先认领并在页面补充 GitHub / Project Page / 关联数据集 `reacher-z/agentic-ai-citations`）：

| # | arXiv ID | Citekey | 论文标题 | HF Papers 页面（认领入口） | 建议关联的项目 / 代码链接 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `2612.39766` | `zhang2026websitebench` | ⭐ **WebsiteBench**: Can AI Agents Rebuild Websites through Browser Exploration? | [HF Paper](https://huggingface.co/papers/2612.39766) | [Project](https://website-bench.com/) |
| 2 | `2612.09747` | `lu2026omni2vec` | ⭐ **Omni2Vec**: From Omni-Modal Language Models to Unified Embeddings | [HF Paper](https://huggingface.co/papers/2612.09747) | [GitHub](https://github.com/EIT-NLP/Omni2Vec) |
| 3 | `2611.06856` | `cao2026longbanana` | ⭐ **LongBanana**: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis *(NeurIPS 2026 E&D)* | [HF Paper](https://huggingface.co/papers/2611.06856) | [Project](https://long-banana.com/) |
| 4 | `2611.06518` | `zheng2026emoreward` | **EmoReward**: Self-Evolving Reward Calibration for Emotional Video Generation RL | [HF Paper](https://huggingface.co/papers/2611.06518) | [Project](https://emoreward-project.github.io/) |
| 5 | `2611.03743` | `xiang2026evomemstate` | **EvoMemState**: Evolving Memory State for Personal Agents | [HF Paper](https://huggingface.co/papers/2611.03743) | [GitHub](https://github.com/XMUDeepLIT/EvoMemState) |
| 6 | `2611.03634` | `wang2026webharbor` | **WebHarbor**: Docking real websites for evolving GUI agent environments | [HF Paper](https://huggingface.co/papers/2611.03634) | [GitHub](https://github.com/aiming-lab/WebHarbor) |
| 7 | `2610.33861` | `liang2026rege` | **ReGE**: Stronger Agents through Experience Synthesis | [HF Paper](https://huggingface.co/papers/2610.33861) | 如有公开仓库请补充 |
| 8 | `2610.30949` | `yang2026iquest` | **IQuest-Q1**: Advancing Foundation Capabilities for Agentic CLI Systems | [HF Paper](https://huggingface.co/papers/2610.30949) | 如有 HF 模型权重页请关联 |
| 9 | `2610.25525` | `liang2026stoploss` | **StopLoss**: Teaching Agents to Predict Failure and Stop Early | [HF Paper](https://huggingface.co/papers/2610.25525) | 如有公开仓库请补充 |
| 10 | `2610.21046` | `song2026premisecheck` | **PremiseCheck**: Efficient Fact-Checking of Human and AI Peer Reviews | [HF Paper](https://huggingface.co/papers/2610.21046) | [GitHub](https://github.com/OpenLAIR/PremiseCheck) |
| 11 | `2610.20951` | `song2026lev` | **LEV**: Thinking Fast and Deep with Looped Decision Models | [HF Paper](https://huggingface.co/papers/2610.20951) | [GitHub](https://github.com/OpenLAIR/lev) |
| 12 | `2610.02488` | `zhao2026harnessing` | **Harnessing LLMs as Agents**: What Does It Cost? | [HF Paper](https://huggingface.co/papers/2610.02488) | 如有公开仓库请补充 |
| 13 | `2609.36388` | `jin2026persona` | **Persona Dosing**: Calibrated Activation Steering for Graded Trait Control | [HF Paper](https://huggingface.co/papers/2609.36388) | 如有公开仓库请补充 |
| 14 | `2609.35561` | `du2026rsi` | **RSI-Master**: Structuring experiments to guide autonomous model improvement | [HF Paper](https://huggingface.co/papers/2609.35561) | 如有公开仓库请补充 |
| 15 | `2609.34151` | `zhang2026self` | **Self-Evolving Agents via Likelihood-Guided Tool-Space Optimization** | [HF Paper](https://huggingface.co/papers/2609.34151) | 如有公开仓库请补充 |
| 16 | `2609.14857` | `wu2026modularrsi` | ⭐ **ModularRSI**: Modular and generalizable recursive harness self-improvement | [HF Paper](https://huggingface.co/papers/2609.14857) | 如有公开仓库请补充 |
| 17 | `2609.07784` | `peng2026xdailybench` | **xDailyBench**: Benchmarking LLMs on Professional Consultation for Real-Life Problems | [HF Paper](https://huggingface.co/papers/2609.07784) | 如有公开仓库请补充 |
| 18 | `2609.01437` | `wu2026harnessdev` | ⭐ **HarnessDev**: Can LLMs Create and Evolve Their Own Agent Harness? | [HF Paper](https://huggingface.co/papers/2609.01437) | [Project](https://self-developing-agents.github.io/) |
| 19 | `2609.00365` | `song2026dr` | ⭐ **Dr. Claw**: An AI Scientist Workspace for Vibe Research *(EMNLP 2026 Demo)* | [HF Paper](https://huggingface.co/papers/2609.00365) | [GitHub](https://github.com/OpenLAIR/dr-claw) |
| 20 | `2608.31111` | `wu2026aspire` | **Aspire**: Can Models Self-Evolve from Vague Goals? | [HF Paper](https://huggingface.co/papers/2608.31111) | [Project](https://self-developing-agents.github.io/) |
| 21 | `2608.31100` | `shi2026s3gym` | **S3Gym**: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement? | [HF Paper](https://huggingface.co/papers/2608.31100) | 如有公开仓库请补充 |
| 22 | `2608.30530` | `wu2026webworld` | **WebWorld**: The Browser as a World Model for Self-Improving Web Code *(EMNLP Main)* | [HF Paper](https://huggingface.co/papers/2608.30530) | 如有公开仓库请补充 |
| 23 | `2608.19583` | `he2026vgi` | **VGI-BENCH**: Probing Visual Intelligence in Video Generation Models | [HF Paper](https://huggingface.co/papers/2608.19583) | [Project](https://hexuan21.github.io/VGI-Bench/) |
| 24 | `2608.17800` | `zhu2026startupbench` | **StartupBench**: Benchmarking General-Purpose Agents on Market-Validated End-to-End Workflows | [HF Paper](https://huggingface.co/papers/2608.17800) | 如有公开仓库请补充 |
| 25 | `2608.14015` | `fan2026medclaw` | **MedClaw**: Heuristic Agent Harness for Long-Horizon Surgical Video Reasoning | [HF Paper](https://huggingface.co/papers/2608.14015) | [Project](https://fyycs.github.io/medclaw/) |
| 26 | `2607.15933` | `fang2026distributional` | **Distributional Matching for Vector Quantization**: A Unified Theoretical and Empirical Framework | [HF Paper](https://huggingface.co/papers/2607.15933) | 如有公开仓库请补充 |
| 27 | `2607.12463` | `wang2026function` | **Function-Aware Fill-in-the-Middle** as Mid-Training for Coding Agent Foundation Models | [HF Paper](https://huggingface.co/papers/2607.12463) | 如有公开仓库请补充 |
| 28 | `2607.04733` | `wang2026lp` | **LP-SFT**: Local-Preserving Supervised Fine-Tuning via Multimodal Entropy Structure | [HF Paper](https://huggingface.co/papers/2607.04733) | 如有公开仓库请补充 |
| 29 | `2606.18195` | `luo2026learning` | **Learning from the Self-future**: On-policy Self-distillation for dLLMs *(NeurIPS 2026)* | [HF Paper](https://huggingface.co/papers/2606.18195) | [GitHub](https://github.com/xingzhejun/d-OPSD) |
| 30 | `2606.11700` | `lu2026comprank` | **CompRank**: Efficient LLM Reranking via Token-Level Compression and Decoding-Free Scoring | [HF Paper](https://huggingface.co/papers/2606.11700) | 如有公开仓库请补充 |
| 31 | `2606.11042` | `zhu2026workflow` | **Workflow-gym**: Towards long-horizon evaluation of computer-use agentic tasks | [HF Paper](https://huggingface.co/papers/2606.11042) | 如有公开仓库请补充 |
| 32 | `2606.06741` | `yan2026openskill` | **OpenSkill**: Open-World Self-Evolution for LLM Agents | [HF Paper](https://huggingface.co/papers/2606.06741) | [GitHub](https://github.com/OpenLAIR/OpenSkill) |
| 33 | `2606.06113` | `zhang2026and` | **Where, What, Why, and Importance**: Structured Defect Grounding for Text-to-Image Feedback *(NeurIPS 2026)* | [HF Paper](https://huggingface.co/papers/2606.06113) | 如有公开仓库请补充 |
| 34 | `2605.30288` | `wang2026mira` | **MIRA**: Mid-training Rubric Anchoring for Source-Aware Data Selection | [HF Paper](https://huggingface.co/papers/2605.30288) | 如有公开仓库请补充 |
| 35 | `2605.08703` | `zhang2026rewardharness` | ⭐ **RewardHarness**: Self-Evolving Agentic Post-Training | [HF Paper](https://huggingface.co/papers/2605.08703) | [Project](https://rewardharness.com) |
| 36 | `2604.08523` | `zhang2026clawbench` | ⭐ **ClawBench**: Can AI Agents Complete Everyday Online Tasks? | [HF Paper](https://huggingface.co/papers/2604.08523) | [Project](https://claw-bench.com) |
| 37 | `2604.05117` | `zhang2026watch` | ⭐ **Watch Before You Answer**: Learning from Visually Grounded Post-Training | [HF Paper](https://huggingface.co/papers/2604.05117) | [Project](http://vidground.etuagi.com) |
| 38 | `2510.02190` | `yao2025dr` | **Dr. Bench**: A Multidimensional Evaluation for Deep Research Agents | [HF Paper](https://huggingface.co/papers/2510.02190) | 如有公开仓库请补充 |
| 39 | `2509.22799` | `he2025videoscore2` | ⭐ **VideoScore2**: Think Before You Score in Generative Video Evaluation | [HF Paper](https://huggingface.co/papers/2509.22799) | [Project](https://tiger-ai-lab.github.io/VideoScore2/) |
| 40 | `2508.20151` | `shen2025intentionreasoner` | **IntentionReasoner**: Facilitating Adaptive LLM Safeguards through Intent Reasoning | [HF Paper](https://huggingface.co/papers/2508.20151) | 如有公开仓库请补充 |
| 41 | `2506.15078` | `fang2025enhancing` | **Enhancing Vector Quantization with Distributional Matching** | [HF Paper](https://huggingface.co/papers/2506.15078) | 如有公开仓库请补充 |
| 42 | `2505.24195` | `wang2025wikigap` | **WikiGap**: Promoting Epistemic Equity by Surfacing Knowledge Gaps across Wikipedia Editions | [HF Paper](https://huggingface.co/papers/2505.24195) | 如有公开仓库请补充 |
| 43 | `2505.20139` | `yang2025structeval` | ⭐ **StructEval**: Benchmarking LLMs' Capabilities to Generate Structural Outputs | [HF Paper](https://huggingface.co/papers/2505.20139) | 如有 Tiger-Lab 仓库/数据集请关联 |
| 44 | `2505.12707` | `he2025plaicraft` | **Plaicraft**: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI | [HF Paper](https://huggingface.co/papers/2505.12707) | 如有 HF 数据集页请关联 |
| 45 | `2504.00824` | `wang2025scholarcopilot` | ⭐ **ScholarCopilot**: Training LLMs for Academic Writing with Accurate Citations | [HF Paper](https://huggingface.co/papers/2504.00824) | 如有 Tiger-Lab 仓库/模型请关联 |
| 46 | `2212.04661` | `zhou2022attention` | **An Attention-Based Multi-Scale Feature Learning Network for Multimodal Medical Image Fusion** | [HF Paper](https://huggingface.co/papers/2212.04661) | — |

> **小技巧**：认领任意 2–3 篇后，使用同一验证邮箱（建议把你的 UBC / arXiv 邮箱添加到 HF Account Emails：`https://huggingface.co/settings/emails`），后续认领会自动加速通过。另外，可以在 `https://huggingface.co/papers` 顶部搜索或直接打开 `https://huggingface.co/papers/<arxiv_id>` 触发自动导入。

---

## 2. Zenodo + GitHub 集成：铸造永久 DOI 并自动传播至学术知识图谱

将 `reacher-z/citation` 接入 **Zenodo** 并发布 GitHub Release 后，CERN 运营的 Zenodo 会立即为该语料库铸造一个 **永久 Concept DOI**（始终指向最新版）和一个 **Version DOI**（指向 `v1.0.0`），并自动向全球学术元数据基础设施广播。

### 2.1 发布前元数据检查（确保 Zenodo 自动抓取高质量字段）

Zenodo 优先读取仓库根目录的 `.zenodo.json` 或 `CITATION.cff`。如果尚未放置 `.zenodo.json`（或想在 `CITATION.cff` 之外补充 `related_identifiers`），可在发布 `v1.0.0` 前在仓库根目录确认元数据包含：
- **Title**: `Agentic AI & Multimodal Research Citation Corpus (Yuxuan Zhang)`
- **Creators**: `Zhang, Yuxuan` + `affiliation`: `University of British Columbia; Tiger Lab` + 你的 **ORCID**（最关键！决定了 OpenAlex / OpenAIRE 是否自动归属到你的学者实体）
- **Upload type**: `dataset`
- **License**: `cc0-1.0`
- **Related identifiers**: 关联 `https://reacher-z.github.io/citation/` (`isSupplementedBy`) 与 `https://huggingface.co/datasets/reacher-z/agentic-ai-citations` (`isIdenticalTo`)

参考 `.zenodo.json` 模板（发布前将 `0000-000X-XXXX-XXXX` 替换为你的真实 ORCID）：

```json
{
  "title": "Agentic AI & Multimodal Research Citation Corpus (Yuxuan Zhang)",
  "upload_type": "dataset",
  "description": "Curated 50-paper bibliography, enriched BibTeX, abstracts, topic taxonomy, and machine-readable metadata corpus authored or co-authored by Yuxuan Zhang (UBC / Tiger Lab), spanning AI agents, GUI/web agents, self-evolving agents (RSI), multimodal generation, and LLM post-training.",
  "creators": [
    {
      "name": "Zhang, Yuxuan",
      "affiliation": "University of British Columbia; Tiger Lab",
      "orcid": "0000-000X-XXXX-XXXX"
    }
  ],
  "license": "cc0-1.0",
  "keywords": [
    "BibTeX",
    "AI Agents",
    "Self-Evolving Agents",
    "GUI Agents",
    "Multimodal Learning",
    "LLM Post-Training",
    "Academic Benchmarks",
    "Citation Corpus"
  ],
  "related_identifiers": [
    {
      "identifier": "https://reacher-z.github.io/citation/",
      "relation": "isDocumentedBy",
      "scheme": "url"
    },
    {
      "identifier": "https://huggingface.co/datasets/reacher-z/agentic-ai-citations",
      "relation": "isIdenticalTo",
      "scheme": "url"
    }
  ]
}
```

### 2.2 绑定 GitHub 并发布 `v1.0.0` 铸造 DOI

1. 打开 [https://zenodo.org/](https://zenodo.org/)，点击右上角 **Log in → Log in with GitHub**，使用 `reacher-z` 账号授权登录。
2. 进入 GitHub 集成配置页：`https://zenodo.org/account/settings/github/`。
3. 点击右上角 **Sync now** 刷新仓库列表，找到 `reacher-z/citation`，将右侧开关拨至 **ON**（此时 Zenodo 自动在仓库中安装 Webhook）。
4. 确保 `reacher-z/publicity` 分支已合并到 `main`，然后在本地创建并推送 `v1.0.0` Release：

```bash
# 确认处于最新 main 分支
git checkout main && git pull origin main

# 创建 annotated tag 并推送
git tag -a v1.0.0 -m "v1.0.0: 50-paper Agentic AI & Multimodal Research Citation Corpus"
git push origin v1.0.0

# 使用 GitHub CLI 发布正式 Release（自动触发 Zenodo 归档与 DOI 铸造）
gh release create v1.0.0 \
  --repo reacher-z/citation \
  --title "v1.0.0 — Agentic AI & Multimodal Research Citation Corpus (50 Papers)" \
  --notes "Initial archival release of Yuxuan Zhang's 50-paper curated BibTeX, structured JSON/JSONL corpus, citation hub (https://reacher-z.github.io/citation/), and Hugging Face dataset export."
```

5. 等待 **1–5 分钟**，刷新 `https://zenodo.org/account/settings/github/`，即可看到 `reacher-z/citation` 旁出现蓝色 DOI 徽章（如 `10.5281/zenodo.XXXXXXX`）。
6. 点进 Zenodo 记录页，复制 **Concept DOI**（页右侧 *"Cite all versions? You can cite all versions by using the DOI 10.5281/zenodo.YYYYYYY"*）的 Markdown Badge，放回 GitHub `README.md` 顶部和 `CITATION.cff` 的 `doi` 字段。

### 2.3 自动下游知识图谱传播链路与验证 URL

铸造 Zenodo DOI 后，无需人工重复提交，元数据会自动按以下链路扩散（用你的实际 DOI 替换 `<DOI>`）：

```text
GitHub Release (v1.0.0)
  └──► Zenodo Record (Concept DOI + Version DOI)
         ├──► DataCite Registry       (数分钟内同步)
         │      ├──► OpenAIRE Graph   (1–2 周自动抓取)
         │      ├──► OpenAlex Works   (1–4 周自动入库，并按 ORCID 归属学者)
         │      └──► Crossref Event Data (被论文引用时自动建立引用边)
         └──► Google Scholar & Semantic Scholar (抓取 Zenodo citation_* meta 标签，2–6 周)
```

**验证命令 / 入口**：

```bash
DOI="10.5281/zenodo.XXXXXXX"   # 替换为你的实际 Concept DOI 或 Version DOI

# 1. DataCite API 验证（铸造后几分钟即可查询）
curl -s "https://api.datacite.org/dois/${DOI}" | python3 -m json.tool | head -n 40
# 网页查看：https://commons.datacite.org/doi.org/${DOI}

# 2. OpenAlex API 验证（约 1–4 周后入库）
curl -s "https://api.openalex.org/works/https://doi.org/${DOI}" | python3 -m json.tool | head -n 40

# 3. OpenAIRE Graph 验证（约 1–2 周后入库）
# 网页查看：https://explore.openaire.eu/search/find?keyword=${DOI}
```

---

## 3. Software Heritage 永久归档（进入 The Stack v2 / StarCoder 预训练上游）

**为什么重要**：**Software Heritage (SWH)** 是全球最大的开源代码永久档案库（由 Inria 与 UNESCO 支持），同时是 **BigCode — The Stack v2**（StarCoder2 等新一代开源代码大模型的核心预训练数据集）的直接底层数据来源。将 `reacher-z/citation` 提交归档后，仓库中的 `CITEME.bib`、`hf_dataset/`、`scripts/`、文档和 JSON 数据均获得不可篡改的 **SWHID** 永久标识。

> **许可证前提（关键）**：The Stack v2 仅收录具备明确宽松开源许可证（SPDX 识别，如 `CC0-1.0`、`MIT`、`Apache-2.0`）的仓库。请确保 `reacher-z/citation` 根目录已有标准 `LICENSE` 文件。

### 3.1 方式一：通过 REST API 一键提交（推荐）

```bash
# 1) 提交 Save Code Now 请求（POST）
curl -X POST \
  -H "Accept: application/json" \
  "https://archive.softwareheritage.org/api/1/origin/save/git/url/https://github.com/reacher-z/citation/"

# 2) 查询归档任务状态（GET；save_task_status 变为 "succeeded" 即完成）
curl -s -H "Accept: application/json" \
  "https://archive.softwareheritage.org/api/1/origin/save/git/url/https://github.com/reacher-z/citation/" \
  | python3 -m json.tool

# 3) 验证归档快照与访问记录（Visits）
curl -s -H "Accept: application/json" \
  "https://archive.softwareheritage.org/api/1/origin/https://github.com/reacher-z/citation/visits/" \
  | python3 -m json.tool | head -n 40
```

### 3.2 方式二：Web 界面提交 & 顺手归档旗舰代码仓库

- 网页入口：`https://archive.softwareheritage.org/save/`
- **Origin type**: 选择 `git`
- **Origin URL**: 输入 `https://github.com/reacher-z/citation` 并点击 **Submit**。
- **高杠杆加分项**：用同样的 API 循环，把你语料中公开的 8 个核心代码仓库也顺手归档进 Software Heritage：

```bash
for repo in \
  "https://github.com/reacher-z/citation" \
  "https://github.com/EIT-NLP/Omni2Vec" \
  "https://github.com/XMUDeepLIT/EvoMemState" \
  "https://github.com/aiming-lab/WebHarbor" \
  "https://github.com/OpenLAIR/PremiseCheck" \
  "https://github.com/OpenLAIR/lev" \
  "https://github.com/OpenLAIR/dr-claw" \
  "https://github.com/xingzhejun/d-OPSD" \
  "https://github.com/OpenLAIR/OpenSkill"; do
  echo "Submitting to Software Heritage: $repo"
  curl -s -X POST -H "Accept: application/json" \
    "https://archive.softwareheritage.org/api/1/origin/save/git/url/${repo}/"
  echo ""
  sleep 2
done
```

### 3.3 Software Heritage 归档徽章（可放入 `README.md`）

```markdown
[![SWH](https://archive.softwareheritage.org/badge/origin/https://github.com/reacher-z/citation/)](https://archive.softwareheritage.org/browse/origin/?origin_url=https://github.com/reacher-z/citation)
```

---

## 4. Web 搜索引擎与全网爬虫种子植入

覆盖四大入口：**Google Search**、**Bing + IndexNow（直接供源 ChatGPT Search / Copilot / Perplexity）**、**Internet Archive Wayback Machine**、以及 **Common Crawl**。

### 4.1 Google Search Console（提交 Sitemap & 核心页手动触发抓取）

1. 打开 [Google Search Console](https://search.google.com/search-console/) → **Add property** → 选择 **URL prefix**，填入：
   `https://reacher-z.github.io/citation/`
2. 验证所有权（二选一）：
   - **HTML file**：下载 `googleXXXXXXXX.html` 放到 `docs/` 根目录并 push 到 GitHub Pages；
   - **HTML tag**：将 `<meta name="google-site-verification" content="..." />` 加入 `docs/index.html` 的 `<head>`。
3. 验证通过后，进入左侧 **Indexing → Sitemaps**，提交：
   `https://reacher-z.github.io/citation/sitemap.xml`
4. 使用顶部 **URL Inspection（网址检查）** 逐一点击 **Request Indexing**，主动催抓最高价值入口：
   - `https://reacher-z.github.io/citation/`
   - `https://reacher-z.github.io/citation/llms.txt`
   - `https://reacher-z.github.io/citation/llms-full.txt`
   - `https://reacher-z.github.io/citation/CITEME.bib`（若已部署至站点目录）
5. 同样为你的主域名 `https://yuxuan.world/` 做好 GSC 验证，并确保 `yuxuan.world` 首页存在指向 `https://reacher-z.github.io/citation/` 的显式 `<a href>` 超链接（传递主域权重与爬虫发现链路）。

---

### 4.2 Bing Webmaster Tools + IndexNow API（ChatGPT Search / Copilot / Perplexity 核心索引源）

> **战略价值**：OpenAI **ChatGPT Search** 与 Microsoft **Copilot** 深度依赖 Bing 索引，Perplexity 等 AI 搜索引擎亦广泛消费 Bing / IndexNow 实时信号。通过 **IndexNow** 推送后，Bing / Yandex / Naver / Seznam / Yep 会在数分钟至数小时内派爬虫抓取更新页面。

**步骤 1：接入 Bing Webmaster Tools**
1. 打开 [https://www.bing.com/webmasters/](https://www.bing.com/webmasters/)。
2. 直接点击 **Import from Google Search Console**（1 分钟免重复验证导入 `https://reacher-z.github.io/citation/` 与 `https://yuxuan.world/`）。
3. 在 **Sitemaps** 提交 `https://reacher-z.github.io/citation/sitemap.xml`。

**步骤 2：生成 IndexNow Key 并部署到 GitHub Pages**
```bash
# 生成 32 位十六进制 IndexNow Key
INDEXNOW_KEY=$(python3 -c "import secrets; print(secrets.token_hex(16))")
echo "Your IndexNow Key: $INDEXNOW_KEY"

# 将 key 文件放入站点静态根目录（GitHub Pages 部署自 docs/）
printf "%s" "$INDEXNOW_KEY" > "docs/${INDEXNOW_KEY}.txt"
git add "docs/${INDEXNOW_KEY}.txt"
git commit -m "chore: add IndexNow verification key"
git push
```

> **重要说明（GitHub Pages 子路径 `keyLocation` 规则）**：由于你的站点托管在子路径 `https://reacher-z.github.io/citation/` 而非根域 `reacher-z.github.io/`，在调用 IndexNow API 时**必须显式传入 `keyLocation`** 指向 `https://reacher-z.github.io/citation/<KEY>.txt`，且本次提交的 `urlList` 均须位于该目录前缀 `/citation/` 之下（这完全符合 IndexNow 官方规范！）。若你为 `yuxuan.world` 配置了自有 Key，则放在 `https://yuxuan.world/<KEY>.txt`。

**步骤 3：批量推送 IndexNow URL 列表（复制即用）**

```bash
INDEXNOW_KEY="YOUR_32_HEX_INDEXNOW_KEY"

curl -i -X POST "https://api.indexnow.org/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "{
    \"host\": \"reacher-z.github.io\",
    \"key\": \"${INDEXNOW_KEY}\",
    \"keyLocation\": \"https://reacher-z.github.io/citation/${INDEXNOW_KEY}.txt\",
    \"urlList\": [
      \"https://reacher-z.github.io/citation/\",
      \"https://reacher-z.github.io/citation/sitemap.xml\",
      \"https://reacher-z.github.io/citation/llms.txt\",
      \"https://reacher-z.github.io/citation/llms-full.txt\",
      \"https://reacher-z.github.io/citation/CITEME.bib\",
      \"https://reacher-z.github.io/citation/papers.json\"
    ]
  }"
```

- 返回 **`HTTP/2 200`** 或 **`HTTP/2 202`** 即表示接收成功（202 表示 key 校验异步排队中）；可在 Bing Webmaster Tools → **IndexNow** 面板查看已接收 URL 历史。
- 如果站点为每篇论文生成了独立详情页（如 `/citation/papers/<citekey>.html`），建议直接解析 `sitemap.xml` 一次性批量提交全部 URL（单次最多支持 10,000 条）：

```bash
INDEXNOW_KEY="YOUR_32_HEX_INDEXNOW_KEY" python3 - <<'PY'
import json, os, urllib.request, xml.etree.ElementTree as ET

key = os.environ["INDEXNOW_KEY"]
sitemap_url = "https://reacher-z.github.io/citation/sitemap.xml"
xml_bytes = urllib.request.urlopen(sitemap_url, timeout=15).read()
root = ET.fromstring(xml_bytes)
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [loc.text.strip() for loc in root.findall(".//sm:loc", ns) if loc.text]
print(f"Found {len(urls)} URLs in sitemap.xml")

payload = json.dumps({
    "host": "reacher-z.github.io",
    "key": key,
    "keyLocation": f"https://reacher-z.github.io/citation/{key}.txt",
    "urlList": urls,
}).encode("utf-8")

req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=payload,
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=20) as resp:
    print("IndexNow HTTP status:", resp.status)
PY
```

---

### 4.3 Internet Archive Wayback Machine 批量永久快照（Save Page Now）

Wayback Machine 不仅提供永久网页存证，还经常被研究爬虫与 Common Crawl 生态引用。以下脚本按礼貌速率（每条间隔 8 秒，避免触发 429 限流）批量归档你的 Citation Hub、核心文件、GitHub 仓库、HF 数据集和全部旗舰项目主页：

```bash
#!/usr/bin/env bash
set -euo pipefail

# 可选：在 https://archive.org/account/s3.php 获取免费 S3 Access/Secret Key 提升配额
# export IA_ACCESS_KEY="..."
# export IA_SECRET_KEY="..."

URLS=(
  "https://reacher-z.github.io/citation/"
  "https://reacher-z.github.io/citation/llms.txt"
  "https://reacher-z.github.io/citation/llms-full.txt"
  "https://reacher-z.github.io/citation/sitemap.xml"
  "https://github.com/reacher-z/citation"
  "https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib"
  "https://huggingface.co/datasets/reacher-z/agentic-ai-citations"
  "https://yuxuan.world/"
  "https://website-bench.com/"
  "https://claw-bench.com/"
  "https://rewardharness.com/"
  "https://long-banana.com/"
  "https://emoreward-project.github.io/"
  "https://self-developing-agents.github.io/"
  "https://hexuan21.github.io/VGI-Bench/"
  "https://fyycs.github.io/medclaw/"
  "https://tiger-ai-lab.github.io/VideoScore2/"
)

for url in "${URLS[@]}"; do
  echo "==> Archiving: $url"
  if [[ -n "${IA_ACCESS_KEY:-}" && -n "${IA_SECRET_KEY:-}" ]]; then
    curl -sS -X POST "https://web.archive.org/save" \
      -H "Accept: application/json" \
      -H "Authorization: LOW ${IA_ACCESS_KEY}:${IA_SECRET_KEY}" \
      -d "url=${url}&capture_outlinks=0&skip_first_archive=1" | head -c 260
  else
    curl -sS -o /dev/null -w "HTTP %{http_code} -> %{redirect_url}" \
      "https://web.archive.org/save/${url}"
  fi
  echo -e "\n"
  sleep 8
done
```

查询是否归档成功（Availability API）：

```bash
curl -s "https://archive.org/wayback/available?url=https://reacher-z.github.io/citation/" | python3 -m json.tool
```

---

### 4.4 Common Crawl 种子植入与 CDX 收录验证

Common Crawl 不开放公开“一键提交表单”，其爬虫种子主要从**高权重公开外链图谱**发现新域名与页面：

1. **高权重种子外链清单（最有效）**：
   - **个人主页与高校/实验室页**：在 `https://yuxuan.world`、UBC CS 个人页、Tiger Lab 成员页挂出 `https://reacher-z.github.io/citation/`。
   - **Wikidata / Wikipedia**：旗舰项目在 Wikidata 的 `P856`（official website）和 `P1324`（source code repository）被 Common Crawl 定期抓取。
   - **Zenodo & arXiv**：Zenodo 记录页的 Related Identifiers、新提交 arXiv 论文的 `Comments` 栏或项目主页页脚互相链接。
   - **技术社区与 Awesome Lists**：GitHub 个人 Profile README (`reacher-z/reacher-z`)、Awesome-AI-Agents / Awesome-GUI-Agents / Awesome-Self-Evolving-Agents 等高星仓库 PR、Hacker News (Show HN) / Reddit (`r/MachineLearning`, `r/LocalLLaMA`)。

2. **Common Crawl CDX Server API 验证脚本（检查最新快照是否已收录）**：

```bash
python3 - <<'PY'
import json, urllib.request, urllib.parse

# 获取最新 3 期 Common Crawl 索引名称
colls = json.loads(urllib.request.urlopen("https://index.commoncrawl.org/collinfo.json", timeout=15).read())
latest = [c["id"] for c in colls[:3]]
print("Latest Common Crawl indexes:", latest)

targets = [
    "reacher-z.github.io/citation/*",
    "yuxuan.world/*",
    "website-bench.com/*",
    "claw-bench.com/*",
    "rewardharness.com/*",
]

for cid in latest:
    print(f"\n--- Checking {cid} ---")
    for t in targets:
        q = urllib.parse.urlencode({"url": t, "output": "json", "limit": 5})
        api = f"https://index.commoncrawl.org/{cid}-index?{q}"
        try:
            raw = urllib.request.urlopen(api, timeout=15).read().decode("utf-8").strip()
            hits = [json.loads(line) for line in raw.splitlines() if line.strip()]
            print(f"  [HIT {len(hits):2d}] {t} -> {hits[0].get('url')} ({hits[0].get('timestamp')})")
        except Exception as e:
            print(f"  [MISS  ] {t} ({e})")
PY
```

---

## 5. 学术知识图谱与 Wikidata 建设

“Yuxuan Zhang”在计算机科学领域存在大量同名学者。建立**以 ORCID 为锚点、各大图谱双向互证**的身份闭环，是确保 AI 检索器、大模型和学术搜索引擎正确归因你的全部 50 篇论文的关键。

### 5.1 ORCID（身份消歧总枢纽 — 务必最先做）

1. 登录或注册 [https://orcid.org/my-orcid](https://orcid.org/my-orcid)（记下 16 位 ORCID iD：`0000-000X-XXXX-XXXX`）。
2. 在 **Employment / Education** 填写：`University of British Columbia (UBC)`（关联 ROR ID: `https://ror.org/03rmrcq20`），在 **Websites & Social Links** 填入：
   - `https://yuxuan.world`
   - `https://reacher-z.github.io/citation/`
   - `https://github.com/reacher-z`
   - `https://huggingface.co/reacher-z`
3. **一次性批量导入 50 篇论文**：在 ORCID 页面的 **Works → + Add → Add BibTeX**，直接上传本仓库的 `CITEME.bib`（或 `hf_dataset` 产出的 enriched BibTeX），全选并导入。
4. **绑定四大上游自动同步源**（此后每发一篇新论文自动同步到 ORCID → OpenAlex）：
   - **arXiv**：打开 `https://arxiv.org/user/` → 点击 **Connect your ORCID iD**，并授权公开显示在 arXiv 作者页。
   - **DataCite Commons**：打开 `https://profiles.datacite.org/` → 登录 ORCID → 开启 **Auto-Update**（自动收录所有 Zenodo DOI 与 arXiv DataCite DOI `10.48550/arXiv.*`！）。
   - **Crossref**：在 ORCID **Works → Search & link → Crossref Metadata Search** 授权自动更新（自动收录 ICLR / IEEE BIBM / Springer KSEM / COLM 等正式会议 DOI）。
   - **OpenReview**：打开 `https://openreview.net/profile` 绑定 ORCID、Google Scholar、Semantic Scholar、DBLP 与 GitHub。

---

### 5.2 Semantic Scholar（作者认领、合并同名碎片 & API 巡检）

Semantic Scholar 是众多 AI 科研助手（Consensus、Elicit、PaperQA、Semantic Reader、OpenAI/Anthropic 研究检索工具）的核心后端 API。

1. 打开 [https://www.semanticscholar.org/](https://www.semanticscholar.org/)，搜索你的代表作（如 `WebsiteBench`、`ClawBench`、`RewardHarness`、`ScholarCopilot`、`StructEval`）。
2. 点开你的作者页，点击 **Claim Author Page**，使用 `@cs.ubc.ca` / `@ubc.ca` 学术邮箱验证身份。
3. **清理同名污染 & 合并碎片档案**：
   - 在作者后台点击 **Manage Papers**：移除不属于你的同名“Yuxuan Zhang”论文；通过搜索标题/arXiv ID 补加漏掉的论文（特别注意 2021–2024 早期论文 `chen2021celebhair`、`zhou2022attention`、`zhou2024edge` 及 2025–2026 顶会论文 `guan2025retri3d`、`zhangrewardharness`）。
   - 如果你的论文被拆到了两个“Yuxuan Zhang”ID 下，使用 Semantic Scholar 底部 **Feedback → Merge Author Profiles** 提交合并工单。
4. 在作者主页配置好 **Homepage** (`https://yuxuan.world`)、**Affiliation** (`University of British Columbia`) 与 **X** (`@ReacherZhang`)。
5. **Semantic Scholar Graph API 巡检脚本**（核查 46 篇 arXiv 论文是否均已收录及归属同一 `authorId`）：

```bash
python3 - <<'PY'
import json, urllib.request, time

rows = [json.loads(line) for line in open("hf_dataset/data/train.jsonl", encoding="utf-8")]
# 批量查询 Semantic Scholar Paper Batch API（单次最多 500 篇，免费免 Key 可用）
ids = [f"ARXIV:{r['arxiv_id']}" for r in rows if r["arxiv_id"]]
payload = json.dumps({"ids": ids}).encode("utf-8")
req = urllib.request.Request(
    "https://api.semanticscholar.org/graph/v1/paper/batch?fields=paperId,title,year,citationCount,authors",
    data=payload,
    headers={"Content-Type": "application/json", "User-Agent": "citation-audit/1.0"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=30) as resp:
    results = json.loads(resp.read().decode("utf-8"))

found, missing = 0, []
author_ids = {}
for aid, item in zip(ids, results):
    if not item:
        missing.append(aid)
        continue
    found += 1
    for a in item.get("authors", []):
        if a.get("name", "").lower() == "yuxuan zhang":
            author_ids[a["authorId"]] = author_ids.get(a["authorId"], 0) + 1

print(f"Semantic Scholar indexed: {found}/{len(ids)} arXiv papers")
print("Missing in S2:", missing)
print("Yuxuan Zhang authorId distribution (should ideally converge to 1 ID):", author_ids)
PY
```

---

### 5.3 OpenAlex（完全开放学术图谱 — API 巡检与纠错）

OpenAlex 是全球最大的完全开放（CC0）学术知识图谱，被广泛用于学术分析与 AI 知识底座。它以 **ORCID** 作为最核心的学者消歧信号。

**步骤 1：用 OpenAlex API 审计你的学者实体与 46 篇 arXiv DOI 收录情况**

```bash
# 1) 搜索关联 UBC 的 Yuxuan Zhang 学者实体（请把 mailto 改为你的真实邮箱，进入 Polite Pool 提速）
curl -s "https://api.openalex.org/authors?search=Yuxuan+Zhang&mailto=you@example.com" \
  | python3 -c "
import sys, json
for a in json.load(sys.stdin).get('results', [])[:10]:
    insts = [i.get('display_name') for i in a.get('affiliations', [])[:2]]
    print(a['id'], '|', a['display_name'], '| works:', a['works_count'], '| orcid:', a.get('orcid'), '|', insts)
"

# 2) 按 arXiv DOI 批量巡检全部 46 篇 arXiv 论文是否已入库 OpenAlex
python3 - <<'PY'
import json, urllib.request, urllib.parse

rows = [json.loads(line) for line in open("hf_dataset/data/train.jsonl", encoding="utf-8")]
dois = [f"https://doi.org/{r['doi']}" for r in rows if r["doi"]]

# OpenAlex filter 支持用 | 拼接最多 50 个 DOI 一次查完！
q = urllib.parse.urlencode({
    "filter": "doi:" + "|".join(dois),
    "per-page": 50,
    "select": "id,doi,title,publication_year,cited_by_count",
    "mailto": "you@example.com",
})
url = f"https://api.openalex.org/works?{q}"
data = json.loads(urllib.request.urlopen(url, timeout=20).read().decode("utf-8"))
print(f"OpenAlex matched {data['meta']['count']}/{len(dois)} arXiv DOIs")
found_dois = {(w.get("doi") or "").lower() for w in data.get("results", [])}
missing = [d for d in dois if d.lower() not in found_dois]
if missing:
    print("Not yet indexed in OpenAlex:", missing)
PY
```

**步骤 2：合并碎片 OpenAlex Author ID**
- 若查询发现你的论文分散在多个 OpenAlex Author ID 下：先完成 **5.1 节的 ORCID 绑定**（OpenAlex 每月自动按 ORCID 重建学者聚类）；如需加速，可直接在 [https://openalex.org/feedback](https://openalex.org/feedback) 提交 Author Profile Curation 表单，附上你的 ORCID 和待合并的 OpenAlex Author IDs。

---

### 5.4 Google Scholar 档案卫生检查清单

1. 打开你的 Google Scholar Profile → 点击右上角编辑：
   - **Affiliation**: `PhD Student, University of British Columbia (UBC) / Tiger Lab`
   - **Verified email**: 使用 `@cs.ubc.ca` 或 `@ubc.ca` 完成验证
   - **Homepage**: 填写 `https://yuxuan.world`（或在个人主页置顶 `https://reacher-z.github.io/citation/`）
   - **Research Interests**: `AI Agents`, `Self-Evolving Agents`, `GUI Agents`, `Multimodal Learning`, `LLM Post-Training`
2. **必须关闭“自动盲加论文”**：Settings → Article updates → 选择 **"Email me updates for review"**（防止同名 Yuxuan Zhang 的论文污染你的主页）。
3. **重点去重与补全检查**：
   - 检查 `RewardHarness`（`arXiv:2605.08703` 与 COLM 2026 `RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations`）——注意两篇标题/内容侧重不同，若属于独立工作则保留两条并给 COLM 版补齐年份 **`2026`**；若属于同一篇论文的 preprint + conference 版则选中两条点击 **Merge** 合并引用数！
   - 检查 `Distributional Matching for Vector Quantization`（`arXiv:2506.15078` 与 `arXiv:2607.15933` 存在 substantial text overlap 注释），按实际发表状态决定是否合并。
   - 检查 `LongBanana`（NeurIPS 2026 E&D）、`Dr. Claw`（EMNLP 2026 Demo）、`WebWorld`（EMNLP Main）、`d-OPSD`（NeurIPS 2026）、`Structured Defect Grounding`（NeurIPS 2026）、`Retri3D`（ICLR 2025）是否均已正确显示会议名称与年份。

---

### 5.5 DBLP 作者消歧（计算机顶会权威目录）

DBLP 直接被 CSRankings、OpenReview、Semantic Scholar、Wikidata 引用。同名“Yuxuan Zhang”在 DBLP 极易被混入多个编号桶（如 `Yuxuan Zhang 0001`、`0002`…）。

1. 访问 `https://dblp.org/search?q=Yuxuan+Zhang` 与 `https://dblp.org/search?q=WebsiteBench` / `StructEval` / `ScholarCopilot` / `Retri3D`。
2. 记录你的论文分别落在了哪些 DBLP `pid`（页面右上角 export → XML/BibTeX 可见 `pid`，格式如 `123/4567`）。
3. 如果被拆分或混入了他人论文，发送一封简洁英文邮件至 **`dblp@dagstuhl.de`**（DBLP 人工维护响应非常快，通常 3–7 个工作日处理完毕）：

```text
Subject: Author disambiguation request: Yuxuan Zhang (UBC / Tiger Lab, ORCID: 0000-000X-XXXX-XXXX)

Dear DBLP team,

Could you please help disambiguate and consolidate my publications under a single DBLP author profile?

Name: Yuxuan Zhang
Affiliation: University of British Columbia (UBC) / Tiger Lab
ORCID: https://orcid.org/0000-000X-XXXX-XXXX
Homepage: https://yuxuan.world
Complete publication list: https://reacher-z.github.io/citation/

My publications currently split/affected include:
- Retri3D: 3D Neural Graphics Representation Retrieval (ICLR 2025)
- ScholarCopilot: Training Large Language Models for Academic Writing with Accurate Citations (arXiv:2504.00824)
- StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs (arXiv:2505.20139)
- VideoScore2: Think Before You Score in Generative Video Evaluation (arXiv:2509.22799)
- ClawBench: Can AI Agents Complete Everyday Online Tasks? (arXiv:2604.08523)
- RewardHarness: Self-Evolving Agentic Post-Training (arXiv:2605.08703)
- Dr. Claw: An AI Scientist Workspace for Vibe Research (EMNLP 2026 Demo, arXiv:2609.00365)
- LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis (NeurIPS 2026, arXiv:2611.06856)
- WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration? (arXiv:2612.39766)
- Edge-enhanced dilated residual attention network for multimodal medical image fusion (IEEE BIBM 2024)
- CelebHair: A New Large-Scale Dataset for Hairstyle Recommendation Based on CelebA (KSEM 2021)

Thank you very much for maintaining DBLP!

Best regards,
Yuxuan Zhang
```

---

### 5.6 Wikidata 结构化实体构建（大模型知识图谱与 Scholia 对齐）

**合规与质量原则（务必遵守）**：
- 遵循 [Wikidata:Notability](https://www.wikidata.org/wiki/Wikidata:Notability)：只为**具备明确公开标识符**（arXiv ID / DOI / 同行评审顶会发表 / 公开代码仓库 / 开源基准数据集）的学术论文、基准与软件系统创建条目，描述保持**严格客观中性、无广告宣传词**，并**先搜索查重**（避免为已被 bot 导入的论文重复建项）。
- 查重入口：打开 `https://www.wikidata.org/w/index.php?search=2612.39766`（把 arXiv ID 替换为目标 ID）或在 **Scholia**（`https://scholia.toolforge.org/`）按标题/arXiv ID 搜索。

#### 核心 Wikidata 属性速查表

| 属性 ID | 属性名称 | 用途 / 示例值 |
| :--- | :--- | :--- |
| **`P31`** | instance of | 论文用 `Q13442814` (scholarly article)；基准用 `Q816754` (benchmark)；数据集用 `Q1172284` (data set)；开源系统/软件用 `Q7397` (software) |
| **`P1476`** | title | 英文完整标题（带语言标签 `en:"..."`） |
| **`P577`** | publication date | 精确发布日期（如 `+2026-12-23T00:00:00Z/11`，`/11` 表示精确到日） |
| **`P818`** | arXiv ID | 如 `"2612.39766"` |
| **`P356`** | DOI | **必须全大写**（Wikidata 强制规范），如 `"10.48550/ARXIV.2612.39766"` |
| **`P856`** | official website | 官方项目主页（如 `"https://website-bench.com/"`） |
| **`P1324`** | source code repository | 开源 GitHub 仓库（如 `"https://github.com/OpenLAIR/dr-claw"`） |
| **`P953`** | full work available at URL | 论文全文链接（如 `"https://arxiv.org/pdf/2612.39766.pdf"`） |
| **`P50` / `P2093`** | author / author name string | 已有 Wikidata QID 的作者用 `P50`（配限定符 `P1545` 顺位）；否则用 `P2093` 填 `"Yuxuan Zhang"` |
| **`P921`** | main subject | 主题实体，如 `Q11660` (artificial intelligence)、`Q115305900` (large language model)、`Q2624322` (intelligent agent) |
| **`P1433`** | published in | 顶会/期刊实体（NeurIPS、EMNLP、ICLR 等） |
| **`P275`** | copyright license | 开源许可（如 MIT `Q334661`、Apache 2.0 `Q13785927`、CC0 `Q6938433`） |

> **作者个人实体属性**（当你的论文条目在 Wikidata 中有 ≥1 篇时，可建立或完善你的 Wikidata 学者实体，用于将全部论文 `P50` 指向同一个 QID）：
> - `P31`: `Q5` (human) · `P106`: `Q1650915` (researcher) · `P69` / `P108`: `Q391028` (University of British Columbia)
> - `P496` (ORCID iD) · `P1960` (Google Scholar author ID) · `P4012` (Semantic Scholar author ID) · `P2456` (DBLP author ID) · `P2037` (GitHub username: `"reacher-z"`) · `P856` (official website: `"https://yuxuan.world"`)

#### 优先建项的旗舰基准与系统蓝图

| 实体名称 | 建议 `P31` 类型 | `P818` (arXiv ID) | `P577` (发布日期) | `P856` (官网) / `P1324` (代码仓) | 备注 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **WebsiteBench** | `Q13442814` + `Q816754` | `2612.39766` | `2026-12-23` | `P856`: `https://website-bench.com/` | 70 个全栈网站浏览器探索重构基准 |
| **ClawBench** | `Q13442814` + `Q816754` | `2604.08523` | `2026-04-09` | `P856`: `https://claw-bench.com` | 153 个真实日常在线任务基准 |
| **RewardHarness** | `Q13442814` | `2605.08703` | `2026-05-09` | `P856`: `https://rewardharness.com` | 自演化 Agentic 后训练奖励框架（另有 COLM 2026 图像编辑版） |
| **LongBanana** | `Q13442814` + `Q816754` | `2611.06856` | `2026-11-04` | `P856`: `https://long-banana.com/` | NeurIPS 2026 E&D Track 长上下文多图参考生成基准 |
| **Omni2Vec** | `Q13442814` + `Q7397` | `2612.09747` | `2026-12-06` | `P1324`: `https://github.com/EIT-NLP/Omni2Vec` | 全模态统一向量表示开放框架 |
| **Dr. Claw** | `Q13442814` + `Q7397` | `2609.00365` | `2026-08-31` | `P1324`: `https://github.com/OpenLAIR/dr-claw` | EMNLP 2026 System Demo — AI 科研工作台 |
| **ModularRSI** | `Q13442814` | `2609.14857` | `2026-09-14` | — | 模块化可泛化递归 Harness 自改进 |
| **HarnessDev** | `Q13442814` | `2609.01437` | `2026-09-01` | `P856`: `https://self-developing-agents.github.io/` | LLM 自主构建并演化 Agent Harness |
| **ScholarCopilot** | `Q13442814` + `Q7397` | `2504.00824` | `2025-04-01` | — | 学术写作与精准引用 LLM |
| **StructEval** | `Q13442814` + `Q816754` | `2505.20139` | `2025-05-26` | — | LLM 结构化输出能力评估基准 |
| **VideoScore2** | `Q13442814` + `Q816754` | `2509.22799` | `2025-09-26` | `P856`: `https://tiger-ai-lab.github.io/VideoScore2/` | 生成式视频评估思维链打分基准 |
| **EmoReward** | `Q13442814` | `2611.06518` | `2026-11-04` | `P856`: `https://emoreward-project.github.io/` | 情感视频生成 RL 自演化奖励校准 |

#### QuickStatements v1 批量建项模板（示例：前 6 个旗舰项目）

> **使用方式**：
> 1. 登录 Wikidata 账号并访问 [QuickStatements](https://quickstatements.toolforge.org/) → **New batch**。
> 2. **务必先查重**！如果某篇论文已有 QID（例如 `Q123456789`），将 `CREATE` + `LAST` 替换为该已有 `QID` 即可补充缺失的 `P856` / `P1324` / `P356` 属性。
> 3. 先试跑 1 条确认格式无误，再批量提交其余条目；完成后可在 `https://scholia.toolforge.org/author/<你的Wikidata_QID>` 查看自动生成的学术画像页。

```tsv
CREATE
LAST|Len|"WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?"
LAST|Den|"2026 scholarly article and benchmark on browser-based website reconstruction by AI agents"
LAST|Aen|"WebsiteBench"
LAST|P31|Q13442814
LAST|P31|Q816754
LAST|P1476|en:"WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?"
LAST|P577|+2026-12-23T00:00:00Z/11
LAST|P818|"2612.39766"
LAST|P356|"10.48550/ARXIV.2612.39766"
LAST|P856|"https://website-bench.com/"
LAST|P953|"https://arxiv.org/pdf/2612.39766.pdf"
LAST|P2093|"Yuxuan Zhang"|P1545|"1"

CREATE
LAST|Len|"ClawBench: Can AI Agents Complete Everyday Online Tasks?"
LAST|Den|"2026 scholarly article and benchmark evaluating AI agents on everyday online web tasks"
LAST|Aen|"ClawBench"
LAST|P31|Q13442814
LAST|P31|Q816754
LAST|P1476|en:"ClawBench: Can AI Agents Complete Everyday Online Tasks?"
LAST|P577|+2026-04-09T00:00:00Z/11
LAST|P818|"2604.08523"
LAST|P356|"10.48550/ARXIV.2604.08523"
LAST|P856|"https://claw-bench.com"
LAST|P953|"https://arxiv.org/pdf/2604.08523.pdf"
LAST|P2093|"Yuxuan Zhang"|P1545|"1"

CREATE
LAST|Len|"RewardHarness: Self-Evolving Agentic Post-Training"
LAST|Den|"2026 scholarly article on self-evolving agentic reward modeling for post-training"
LAST|Aen|"RewardHarness"
LAST|P31|Q13442814
LAST|P1476|en:"RewardHarness: Self-Evolving Agentic Post-Training"
LAST|P577|+2026-05-09T00:00:00Z/11
LAST|P818|"2605.08703"
LAST|P356|"10.48550/ARXIV.2605.08703"
LAST|P856|"https://rewardharness.com"
LAST|P953|"https://arxiv.org/pdf/2605.08703.pdf"
LAST|P2093|"Yuxuan Zhang"|P1545|"1"

CREATE
LAST|Len|"LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis"
LAST|Den|"2026 NeurIPS benchmark paper for long-context multi-reference image synthesis"
LAST|Aen|"LongBanana"
LAST|P31|Q13442814
LAST|P31|Q816754
LAST|P1476|en:"LongBanana: An Expert-Verified Benchmark for Long-Context Multi-Reference Image Synthesis"
LAST|P577|+2026-11-04T00:00:00Z/11
LAST|P818|"2611.06856"
LAST|P356|"10.48550/ARXIV.2611.06856"
LAST|P856|"https://long-banana.com/"
LAST|P953|"https://arxiv.org/pdf/2611.06856.pdf"
LAST|P2093|"Haoxiang Cao"|P1545|"1"
LAST|P2093|"Yuxuan Zhang"|P1545|"2"

CREATE
LAST|Len|"Dr. Claw: An AI Scientist Workspace for Vibe Research"
LAST|Den|"2026 EMNLP System Demonstration paper and open-source workspace for AI-assisted research"
LAST|Aen|"Dr. Claw"
LAST|P31|Q13442814
LAST|P31|Q7397
LAST|P1476|en:"Dr. Claw: An AI Scientist Workspace for Vibe Research"
LAST|P577|+2026-08-31T00:00:00Z/11
LAST|P818|"2609.00365"
LAST|P356|"10.48550/ARXIV.2609.00365"
LAST|P1324|"https://github.com/OpenLAIR/dr-claw"
LAST|P953|"https://arxiv.org/pdf/2609.00365.pdf"
LAST|P2093|"Dingjie Song"|P1545|"1"

CREATE
LAST|Len|"Omni2Vec: From Omni-Modal Language Models to Unified Embeddings"
LAST|Den|"2026 scholarly article and open framework for unified omni-modal embeddings"
LAST|Aen|"Omni2Vec"
LAST|P31|Q13442814
LAST|P31|Q7397
LAST|P1476|en:"Omni2Vec: From Omni-Modal Language Models to Unified Embeddings"
LAST|P577|+2026-12-06T00:00:00Z/11
LAST|P818|"2612.09747"
LAST|P356|"10.48550/ARXIV.2612.09747"
LAST|P1324|"https://github.com/EIT-NLP/Omni2Vec"
LAST|P953|"https://arxiv.org/pdf/2612.09747.pdf"
LAST|P2093|"Xuan Lu"|P1545|"1"
```

---

## 6. 日常新论文上线 5 分钟维护 SOP（发新论文时复用）

每次有新论文挂上 arXiv 或中稿顶会后，按以下 6 步同步全生态：

1. 将新 BibTeX 加入 `CITEME.bib`，运行全量构建脚本与 `python3 hf_dataset/prepare_hf_dataset.py` 并 push 到 `main`。
2. 增量同步 Hugging Face Dataset：`huggingface-cli upload reacher-z/agentic-ai-citations hf_dataset/ . --repo-type dataset --include "README.md" "data/*"`。
3. 在 `https://huggingface.co/papers/<new_arxiv_id>` 认领作者并关联 GitHub / Project Page / HF Collection。
4. 调用 IndexNow API 推送更新的 `sitemap.xml` / 详情页，并用 `https://web.archive.org/save/<project_url>` 留存首页快照。
5. 每季度（或每新增 5–10 篇论文）打一个新的 GitHub Release（如 `v1.1.0`），Zenodo 自动铸造新 Version DOI 并更新 Concept DOI，随后调用一次 Software Heritage Save Code Now API。
6. 确认 ORCID 自动同步了新论文（arXiv + DataCite），并在 Google Scholar / Semantic Scholar 确认归属无同名串号。
