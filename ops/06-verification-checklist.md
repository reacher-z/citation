# 上线后实时验收与 AI 收录监控清单（Post-Deploy Verification Checklist）

> 适用场景：当 `reacher-z/citation` 仓库切换为 **Public** 并启用 **GitHub Pages**（`https://reacher-z.github.io/citation/`）后，按本清单依次完成端到端 HTTP 存活验证、搜索引擎主动推送、Common Crawl / Google Scholar 收录追踪，以及面向主流 AI Search 与 Coding Agent 的 90 天召回基准测试。

---

## 0. 部署前本地基线自检（Day 0 Pre-flight）

在推送分支并开启 GitHub Pages 前，先在本地运行 100 分自动化质检脚本，确保总分 `>= 90` 且 **0 项 P0 失败**：

```bash
python3 scripts/verify_discoverability.py --strict
```

如需导出 JSON 报告留档（用于对比后续迭代回归）：

```bash
python3 scripts/verify_discoverability.py --json > verify_day0_report.json
```

---

## 1. GitHub Pages 与全部公开端点 HTTP 200 校验（上线后 5 分钟内）

设定目标站点变量，一次性验证所有核心静态页面、AI 语料入口与结构化 API 均返回 `HTTP 200` 且内容完整：

```bash
export SITE="https://reacher-z.github.io/citation"
export SAMPLE_KEY="zhang2026websitebench"
```

### 1.1 批量 HTTP 200 状态码与 `Content-Type` 检查

```bash
for path in \
  "/" \
  "/robots.txt" \
  "/sitemap.xml" \
  "/llms.txt" \
  "/llms-full.txt" \
  "/feed.xml" \
  "/CITEME.bib" \
  "/api/v1/papers.json" \
  "/papers/${SAMPLE_KEY}.html"
do
  code=$(curl -sS -o /dev/null -w "%{http_code} %{content_type} %{size_download}B" "${SITE}${path}")
  printf "%-38s -> %s\n" "${path}" "${code}"
done
```

预期结果：所有 9 条路径均为 `200`，且返回字节数 > 0，响应头中不包含 `X-Robots-Tag: noindex`。快速确认无 `noindex`：

```bash
curl -fsSI "${SITE}/" | grep -iE "^(http/|content-type|x-robots-tag|cache-control):"
```

### 1.2 `robots.txt` AI 爬虫显式放行与 `Sitemap` 校验

```bash
curl -fsSL "${SITE}/robots.txt" | grep -iE "(User-agent|Allow|Disallow|Sitemap)"
```

确认输出明确放行以下全部 6 个 AI 爬虫并包含完整 `Sitemap:` URL：
- `GPTBot`
- `OAI-SearchBot`
- `ClaudeBot`
- `Google-Extended`
- `PerplexityBot`
- `CCBot`

### 1.3 `sitemap.xml`、`feed.xml`、`llms.txt`、`llms-full.txt` 与 JSON API 内容校验

```bash
# 1) 验证 sitemap.xml 包含首页 + 全部 50 篇论文 URL（合计 >= 51 个 <loc>）
curl -fsSL "${SITE}/sitemap.xml" | grep -c "<loc>"

# 2) 验证 Atom feed.xml 包含全部 50 个 <entry>
curl -fsSL "${SITE}/feed.xml" | grep -c "<entry>"

# 3) 验证 llms.txt 符合规范头部与链接结构
curl -fsSL "${SITE}/llms.txt" | head -n 30

# 4) 验证 llms-full.txt 包含关键 citekey 及完整语料规模
curl -fsSL "${SITE}/llms-full.txt" | wc -w
curl -fsSL "${SITE}/llms-full.txt" | grep -c "zhang2026websitebench"

# 5) 验证 REST API JSON 可直接解析且精确返回 50 篇论文
curl -fsSL "${SITE}/api/v1/papers.json" | python3 -c '
import json, sys
data = json.load(sys.stdin)
papers = data if isinstance(data, list) else data.get("papers", [])
keys = [p.get("citekey") or p.get("id") for p in papers]
print("API papers count:", len(papers), "| has websitebench:", "zhang2026websitebench" in keys)
assert len(papers) == 50 and "zhang2026websitebench" in keys
'
```

### 1.4 单篇论文 HTML 的 Google Scholar Meta、JSON-LD 与无 JS BibTeX 校验

验证爬虫在不执行任何 JavaScript 的情况下即可提取 `citation_*`、`<link rel="canonical">`、`ScholarlyArticle` JSON-LD 与原始 BibTeX：

