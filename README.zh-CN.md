# AI 论文检索与引用

[按题名、作者或 DOI 检索](https://yuxuan.world/citation/) · [下载原始 BibTeX](https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib) · [查看英文说明](https://github.com/reacher-z/citation)

Yuxuan Zhang 整理了 2021 至 2026 年间的 50 条论文记录，涉及智能体、网页与图形界面评测、多模态学习、检索等方向。其中包含合作者的研究。引用时请逐篇核对作者和版本，同一项研究的预印本与会议论文可能各有一条记录。

引用整个数据集时，请使用 [DOI 10.57967/hf/12847](https://doi.org/10.57967/hf/12847)，对应 Hugging Face 的 [602eb9a 版本](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/tree/602eb9a606b7a42a2923718038871436e4b14f54)。引用单篇论文时，请使用该论文的作者、出处和标识符。

## 按引用键查一篇论文

以 WebsiteBench 为例，打开[论文页](https://yuxuan.world/citation/papers/zhang2026websitebench.html)可以查看完整作者名单、摘要、代码和项目链接。将下列网址中的 `zhang2026websitebench` 换成其他引用键即可读取相应记录。

| 格式 | 直接链接 |
| --- | --- |
| 原始 BibTeX | [zhang2026websitebench.bib](https://yuxuan.world/citation/papers/zhang2026websitebench.bib) |
| JSON | [zhang2026websitebench.json](https://yuxuan.world/citation/api/v1/papers/zhang2026websitebench.json) |
| Markdown | [zhang2026websitebench.md](https://yuxuan.world/citation/papers/zhang2026websitebench.md) |

`bibtex` 保留原始条目和引用键。`bibtex_enriched` 补充经核对的作者、出版信息和链接。两者可能因版本差异而使用不同题名。比如 RewardHarness 的[预印本](https://yuxuan.world/citation/papers/zhang2026rewardharness.html)和[会议版](https://yuxuan.world/citation/papers/zhangrewardharness.html)使用不同的引用键，选用时请以实际阅读的版本为准。

## 导入文献管理器和数据分析工具

- Zotero、EndNote 可导入 [RIS](https://yuxuan.world/citation/exports/papers.ris)，Pandoc 可读取 [CSL-JSON](https://yuxuan.world/citation/exports/papers.csl.json)。
- [研究数据压缩包](https://yuxuan.world/citation/citation-ro-crate.zip)内含原始书目、可移植数据表、字段说明和校验值。用电子表格打开 CSV 时，请把 arXiv 编号读为文本，以保留末尾的零。
- [Hugging Face 数据集](https://huggingface.co/datasets/AgPerry/agentic-ai-citations)可直接下载 Parquet 和 JSONL。[RDF Turtle](https://yuxuan.world/citation/exports/papers.ttl)用有序列表保存论文署名。

## 连接智能体

支持 Streamable HTTP 的 MCP 客户端可连接 `https://agperry-citation-mcp.hf.space/mcp`。用 `search` 搜索，再把返回的 `id` 交给 `fetch` 读取完整记录。公开服务无须密钥，请只发送可以公开的检索词。处理未公开的稿件时，可以下载[本地安装包](https://github.com/reacher-z/citation/releases/latest)离线查询。

不接 MCP 也可以直接读取[简明索引](https://yuxuan.world/citation/llms.txt)、[全部摘要和原始条目](https://yuxuan.world/citation/llms-full.txt)或 [OpenAPI 描述](https://yuxuan.world/citation/openapi.json)。
