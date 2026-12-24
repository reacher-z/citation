# `CITEME.bib` 文献元数据质量审计与修复建议报告

> **审计对象**：[`CITEME.bib`](file:///Users/bytedance/orca/workspaces/citation/publicity/CITEME.bib)（共 50 条记录，2021–2026）  
> **交叉核验数据源**：arXiv Atom API（46 + 2 篇）、OpenAlex API（命中 49/50 篇）、Crossref API（9 个正式会议/期刊 DOI）、OpenReview API（ICLR 2025 / COLM 2026 / TMLR 2026）  
> **已生成结构化增强数据**：[`data/enrichment_overrides.json`](file:///Users/bytedance/orca/workspaces/citation/publicity/data/enrichment_overrides.json)（由 [`scripts/enrich_metadata.py`](file:///Users/bytedance/orca/workspaces/citation/publicity/scripts/enrich_metadata.py) 自动拉取并核验，**所有摘要、DOI、发表场所与作者列表均来自权威 API 实测，零编造**）  
> **安全原则**：本报告仅提供审计结果与精确修复建议，**尚未修改 `CITEME.bib`**，请维护者逐项审阅确认后再更新源 BibTeX 文件。

---

## 一、审计问题总览

| 优先级 | 问题类别 | 影响条目数 | 核心风险 / 影响 |
| :---: | :--- | :---: | :--- |
| **P0（严重）** | 必填字段缺失（`zhangrewardharness` 缺少 `year`） | **1 / 50** | BibTeX/BibLaTeX 编译报警、年份排序与按年统计异常 |
| **P0（严重）** | 疑似重复条目 / 版本对（预印本与正式版、扩展版共存） | **2 对（+1 关联延续）** | 论文总数虚高、Agent 与学者引用时易混淆 citekey |
| **P0（严重）** | 作者漏录（无 `and others` 却漏掉作者）及归属核验异常 | **2 漏录 + 6 需确认** | `wang2026lp` 漏录 Yuxuan Zhang；`he2025plaicraft` 漏录 5 位作者；4 篇在 arXiv/OpenAlex 均未出现 Yuxuan/Julian Zhang |
| **P1（高）** | `and others` 截断作者列表（可补全为完整官方名单） | **26 / 50** | 全部为 Google Scholar 默认 10 人截断，arXiv/OpenReview 均有完整名单 |
| **P1（高）** | 预印本条目已有经核验的正式会议/期刊发表版本（未升级） | **11 / 46** | EMNLP 2026（5 篇）、NeurIPS 2026（3 篇）、TMLR 2026（2 篇）、COLM 2025（1 篇）仍标注为 `arXiv preprint` |
| **P1（高）** | 标题版本过期、大小写损坏与缺少 `{...}` 保护 | **40 / 50** | 0/50 条目使用花括号保护缩写与专有名词；8 篇在源文件中已大小写损坏；`wang2026lp` 仍为 v1 旧标题 |
| **P2（中）** | 缺少标准机读字段（`eprint`/`archivePrefix`/`primaryClass`/`doi`/`url`） | **50 / 50** | 0/50 条目包含 `doi`、`url`、`eprint`、`archivePrefix` 或 `primaryClass` |
| **P2（中）** | 作者顺序漂移、arXiv 摘要 URL 尾标点、文件末尾缺少换行等杂项 | **5 + 6 + 3** | v1→v2/v3 作者变更、非标准 `volume={2025}`、citekey 命名异常、EOF 无换行 |

---

## 二、P0 严重问题详情与精确修复方案

### 2.1 `zhangrewardharness` 缺失 `year` 字段（及完整会议元数据）

- **现状**：`CITEME.bib` 第 350–354 行缺少 `year` 字段，且缺少 `pages`、`doi`、`url`，作者列表以 `and others` 截断（缺后 3 位作者）。
- **权威核验结果**：
  - **Crossref DOI**：`10.52202/087202-0626` → `Third Annual Conference on Language Modeling (COLM 2026)`，页码 `18849--18866`，出版年份 **`2026`**
  - **OpenReview**：`https://openreview.net/forum?id=tXv4YSeA2j`（`venue = COLM 2026`，发布日期 `2026-07-08`），完整 13 位作者
  - **OpenAlex**：`https://openalex.org/W7252443838`

**当前 `CITEME.bib` 原文：**
```bibtex
@inproceedings{zhangrewardharness,
  title={RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations},
  author={Zhang, Yuxuan and Wei, Cong and Du, Penghui and Li, Bo and Zhang, Huaisong and Cai, Songcheng and Wang, Yubo and Jiang, Dongfu and Zhang, Yuyu and Yu, Changqian and others},
  booktitle={Third Conference on Language Modeling}
}
```

**建议修复（如保留该独立条目，保持原 citekey 不变以防外部断链）：**
```bibtex
@inproceedings{zhangrewardharness,
  title={{RewardHarness}: Learning Human Preferences for Image Editing with Only 100 Demonstrations},
  author={Zhang, Yuxuan and Wei, Cong and Du, Penghui and Li, Bo and Zhang, Huaisong and Cai, Songcheng and Wang, Yubo and Jiang, Dongfu and Zhang, Yuyu and Yu, Changqian and Nie, Ping and Chen, Wenhu and Allen, Kelsey R.},
  booktitle={Proceedings of the Third Conference on Language Modeling ({COLM})},
  pages={18849--18866},
  year={2026},
  doi={10.52202/087202-0626},
  url={https://openreview.net/forum?id=tXv4YSeA2j}
}
```
> **注意**：请同时审阅第 2.2 节中 `zhangrewardharness` 与 `zhang2026rewardharness` 的重复判定后再决定是**合并**还是**双条目保留**。

---

### 2.2 重复条目 / 版本演进对核查

#### 对 1：`zhang2026rewardharness`（arXiv:2605.08703）与 `zhangrewardharness`（COLM 2026）—— **确认系同一论文的不同版本**

| 对比维度 | `zhang2026rewardharness` (arXiv v2) | `zhangrewardharness` (COLM 2026) |
| :--- | :--- | :--- |
| **标题** | *RewardHarness: Self-Evolving Agentic Post-Training* | *RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations* |
| **发表场所** | `arXiv:2605.08703`（v1: 2026-05-09, v2: 2026-10-12） | COLM 2026（DOI: `10.52202/087202-0626`, OpenReview: `tXv4YSeA2j`） |
| **摘要对比** | 与 COLM 2026 摘要**几乎逐字一致**（仅多出 "training-free" 一词，核心实验数据完全相同：0.05% EditReward 数据、47.4% EditReward-Bench / GenAI-Bench、FlowGRPO 3.52 on ImgEdit-Bench） | 同左，项目主页同为 `https://rewardharness.com/` |
| **作者差异** | 14 人（含第 5 作者 `Junwen Miao`；v2 中 `Cong Wei` 调整为第 2 作者） | 13 人（不含 `Junwen Miao`；`Cong Wei` 为第 2 作者） |

- **修复建议（二选一，需作者决策）**：
  - **方案 A（推荐，学术规范）**：将正式发表版作为唯一主条目（如保留 `zhang2026rewardharness` 作为 citekey 以避免破坏既有引用，同时合并 COLM 2026 的 `booktitle`/`pages`/`doi` 与 `eprint={2605.08703}`），删除冗余的 `zhangrewardharness`（或在下游映射中做别名重定向）。
  - **方案 B（如果 Google Scholar 拆分统计且需兼容旧 key）**：保留两个条目，但必须在 `zhangrewardharness` 中补齐 `year={2026}` 与 `doi={10.52202/087202-0626}`，并在 `note` 字段明确标注彼此为同一工作的预印本 / 会议版关系。

#### 对 2：`fang2025enhancing`（arXiv:2506.15078）与 `fang2026distributional`（arXiv:2607.15933）—— **确认存在大幅文本重叠的扩展版关系**

- **官方证据**：arXiv 管理员在 `2607.15933` 的 `comment` 字段明确标注：
  > `33 pages, 17 figures, and 16 tables. arXiv admin note: substantial text overlap with arXiv:2506.15078`
- **关系说明**：两篇作者完全相同（11 人，仅最后两位 `Qiang Sun` 与 `Yuan Yuan` 顺序互换）。2025 版提出基于 Wasserstein 距离的 VQ 分布匹配；2026 版将其扩展为统一理论与实证框架（加入非参数 MMD 变体与更全面实验）。
- **修复建议**：两篇均拥有独立 arXiv ID（且 2025 版在 OpenAlex 已有 7 次引用），**建议保留双条目**，但在 `fang2026distributional` 中增加 `note={Extended version of arXiv:2506.15078}`，避免下游检索或论文计数时产生歧义。

#### 关联延续对（非重复，仅做记录）：`zhou2022attention`（arXiv:2212.04661）与 `zhou2024edge`（IEEE BIBM 2024 / arXiv:2411.11799）

- `zhou2022attention`（3 位作者，2022）提出 Dilated Residual Attention Network + Softmax 核范数融合策略（OpenAlex 17 引用）；`zhou2024edge`（5 位作者，2024，IEEE BIBM 2024，OpenAlex 19 引用）在前述架构基础上新增梯度边缘增强算子与下游脑肿瘤分类实验，属于独立后续发表，**应保持双条目独立**。

---

### 2.3 作者漏录（无 `and others`）与归属核验异常

#### A. 明确漏录作者的条目（2 篇，未写 `and others` 却缺少作者）

1. **`wang2026lp`（arXiv:2607.04733 v4）**—— **遗漏了 Yuxuan Zhang 本人，且标题停留在 v1 旧版！**
   - `CITEME.bib` 当前仅列出 5 位作者，漏掉了第 6 作者 **`Yuxuan Zhang`**（经 arXiv v4 与 OpenAlex `W7167580395` 双重确认）。
   - `CITEME.bib` 标题仍为旧版 `LP-SFT: Local-Preserving Supervised Fine-Tuning via Multimodal Entropy Structure`，而 arXiv v4（2026-10-03）已更名为 `LP-SFT: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning`。

   **建议修复：**
   ```bibtex
   @article{wang2026lp,
     title={{LP-SFT}: Keeping Plausible Alternatives Alive in Supervised Fine-Tuning},
     author={Wang, Yueyang and Bi, Baolong and Lu, Shuo and Zhang, Jingyuan and Shi, Jiajun and Zhang, Yuxuan},
     journal={arXiv preprint arXiv:2607.04733},
     year={2026},
     eprint={2607.04733},
     archivePrefix={arXiv},
     primaryClass={cs.CL},
     url={https://arxiv.org/abs/2607.04733}
   }
   ```

2. **`he2025plaicraft`（arXiv:2505.12707 v3）**—— **无 `and others` 却漏录 5 位共同作者！**
   - `CITEME.bib` 当前仅列出 5 人（可能是 v1 早期版本），而 arXiv v3（2026-11-25 更新）共有 **10 位作者**，缺少 `Yiyuan Sun`、`Jason Yoo`、`Oluwanifemi A. Adekanye`、`Chia-Hong Hsu`、`Vasileios Lioutas`。

   **建议修复：**
   ```bibtex
   @article{he2025plaicraft,
     title={{PLAICraft}: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied {AI}},
     author={He, Yingchen and Weilbach, Christian D. and Wojciechowska, Martyna E. and Sun, Yiyuan and Yoo, Jason and Zhang, Yuxuan and Adekanye, Oluwanifemi A. and Hsu, Chia-Hong and Lioutas, Vasileios and Wood, Frank},
     journal={arXiv preprint arXiv:2505.12707},
     year={2025},
     eprint={2505.12707},
     archivePrefix={arXiv},
     primaryClass={cs.LG},
     url={https://arxiv.org/abs/2505.12707}
   }
   ```

#### B. 需作者本人核验的署名与归属条目（6 篇）

| Citekey | arXiv ID | OpenAlex ID | 审计发现 | 建议核验事项 |
| :--- | :--- | :--- | :--- | :--- |
| `zheng2026emoreward` | `2611.06518` | `W7225310889` | arXiv/OpenAlex 署名 **`Julian Zhang`**（第 16 位），未出现 `Yuxuan Zhang` | 确认 `Julian Zhang` 是否为本人英文别名；若为同一人，建议在 ORCID / OpenAlex 合并别名并补全作者列表 |
| `du2026rsi` | `2609.35561` | `W7214774070` | arXiv/OpenAlex 署名 **`Julian Zhang`**（第 11 位，OpenAlex 作者 ID 同为 `A5153540034`） | 同上 |
| `peng2026xdailybench` | `2609.07784` | `W7212037045` | 全部 34 位 arXiv/OpenAlex 作者中**均未出现** `Yuxuan Zhang` 或 `Julian Zhang` | 请确认是否为 PDF 贡献者附录署名、后续版本新增作者，或 Google Scholar 自动归并误入 |
| `zhu2026startupbench` | `2608.17800` | `W7203751154` | 全部 38 位 arXiv/OpenAlex 作者中**均未出现** `Yuxuan Zhang` 或 `Julian Zhang` | 同上 |
| `zhu2026workflow` | `2606.11042` | `W7164201053` | 全部 66 位 arXiv/OpenAlex 作者中**均未出现** `Yuxuan Zhang` 或 `Julian Zhang` | 同上 |
| `shen2025intentionreasoner` | `2508.20151` | `W4414430436` | 全部 8 位 arXiv/OpenAlex 作者中**均未出现** `Zhang` 姓作者 | 同上（该论文作者与 `zhang2026clawbench` 合作者有重叠，请确认是否误导入或系其他版本署名） |

---

## 三、P1 重要问题：作者列表截断、顺序漂移与正式会议版本升级

### 3.1 使用 `and others` 截断作者的条目（共 26 / 50 篇）

所有 26 篇均为 Google Scholar 导出时的「前 10 位 + `and others`」截断，其中 **25 篇可从 arXiv Atom API、1 篇（`zhangrewardharness`）可从 OpenReview 获取经核验的完整作者名单**（已全部写入 `data/enrichment_overrides.json` 的 `authors_full` 字段）。

| Citekey | `CITEME.bib` 显式人数 | 核验完整人数 | 核验来源 | 额外差异说明 |
| :--- | :---: | :---: | :--- | :--- |
| `cao2026longbanana` | 10 + others | 19 | arXiv `2611.06856` | 一致 |
| `zheng2026emoreward` | 10 + others | 22 | arXiv `2611.06518` | 含 `Julian Zhang` (#16) |
| `wang2026webharbor` | 10 + others | 57 | arXiv `2611.03634` | `Yuxuan Zhang` 位于 #50（被截断隐藏） |
| `yang2026iquest` | 10 + others | 177 | arXiv `2610.30949` | `Yuxuan Zhang` 位于 #151；arXiv 原数据中 `Yinda Chen` 重复出现两次；首作者 `Yang, A Jian` 应为 `A. Jian Yang` |
| `du2026rsi` | 10 + others | 13 | arXiv `2609.35561` | 含 `Julian Zhang` (#11) |
| `wu2026modularrsi` | 10 + others | 15 | arXiv `2609.14857` | 一致 |
| `peng2026xdailybench` | 10 + others | 34 | arXiv `2609.07784` | 见 2.3 节归属核验 |
| `wu2026harnessdev` | 10 + others | 19 | arXiv `2609.01437` | 一致 |
| `song2026dr` | 10 + others | 13 | arXiv `2609.00365` | 一致 |
| `wu2026aspire` | 10 + others | 21 | arXiv `2608.31111` | 一致 |
| `shi2026s3gym` | 10 + others | 21 | arXiv `2608.31100` | `Yuxuan Zhang` 位于 #16（被截断隐藏） |
| `he2026vgi` | 10 + others | 23 | arXiv `2608.19583` | **顺序差异**：arXiv v3 在第 8 位新增 `Jize Jiang` |
| `zhu2026startupbench` | 10 + others | 38 | arXiv `2608.17800` | 见 2.3 节归属核验 |
| `fan2026medclaw` | 10 + others | 13 | arXiv `2608.14015` | 一致 |
| `fang2026distributional` | 10 + others | 11 | arXiv `2607.15933` | **遗漏**：arXiv 第 5 位有 `XiaofanXia`（BibTeX 跳过该名并在末尾加 `and others`） |
| `zhu2026workflow` | 10 + others | 66 | arXiv `2606.11042` | 见 2.3 节归属核验 |
| `yan2026openskill` | 10 + others | 11 | arXiv `2606.06741` | 仅差最后 1 位 `Lichao Sun` |
| `wang2026mira` | 10 + others | 12 | arXiv `2605.30288` | 一致 |
| `zhang2026rewardharness` | 10 + others | 14 | arXiv `2605.08703` | **顺序差异**：arXiv v2 将 `Cong Wei` 从第 4 位调整为第 2 位 |
| `zhang2026clawbench` | 10 + others | 28 | arXiv `2604.08523` | **名单差异**：arXiv v2 第 7–10 位变更为 `Zhuofeng Li, Xingwei Qu, Zhengkang Guo, Yuanzhe Shen`，且移除了 `Xiaochen Wang` |
| `zhang2026watch` | 10 + others | 11 | arXiv `2604.05117` | 仅差最后 1 位 `Kelsey R. Allen` |
| `yao2025dr` | 10 + others | 12 | arXiv `2510.02190` | 一致 |
| `he2025videoscore2` | 10 + others | 24 | arXiv `2509.22799` | `Yuxuan Zhang` 位于 #16（被截断隐藏） |
| `fang2025enhancing` | 10 + others | 11 | arXiv `2506.15078` | **遗漏**：arXiv 第 5 位有 `XiaofanXia` |
| `yang2025structeval` | 10 + others | 20 | arXiv `2505.20139` | 一致 |
| `zhangrewardharness` | 10 + others | 13 | OpenReview `tXv4YSeA2j` | 补齐后 3 位 `Nie, Ping and Chen, Wenhu and Allen, Kelsey R.` |

> **特别提醒**：其中 4 篇（`wang2026webharbor`、`yang2026iquest`、`shi2026s3gym`、`he2025videoscore2`）因 `and others` 截断，**直接把 `Yuxuan Zhang` 本人截断隐藏了**，导致在 `CITEME.bib` 中搜索 `"Zhang, Yuxuan"` 无法命中这 4 篇论文！补全完整作者名单对学术检索和 Agent 发现至关重要。

---

### 3.2 已发表于顶会/顶刊但 `CITEME.bib` 仍写为 `arXiv preprint` 的条目（共 11 篇）

通过 Crossref、OpenAlex、OpenReview 及 arXiv 官方 `comment` 字段交叉核验，以下 11 篇论文已有正式会议/期刊录用或出版记录（其中 6 篇已有正式出版 DOI 与页码）：

| Citekey | 当前 `journal` | 核验正式发表场所 | 核验 DOI / 链接 | 页码 |
| :--- | :--- | :--- | :--- | :--- |
| `zhang2026clawbench` | `arXiv:2604.08523` | **Findings of EMNLP 2026** | `10.18653/2026.findings-emnlp.447` | `9386--9408` |
| `song2026dr` | `arXiv:2609.00365` | **EMNLP 2026 (System Demonstrations)** | `10.18653/2026.emnlp-demos.82` | `868--879` |
| `wu2026webworld` | `arXiv:2608.30530` | **EMNLP 2026 (Main)** | `10.18653/2026.emnlp-main.612` | `14080--14102` |
| `he2026vgi` | `arXiv:2608.19583` | **EMNLP 2026 (Main)** | `10.18653/2026.emnlp-main.1770` | `40335--40371` |
| `yan2026openskill` | `arXiv:2606.06741` | **EMNLP 2026 (Main)** | `10.18653/2026.emnlp-main.1118` | `25602--25618` |
| `wang2025scholarcopilot` | `arXiv:2504.00824` | **COLM 2025** | `10.52202/087201-0047` | `1281--1303` |
| `he2025videoscore2` | `arXiv:2509.22799` | **TMLR 2026** | `https://openreview.net/forum?id=MpkVh4jH44` | — |
| `yang2025structeval` | `arXiv:2505.20139` | **TMLR 2026** | `https://openreview.net/forum?id=buDwV7LUA7` | — |
| `cao2026longbanana` | `arXiv:2611.06856` | **NeurIPS 2026 (Evaluations & Datasets Track)** | arXiv comment 确认（暂无正式 DOI） | — |
| `luo2026learning` | `arXiv:2606.18195` | **NeurIPS 2026** | arXiv comment 确认（暂无正式 DOI） | — |
| `zhang2026and` | `arXiv:2606.06113` | **NeurIPS 2026** | arXiv comment 确认（暂无正式 DOI） | — |

**升级示例（推荐保留原 citekey，升级为 `@inproceedings`/`@article` 并保留 `eprint`）：**
```bibtex
@inproceedings{zhang2026clawbench,
  title={{ClawBench}: Can {AI} Agents Complete Everyday Online Tasks?},
  author={Zhang, Yuxuan and Wang, Yubo and Zhu, Yipeng and Du, Penghui and Miao, Junwen and Lu, Xuan and Li, Zhuofeng and Qu, Xingwei and Guo, Zhengkang and Shen, Yuanzhe and Song, Dingjie and Zhou, Han and Zheng, Tuney and Wu, Xian and Yu, Hao and Cai, Songcheng and Lu, Yi and Hao, Yunzhuo and Lei, Minyi and Chen, Liang and Zou, Kai and Yin, Huifeng and Xu, Wendong and Jiang, Dongfu and Nie, Ping and Liu, Jiaheng and Chen, Wenhu and Allen, Kelsey R.},
  booktitle={Findings of the Association for Computational Linguistics: {EMNLP} 2026},
  pages={9386--9408},
  year={2026},
  doi={10.18653/2026.findings-emnlp.447},
  eprint={2604.08523},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  url={https://doi.org/10.18653/2026.findings-emnlp.447}
}

@inproceedings{wang2025scholarcopilot,
  title={{ScholarCopilot}: Training Large Language Models for Academic Writing with Accurate Citations},
  author={Wang, Yubo and Ma, Xueguang and Nie, Ping and Zeng, Huaye and Lyu, Zhiheng and Zhang, Yuxuan and Schneider, Benjamin and Lu, Yi and Yue, Xiang and Chen, Wenhu},
  booktitle={Proceedings of the Second Conference on Language Modeling ({COLM})},
  pages={1281--1303},
  year={2025},
  doi={10.52202/087201-0047},
  eprint={2504.00824},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  url={https://doi.org/10.52202/087201-0047}
}

@article{he2025videoscore2,
  title={{VideoScore2}: Think before You Score in Generative Video Evaluation},
  author={He, Xuan and Jiang, Dongfu and Nie, Ping and Liu, Minghao and Jiang, Zhengxuan and Su, Mingyi and Ma, Wentao and Lin, Junru and Ye, Chun and Lu, Yi and Wu, Keming and Schneider, Benjamin and Do, Quy Duc and Li, Zhuofeng and Jia, Yiming and Zhang, Yuxuan and Cheng, Guo and Wang, Haozhe and Zhou, Wangchunshu and Lin, Qunshu and Zhang, Yuanxing and Zhang, Ge and Huang, Wenhao and Chen, Wenhu},
  journal={Transactions on Machine Learning Research ({TMLR})},
  year={2026},
  eprint={2509.22799},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  url={https://openreview.net/forum?id=MpkVh4jH44}
}
```
> 其余 EMNLP 2026（`song2026dr`、`wu2026webworld`、`he2026vgi`、`yan2026openskill`）、TMLR 2026（`yang2025structeval`）与 NeurIPS 2026（`cao2026longbanana`、`luo2026learning`、`zhang2026and`）可按相同模板升级。

---

## 四、P1 标题大小写保护（`{...}`）与拼写规范化（共 40 / 50 篇）

在标准 BibTeX 样式（`plain`、`abbrv`、`IEEEtran`、`acl_natbib` 等）下，除标题第一个字母外，**未用 `{...}` 保护的大写字母都会被自动转为小写**（例如 `WebsiteBench` 会被渲染为 `Websitebench`，`LLMs` 变为 `llms`，`3D` 变为 `3d`）。

### 4.1 审计现状
- **0 / 50** 条目使用了任何内部 `{...}` 大小写保护。
- **8 篇**在 `CITEME.bib` 源文本中**已经出现大小写损坏**（Google Scholar 导出时被强制 sentence-case）：

| Citekey | 当前损坏写法 | 正确受保护写法 |
| :--- | :--- | :--- |
| `zhu2026workflow` | `Workflow-gym: ...` | `{Workflow-GYM}: Towards Long-Horizon Evaluation of Computer-Use Agentic Tasks in Real-World Professional Fields` |
| `yao2025dr` | `Dr. bench: ...` | `{Dr. Bench}: A Multidimensional Evaluation for Deep Research Agents, from Answers to Reports` |
| `he2025videoscore2` | `Videoscore2: ...` | `{VideoScore2}: Think before You Score in Generative Video Evaluation` |
| `shen2025intentionreasoner` | `Intentionreasoner: Facilitating adaptive llm safeguards...` | `{IntentionReasoner}: Facilitating Adaptive {LLM} Safeguards through Intent Reasoning and Selective Query Refinement` |
| `he2025plaicraft` | `Plaicraft: ... embodied ai` | `{PLAICraft}: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied {AI}` |
| `wang2025scholarcopilot` | `Scholarcopilot: ...` | `{ScholarCopilot}: Training Large Language Models for Academic Writing with Accurate Citations` |
| `chen2021celebhair` | `Celebhair: ... based on celeba` | `{CelebHair}: A New Large-Scale Dataset for Hairstyle Recommendation Based on {CelebA}` |
| `he2026vgi` | `VGI-BENCH: ...` | `{VGI-Bench}: Probing Visual Intelligence in Video Generation Models`（与 arXiv/EMNLP 正式标题一致） |

### 4.2 其余 32 篇需添加 `{...}` 保护的专有名词 / 缩写清单

| Citekey | 建议添加 `{...}` 保护的词元 |
| :--- | :--- |
| `zhang2026websitebench` | `{WebsiteBench}`, `{AI}` |
| `lu2026omni2vec` | `{Omni2Vec}` |
| `cao2026longbanana` | `{LongBanana}` |
| `zheng2026emoreward` | `{EmoReward}`, `{RL}` |
| `xiang2026evomemstate` | `{EvoMemState}` |
| `wang2026webharbor` | `{WebHarbor}`, `{GUI}` |
| `liang2026rege` | `{ReGE}` |
| `yang2026iquest` | `{IQuest-Q1}`, `{CLI}` |
| `liang2026stoploss` | `{StopLoss}` |
| `song2026premisecheck` | `{PremiseCheck}`, `{AI}` |
| `song2026lev` | `{LEV}` |
| `zhao2026harnessing` | `{LLMs}` |
| `du2026rsi` | `{RSI-Master}` |
| `wu2026modularrsi` | `{ModularRSI}` |
| `peng2026xdailybench` | `{xDailyBench}`, `{LLMs}` |
| `wu2026harnessdev` | `{HarnessDev}`, `{LLMs}` |
| `song2026dr` | `{Dr. Claw}`, `{AI}` |
| `wu2026aspire` | `{ASPIRE}`（摘要中使用全大写 `ASPIRE`，BibTeX 写作 `Aspire`） |
| `shi2026s3gym` | `{S3Gym}`, `{LLMs}` |
| `wu2026webworld` | `{WebWorld}` |
| `zhu2026startupbench` | `{StartupBench}` |
| `fan2026medclaw` | `{MedClaw}` |
| `wang2026lp` | `{LP-SFT}` |
| `luo2026learning` | `{dLLMs}` |
| `lu2026comprank` | `{CompRank}`, `{LLM}` |
| `yan2026openskill` | `{OpenSkill}`, `{LLM}` |
| `wang2026mira` | `{MIRA}` |
| `zhang2026rewardharness` | `{RewardHarness}` |
| `zhang2026clawbench` | `{ClawBench}`, `{AI}` |
| `wang2025wikigap` | `{WikiGap}`, `{English}`, `{Wikipedia}` |
| `yang2025structeval` | `{StructEval}`, `{LLMs}` |
| `guan2025retri3d` | `{Retri3D}`, `{3D}` |
| `zhangrewardharness` | `{RewardHarness}` |

> 另外，`zhou2024edge` 的 `booktitle` 为 `2024 IEEE international conference on bioinformatics and biomedicine (BIBM)`，建议规范化为 `{2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)}`。

---

## 五、P2 字段完整性缺失（`eprint`/`archivePrefix`/`primaryClass`/`doi`/`url`）

### 5.1 字段覆盖率统计

| 标准字段 | 当前 `CITEME.bib` 覆盖数 | 核验后可补全数 | 说明 |
| :--- | :---: | :---: | :--- |
| `year` | 49 / 50 | **50 / 50** | 补全 `zhangrewardharness` → `2026` |
| `eprint` + `archivePrefix={arXiv}` | 0 / 50 | **48 / 50** | 原 46 篇 arXiv + 新发现 `zhou2024edge` (`2411.11799`) 与 `chen2021celebhair` (`2104.06885`) |
| `primaryClass` | 0 / 50 | **48 / 50** | 全部来自 arXiv Atom API 实测分类 |
| `doi` | 0 / 50 | **48 / 50** | 9 个正式会议/出版商 DOI + 38 个 OpenAlex 核验 arXiv DOI（`10.48550/arxiv.*`）+ 1 个 Preprints.org DOI（`xiang2026evomemstate`）；仅 `zhang2026websitebench`（2026-12-23 新发布）与 `guan2025retri3d`（ICLR 无官方 DOI）留空 |
| `url` | 0 / 50 | **50 / 50** | 全部 50 篇均已核验 `abs_url` 与 `pdf_url` |

### 5.2 4 篇非 arXiv `@inproceedings` 条目的精确修复建议

#### 1. `guan2025retri3d`（ICLR 2025 Spotlight）
- **问题**：`volume={2025}` 属于非标准会议卷号写法；缺少 `url` 与 `note={Spotlight}`；标题缺少 `{Retri3D}`、`{3D}` 保护。
- **建议修复**：
```bibtex
@inproceedings{guan2025retri3d,
  title={{Retri3D}: {3D} Neural Graphics Representation Retrieval},
  author={Guan, Yushi and Kwan, Daniel and Dandurand, Jean Sebastien and Yan, Xi and Liang, Ruofan and Zhang, Yuxuan and Jain, Nilesh and Ahuja, Nilesh and Panneer, Selvakumar and Vijaykumar, Nandita},
  booktitle={Proceedings of the Thirteenth International Conference on Learning Representations ({ICLR})},
  pages={31771--31813},
  year={2025},
  note={Spotlight},
  url={https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ec3ddc465c6d650c9c419fb91f1c00a-Abstract-Conference.html}
}
```

#### 2. `zhou2024edge`（IEEE BIBM 2024 + arXiv:2411.11799）
- **问题**：缺少官方 IEEE DOI、扩展版 arXiv ID 与开源代码链接；`booktitle` 大小写未规范。
- **建议修复**：
```bibtex
@inproceedings{zhou2024edge,
  title={Edge-Enhanced Dilated Residual Attention Network for Multimodal Medical Image Fusion},
  author={Zhou, Meng and Zhang, Yuxuan and Xu, Xiaolan and Wang, Jiayi and Khalvati, Farzad},
  booktitle={2024 {IEEE} International Conference on Bioinformatics and Biomedicine ({BIBM})},
  pages={4108--4111},
  year={2024},
  organization={IEEE},
  doi={10.1109/BIBM62325.2024.10821967},
  eprint={2411.11799},
  archivePrefix={arXiv},
  primaryClass={eess.IV},
  url={https://doi.org/10.1109/BIBM62325.2024.10821967}
}
```

#### 3. `chen2021celebhair`（KSEM 2021 / Springer LNCS + arXiv:2104.06885）
- **问题**：标题中 `Celebhair` 与 `celeba` 大小写损坏；缺少 Springer DOI 与 arXiv ID。
- **建议修复**：
```bibtex
@inproceedings{chen2021celebhair,
  title={{CelebHair}: A New Large-Scale Dataset for Hairstyle Recommendation Based on {CelebA}},
  author={Chen, Yutao and Zhang, Yuxuan and Huang, Zhongrui and Luo, Zhenyao and Chen, Jinpeng},
  booktitle={International Conference on Knowledge Science, Engineering and Management ({KSEM})},
  series={Lecture Notes in Computer Science},
  pages={323--336},
  year={2021},
  publisher={Springer},
  doi={10.1007/978-3-030-82153-1_27},
  eprint={2104.06885},
  archivePrefix={arXiv},
  primaryClass={cs.CV},
  url={https://doi.org/10.1007/978-3-030-82153-1_27}
}
```

#### 4. `zhangrewardharness`（COLM 2026）
- 详见第 2.1 节与第 2.2 节。

### 5.3 标准 arXiv 预印本条目推荐模板（其余 35 篇未发表预印本）
```bibtex
@article{zhang2026websitebench,
  title={{WebsiteBench}: Can {AI} Agents Rebuild Websites through Browser Exploration?},
  author={...},
  journal={arXiv preprint arXiv:2612.39766},
  year={2026},
  eprint={2612.39766},
  archivePrefix={arXiv},
  primaryClass={cs.CL},
  url={https://arxiv.org/abs/2612.39766}
}
```

---

## 六、其他杂项与下游数据清洗记录

1. **提取 URL 尾部标点与 `.git` 后缀（已在 `data/enrichment_overrides.json` 中自动清洗并分类为 `code_url` / `project_url`）**：
   - `cao2026longbanana`: `https://long-banana.com/.` → `project_url: https://long-banana.com/`（去重）
   - `xiang2026evomemstate`: `https://github.com/XMUDeepLIT/EvoMemState.git.` → `code_url: https://github.com/XMUDeepLIT/EvoMemState`
   - `wang2026webharbor`: `https://github.com/aiming-lab/WebHarbor.` → `code_url: https://github.com/aiming-lab/WebHarbor`
   - `fan2026medclaw`: `https://fyycs.github.io/medclaw/.` → `project_url: https://fyycs.github.io/medclaw/`
   - `luo2026learning`: `https://github.com/xingzhejun/d-OPSD.` → `code_url: https://github.com/xingzhejun/d-OPSD`
   - `zhang2026watch`: `http://vidground.etuagi.com.` → `project_url: http://vidground.etuagi.com`
   - 新发现开源代码：`zhou2024edge`（arXiv:2411.11799 摘要）→ `code_url: https://github.com/simonZhou86/en_dran`
2. **Citekey 命名兼容性提醒**：
   - `zhang2026and`（取自 *Where, What, Why, **and** Importance* 的连词 `and`）与 `zhangrewardharness`（缺少四位年份）均为非典型 citekey。**强烈建议不要直接重命名已对外发布的 citekey**，以免破坏历史论文与 AI Agent 缓存中的 `\cite{...}`；如确需规范化，可在下游提供 alias 映射或仅在新条目中统一规范。
3. **文件格式**：
   - `CITEME.bib` 第 354 行末尾**缺少 POSIX 换行符（`\n`）**，建议在下次更新时补全末尾换行。
4. **上游 arXiv 源数据瑕疵记录**：
   - `yang2026iquest`（`arXiv:2610.30949`）在 arXiv 原始元数据中将 `"Yinda Chen"` 重复录入了两次；同步作者名单至 `CITEME.bib` 时建议去重。
   - `fang2025enhancing` 与 `fang2026distributional` 在 arXiv 原始元数据中第 5 作者拼写为无空格的 `"XiaofanXia"`，同步时请与合作者核实正确空格形式（如 `Xia, Xiaofan`）。

---

## 七、建议审阅与执行清单（更新 `CITEME.bib` 前）

- [ ] **决策 1**：确认 `zhangrewardharness` 与 `zhang2026rewardharness` 采用「合并为单一 COLM 2026 + arXiv 条目」还是「补全 `year={2026}` 后双条目共存」。
- [ ] **决策 2**：核实 `peng2026xdailybench`、`zhu2026startupbench`、`zhu2026workflow`、`shen2025intentionreasoner` 4 篇论文的作者归属，并确认 `zheng2026emoreward`、`du2026rsi` 中的 `Julian Zhang` 署名。
- [ ] **决策 3**：批准补全 `wang2026lp`（补入 `Yuxuan Zhang` 并更新 v4 标题）、`he2025plaicraft`（补齐 10 位作者）以及 26 篇 `and others` 条目的完整作者列表。
- [ ] **决策 4**：批准将 11 篇已录用/发表的 arXiv 预印本升级为正式会议/期刊条目（EMNLP 2026 / NeurIPS 2026 / TMLR 2026 / COLM 2025），并为全部 48 篇 arXiv 论文补齐 `eprint`/`archivePrefix`/`primaryClass`/`doi`/`url`。
- [ ] **决策 5**：批准为 40 篇标题补全 `{...}` 大小写保护、修复 8 处已损坏的大小写，并补齐文件末尾换行符。
- [ ] 更新 `CITEME.bib` 后，执行 `python3 scripts/build_all.py && python3 scripts/verify_discoverability.py` 重建全部派生索引并校验。