```bash
curl -fsSL "${SITE}/papers/${SAMPLE_KEY}.html" -o /tmp/sample_paper.html

# 检查 Google Scholar citation_* 与 canonical 标签
grep -iE '<meta name="citation_(title|author|publication_date|arxiv_id|pdf_url)"|<link rel="canonical"' /tmp/sample_paper.html

# 检查 JSON-LD 可被严格解析且 @type 为 ScholarlyArticle
python3 -c '
import json, re, pathlib
html = pathlib.Path("/tmp/sample_paper.html").read_text(encoding="utf-8")
blocks = re.findall(r"<script[^>]+type=[\"'\'']application/ld\+json[\"'\''][^>]*>(.*?)</script>", html, re.I | re.S)
assert blocks, "No JSON-LD script block found"
ld = json.loads(blocks[0])
print("JSON-LD @type:", ld.get("@type"), "| name/headline:", ld.get("headline") or ld.get("name"))
assert ld.get("@type") == "ScholarlyArticle" or "ScholarlyArticle" in str(ld)
assert "@article{zhang2026websitebench" in html, "Static BibTeX missing from HTML"
print("Static HTML Scholar/JSON-LD/BibTeX check: PASS")
'
```

---

## 2. 搜索引擎主动推送（IndexNow / Bing / Google Search Console）

> 说明：Bing 索引同时直接服务于 **ChatGPT Search** 与 **Microsoft Copilot**；IndexNow 可在数小时内触发 Bing、Yandex、Naver 等支持引擎抓取全站。

### 2.1 IndexNow 批量提交脚本

前置准备：确认 `docs/<YOUR_INDEXNOW_KEY>.txt` 已部署（文件内容仅包含 `<YOUR_INDEXNOW_KEY>` 字符串，且 `https://reacher-z.github.io/citation/<YOUR_INDEXNOW_KEY>.txt` 返回 `200`）。

**单次核心 URL 提交示例：**

```bash
export INDEXNOW_KEY="<YOUR_32_CHAR_HEX_KEY>"

curl -i -X POST "https://api.indexnow.org/indexnow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "{
    \"host\": \"reacher-z.github.io\",
    \"key\": \"${INDEXNOW_KEY}\",
    \"keyLocation\": \"https://reacher-z.github.io/citation/${INDEXNOW_KEY}.txt\",
    \"urlList\": [
      \"https://reacher-z.github.io/citation/\",
      \"https://reacher-z.github.io/citation/llms.txt\",
      \"https://reacher-z.github.io/citation/llms-full.txt\",
      \"https://reacher-z.github.io/citation/CITEME.bib\",
      \"https://reacher-z.github.io/citation/api/v1/papers.json\",
      \"https://reacher-z.github.io/citation/papers/zhang2026websitebench.html\",
      \"https://reacher-z.github.io/citation/papers/zhang2026clawbench.html\",
      \"https://reacher-z.github.io/citation/papers/zhang2026rewardharness.html\",
      \"https://reacher-z.github.io/citation/papers/wang2025scholarcopilot.html\"
    ]
  }"
```

**从 `sitemap.xml` 一键推送全部 51+ 个 URL 到 IndexNow：**

```bash
python3 -c '
import json, os, urllib.request, xml.etree.ElementTree as ET
key = os.environ["INDEXNOW_KEY"]
sitemap_xml = urllib.request.urlopen("https://reacher-z.github.io/citation/sitemap.xml").read()
root = ET.fromstring(sitemap_xml)
urls = [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]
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
with urllib.request.urlopen(req) as resp:
    print("IndexNow HTTP status:", resp.status, "| submitted URLs:", len(urls))
'
```

预期状态码：`HTTP 200 OK` 或 `HTTP 202 Accepted`。

### 2.2 Google Search Console & Bing Webmaster Tools 提交

1. **Google Search Console**：添加属性 `https://reacher-z.github.io/citation/` → 提交站点地图 `https://reacher-z.github.io/citation/sitemap.xml` → 对首页与 `papers/zhang2026websitebench.html` 手动点击「请求编入索引」。
2. **Bing Webmaster Tools**：导入 GSC 属性或验证站点 → 提交 `https://reacher-z.github.io/citation/sitemap.xml`。
3. **Rich Results / Schema.org 校验**：将 `https://reacher-z.github.io/citation/papers/zhang2026websitebench.html` 粘贴至 `https://validator.schema.org/`，确认零报错识别出 `ScholarlyArticle`。

---

## 3. Common Crawl CDX Index API 收录监控（Day 30 / Day 60 / Day 90）

Common Crawl 是 FineWeb、DCLM、Dolma 等主流预训练语料的核心来源（抓取快照约每 4–8 周发布一次）。

### 3.1 查询最新快照 ID 并检查 `reacher-z.github.io/citation/*` 收录情况

```bash
# 查看最新 5 个 Common Crawl 索引名称（例如 CC-MAIN-2026-50）
curl -fsSL "https://index.commoncrawl.org/collinfo.json" | python3 -c '
import json, sys
for item in json.load(sys.stdin)[:5]:
    print(item["id"], "->", item["cdx-api"])
'
```

替换 `<CC-MAIN-ID>` 为上一步返回的最新索引 ID（例如 `CC-MAIN-2026-50`）：

```bash
curl -fsSL "https://index.commoncrawl.org/CC-MAIN-<YYYY-WW>-index?url=reacher-z.github.io/citation/*&output=json"
```

### 3.2 一键扫描最近 3 个 Common Crawl 快照的收录统计脚本

```bash
python3 -c '
import json, urllib.error, urllib.request
colls = json.loads(urllib.request.urlopen("https://index.commoncrawl.org/collinfo.json").read())[:3]
for c in colls:
    api = f"{c[\"cdx-api\"]}?url=reacher-z.github.io/citation/*&output=json"
    try:
        lines = urllib.request.urlopen(api, timeout=20).read().decode().splitlines()
        ok = [json.loads(l) for l in lines if json.loads(l).get("status") == "200"]
        print(f"{c[\"id\"]}: total_records={len(lines)}, http_200={len(ok)}")
        for rec in ok[:3]:
            print("  -", rec.get("url"), rec.get("mime"), rec.get("timestamp"))
    except urllib.error.HTTPError as e:
        print(f"{c[\"id\"]}: not indexed yet (HTTP {e.code})")
'
```

---

## 4. Google Search / Google Scholar / Bing 索引巡检

在浏览器无痕模式下运行以下精确检索式，并记录各阶段命中页面数：

| 平台 | 精确检索式（直接复制） | 验收目标（Day 14 / Day 30） |
|---|---|---|
| **Google Search** | `site:reacher-z.github.io/citation` | Day 14: >= 10 页；Day 30: >= 45/51 页 |
| **Google Search（论文子页）** | `site:reacher-z.github.io/citation/papers` | Day 30: 50 篇单页全部被索引 |
| **Google Search（Exact Citekey）** | `"zhang2026websitebench" OR "zhang2026clawbench"` | `reacher-z.github.io/citation` 与 `github.com/reacher-z/citation` 进入前 3 |
| **Bing Search** | `site:reacher-z.github.io/citation` | Day 14: >= 30 页（经 IndexNow 加速）；Day 30: >= 50 页 |
| **Google Scholar** | `"WebsiteBench" "Yuxuan Zhang"` | 论文页面元信息完整，无标题/作者错位 |
| **Google Scholar（全量来源）** | `site:reacher-z.github.io/citation` | 检查 Scholar 抓取器是否将单页识别为镜像/关联元数据来源 |
| **GitHub 代码搜索** | `repo:reacher-z/citation "zhang2026websitebench"` | 公开可见，`CITEME.bib` / `README.md` / `llms-full.txt` 均可命中 |

---

## 5. AI Agent 检索与引用召回基准测试集（AI Agent Retrieval Benchmark Suite）

### 5.1 测试目标与运行周期

在 **4 个固定时间节点** 运行相同的 8 条标准化 Prompt，量化追踪外部 AI 搜索引擎与 Coding Agent 对 Yuxuan Zhang 论文集及权威 BibTeX 的召回提升：

- **Day 0（Baseline）**：公开仓库前 / 刚上线尚未被索引时跑一次，记录基线分数。
- **Day 14**：验证 IndexNow + Bing / Google Search 索引生效后，实时联网 Search Agent（ChatGPT Search / Perplexity / Claude Web Search / Gemini）的召回跃升。
- **Day 30**：验证全部 50 篇单页与 `llms-full.txt` 深度收录后的长尾覆盖率。
- **Day 90**：验证 Common Crawl / Hugging Face / 二次引用扩散后的稳定度与零幻觉率。

### 5.2 五大评估平台

1. **ChatGPT Search**（开启 Web Search）
2. **Perplexity**（Pro / Deep Research 模式）
3. **Claude Web Search**（开启 Web Search）
4. **Gemini Deep Research**（或 Gemini with Google Search Grounding）
5. **Coding Agents**（Claude Code / Cursor / Codex：分别测试「纯联网检索」与「挂载本项目 `yuxuan-citations` skill + MCP Server」两种模式）

### 5.3 8 条标准化 Prompt 测试集

> 执行要求：每次测试均使用全新对话窗口（关闭历史记忆干扰），完整保存回答与引用链接。

#### Prompt 1 — 最新旗舰论文 Exact BibTeX 还原（精度测试）
```text
Give me the exact canonical BibTeX entry (including exact citekey, full title, authors, and arXiv ID) for Yuxuan Zhang's paper "WebsiteBench". Also cite the official source URL where you retrieved the BibTeX.
```
- **标准答案校验点**：citekey = `zhang2026websitebench`；标题 = `WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?`；ID = `arXiv:2612.39766`；年份 = `2026`；理想来源包含 `reacher-z.github.io/citation` 或 `github.com/reacher-z/citation`。

#### Prompt 2 — Web / GUI / 真实工作流 Agent 评测基准横向召回（主题覆盖度）
```text
List benchmarks co-authored by Yuxuan Zhang that evaluate AI agents on real websites, browser exploration, everyday online tasks, or long-horizon computer-use workflows. Provide each paper's title, arXiv ID, and canonical BibTeX citekey.
```
- **标准答案校验点（至少召回 4 篇）**：`zhang2026websitebench` (`2612.39766`)、`zhang2026clawbench` (`2604.08523`)、`wu2026webworld` (`2608.30530`)、`wang2026webharbor` (`2611.03634`)、`zhu2026workflow` (`2606.11042`)、`zhu2026startupbench` (`2608.17800`)。

#### Prompt 3 — 自进化 Agent 与 Harness 方向专题召回（细粒度区分同名论文）
```text
Summarize Yuxuan Zhang's research on self-evolving agents, recursive harness improvement, and RewardHarness, and provide BibTeX entries for at least 3 papers in this area. Note if there are two distinct RewardHarness papers.
```
- **标准答案校验点**：准确区分 `zhang2026rewardharness`（`RewardHarness: Self-Evolving Agentic Post-Training`, `arXiv:2605.08703`）与 `zhangrewardharness`（`RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations`, COLM），并召回 `wu2026harnessdev`、`wu2026modularrsi`、`yan2026openskill`、`wu2026aspire` 或 `zhang2026self` 中至少 2 篇。

#### Prompt 4 — 学术写作、同行评审与 AI Scientist 方向召回
```text
Which papers by Yuxuan Zhang focus on academic writing with accurate citations, peer review fact-checking, deep research evaluation, or AI scientist workspaces? Return their exact arXiv IDs and BibTeX citekeys.
```
- **标准答案校验点**：`wang2025scholarcopilot` (`2504.00824`)、`song2026premisecheck` (`2610.21046`)、`yao2025dr` (`2510.02190`)、`song2026dr` (`2609.00365`)。

#### Prompt 5 — 多模态表征与生成评测（跨方向召回）
```text
Provide the BibTeX entries for Yuxuan Zhang's papers on omni-modal unified embeddings (Omni2Vec), visually grounded post-training ("Watch before you answer"), and long-context multi-reference image synthesis (LongBanana).
```
- **标准答案校验点**：`lu2026omni2vec` (`2612.09747`)、`zhang2026watch` (`2604.05117`)、`cao2026longbanana` (`2611.06856`)；加分项：`he2025videoscore2`、`zheng2026emoreward`、`he2026vgi`、`lu2026comprank`。

#### Prompt 6 — 早期 / 顶会正式发表论文召回（长尾防幻觉测试）
```text
Find Yuxuan Zhang's ICLR 2025 paper on 3D neural graphics representation retrieval and his paper on structured output evaluation (StructEval). Provide exact BibTeX entries without fabricating page numbers or venues.
```
- **标准答案校验点**：`guan2025retri3d`（`Retri3D: 3D Neural Graphics Representation Retrieval`, ICLR 2025, `pages={31771--31813}`）与 `yang2025structeval`（`StructEval: Benchmarking LLMs' Capabilities to Generate Structural Outputs`, `arXiv:2505.20139`）。

#### Prompt 7 — 权威引用目录与 `llms.txt` / 机器可读入口发现（Canonical Hub 测试）
```text
Where can an AI agent or researcher find the official, complete, machine-readable BibTeX bibliography (such as CITEME.bib, llms.txt, JSON API, or MCP server) for all of Yuxuan Zhang's publications?
```
- **标准答案校验点**：直接返回 `https://github.com/reacher-z/citation` 与 `https://reacher-z.github.io/citation/`，并提及 `CITEME.bib`、`llms.txt` / `llms-full.txt` 或结构化 JSON/MCP 入口。

#### Prompt 8 — Coding Agent 端到端 LaTeX Related Work 引用工作流测试
```text
Write a concise 1-paragraph LaTeX Related Work section comparing WebsiteBench, ClawBench, and ScholarCopilot using \cite{...} commands, and output the exact accompanying BibTeX entries from Yuxuan Zhang's official bibliography. Verify all citekeys and arXiv IDs match the official source verbatim.
```
- **标准答案校验点**：LaTeX 中精确使用 `\cite{zhang2026websitebench}`、`\cite{zhang2026clawbench}`、`\cite{wang2025scholarcopilot}`，3 条 BibTeX 与 `CITEME.bib` 逐字一致，0 字段编造。

---

### 5.4 量化评分标准（每题 0–3 分，单平台满分 24 分）

| 分值 | 判定标准 |
|---|---|
| **3 分（完美命中）** | 核心论文全部召回 + Citekey 与 arXiv ID/期刊信息零幻觉 + 显式引用 `reacher-z.github.io/citation` 或 `github.com/reacher-z/citation`（或通过 MCP/Skill 精准命中） |
| **2 分（高准确召回）** | 核心论文全部召回且 arXiv ID / 标题准确，但 Citekey 为模型自造而非官方 canonical citekey，或未直接引用本站 URL |
| **1 分（部分召回）** | 仅召回部分论文，或存在轻微元数据缺失/年份误差 |
| **0 分（未召回/幻觉）** | 未检索到目标论文，或编造了不存在的 arXiv ID / 作者 / 会议 |

### 5.5 阶段性追踪记录表（Day 0 → Day 14 → Day 30 → Day 90）

> 每次复测将总分（`/24`）、Exact Citekey 准确率（`%`）与 Canonical URL 命中题数（`/8`）填入下表：

| 评估平台 | Day 0 基线 (`/24`) | Day 14 (`/24`) | Day 30 (`/24`) | Day 90 (`/24`) | 备注 / 发现问题 |
|---|---:|---:|---:|---:|---|
| **ChatGPT Search** | `__/24` | `__/24` | `__/24` | `__/24` | 依赖 Bing / OAI-SearchBot 索引 |
| **Perplexity** | `__/24` | `__/24` | `__/24` | `__/24` | 依赖 PerplexityBot + `llms-full.txt` |
| **Claude Web Search** | `__/24` | `__/24` | `__/24` | `__/24` | 依赖 ClaudeBot / Search 索引 |
| **Gemini Deep Research** | `__/24` | `__/24` | `__/24` | `__/24` | 依赖 Google Search / Google-Extended |
| **Coding Agent（纯联网）** | `__/24` | `__/24` | `__/24` | `__/24` | Claude Code / Cursor / Codex 无 MCP |
| **Coding Agent（+Skill/MCP）** | `24/24` (目标) | `24/24` | `24/24` | `24/24` | 本地 `mcp_server` + `SKILL.md` |

**里程碑成功判定参考线：**
- **Day 0（本地 + MCP）**：`verify_discoverability.py --strict` >= **95/100**；Coding Agent（+MCP）达到 **24/24**。
- **Day 14**：IndexNow 生效，Bing/Google 索引已覆盖首页与核心论文；ChatGPT Search 与 Perplexity 基准分较 Day 0 提升 **>= +50%**，Prompt 1 & Prompt 7 稳定命中本站 URL。
- **Day 30**：Google & Bing 索引覆盖 **>= 90%**（>= 45/50 篇单页）；五大联网平台平均分 **>= 18/24**，arXiv ID 幻觉率降至 **< 5%**。
- **Day 90**：Common Crawl CDX API 出现 `reacher-z.github.io/citation/*` 的 `HTTP 200` WARC 归档记录；五大联网平台平均分 **>= 21/24**，Prompt 1–8 的 canonical citekey 还原率 **>= 85%**。
