---
language:
  - en
license: cc0-1.0
pretty_name: "Agentic AI & Multimodal Research Citation Corpus (Yuxuan Zhang)"
size_categories:
  - n<1K
task_categories:
  - text-retrieval
  - summarization
tags:
  - bibtex
  - citations
  - academic-papers
  - ai-agents
  - benchmarks
  - self-evolving-agents
  - gui-agents
  - multimodal
  - llm-post-training
  - arxiv
configs:
  - config_name: default
    data_files:
      - split: train
        path: data/train.parquet
---

# Agentic AI & Multimodal Research Citation Corpus

This collection contains **50 citation records from 2021–2026**. [Yuxuan Zhang](https://yuxuan.world/) ([ORCID](https://orcid.org/0009-0001-6983-5044)) curates it under [AgPerry](https://huggingface.co/AgPerry). Some entries cover collaborators’ work. Use each record’s `authors` list for attribution.

Each record includes the original BibTeX, an enriched citation, a summary and an abstract. Across the collection, 48 records have arXiv identifiers and 49 have DOIs. The records cover agent benchmarks, self-evolving agents, browser and GUI agents, multimodal evaluation, retrieval, scientific writing and related research.

[Download CITEME.bib](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/resolve/main/CITEME.bib) · [JSON Lines](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/resolve/main/data/train.jsonl) · [Parquet](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/resolve/main/data/train.parquet) · [SQLite](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/resolve/main/data/papers.sqlite)

[Browse the catalog](https://yuxuan.world/citation/) · [Open the Space](https://huggingface.co/spaces/AgPerry/agentic-ai-citations-hub) · [Related datasets](https://huggingface.co/collections/AgPerry/agentic-ai-and-multimodal-research-citations-6b2fb1777e784c03580e57f4) · [GitHub source](https://github.com/reacher-z/citation)

[Search through MCP](https://huggingface.co/spaces/AgPerry/citation-mcp) · [Portable research archive](https://yuxuan.world/citation/citation-ro-crate.zip) · [Data Package](https://yuxuan.world/citation/datapackage.json) · [RDF](https://yuxuan.world/citation/exports/papers.ttl) · [中文使用指南](https://github.com/reacher-z/citation/blob/main/README.zh-CN.md)

## Find a citation

Install the Python package with `python -m pip install datasets`. The single `train` split loads the entire catalog from Parquet, preserving dates as strings. JSON Lines contains the same records. When loading JSON Lines directly, keep `published` as text if your reader infers timestamps.

```python
from datasets import load_dataset

papers = load_dataset("AgPerry/agentic-ai-citations", split="train")
by_key = {row["citekey"]: row for row in papers}
print(by_key["zhang2026websitebench"]["bibtex"])

# Get Markdown documents for retrieval, keyed by the original citation IDs.
web_agents = {
    key: row["full_text_markdown"]
    for key, row in by_key.items()
    if "gui-web-agents" in row["topics"]
}
```

Use `citekey` to join the dataset to [the JSON API](https://yuxuan.world/citation/api/v1/papers.json). A project can have distinct preprint and conference records. For RewardHarness, `zhang2026rewardharness` identifies the [arXiv preprint](https://yuxuan.world/citation/papers/zhang2026rewardharness.html) and `zhangrewardharness` identifies the [COLM 2026 paper](https://yuxuan.world/citation/papers/zhangrewardharness.html). Select the version you used.

## Record fields

Each row has 20 fields. Unavailable text values use an empty string.

| Field | Type | Meaning |
| --- | --- | --- |
| `citekey` | string | Unique key from [CITEME.bib](https://github.com/reacher-z/citation/blob/main/CITEME.bib) |
| `title` | string | Catalog title, which may use the capitalization on the paper’s landing page |
| `authors` | list of strings | Names in the order recorded in the catalog |
| `year` | integer | Publication or preprint year |
| `published` | string | Publication or posting date, with the precision available in the source |
| `venue` | string | Venue or preprint citation |
| `arxiv_id` | string | arXiv identifier when available |
| `doi` | string | DOI of the publication or preprint |
| `abs_url` | string | Paper landing page on arXiv, OpenReview or a proceedings site |
| `pdf_url` | string | Link to the paper’s PDF |
| `project_url` | string | Project page |
| `code_url` | string | Code repository |
| `primary_category` | string | arXiv subject category when supplied |
| `topics` | list of strings | Topic slugs such as `gui-web-agents` and `self-evolving-agents` |
| `keywords` | list of strings | Search terms for the paper |
| `tldr` | string | Short editorial summary |
| `abstract` | string | Paper abstract from the catalog |
| `bibtex` | string | Exact source entry, preserving abbreviated author lists and any missing fields |
| `bibtex_enriched` | string | Citation with additional author and publication metadata where available |
| `full_text_markdown` | string | Indexable citation record with metadata, links, summary, abstract and canonical BibTeX. Full papers are available through the links. |

## Rebuild the files

The repository builds the records from `CITEME.bib`, source metadata and curated corrections. The Hugging Face exporter reads `data/papers.json` and writes to `hf_dataset/data/`.

```bash
git clone https://github.com/reacher-z/citation.git
cd citation
python3 scripts/build_all.py --skip-hf
python3 -m pip install pyarrow
python3 hf_dataset/prepare_hf_dataset.py --require-parquet
python3 -m unittest discover -s tests -p test_hf_dataset.py
```

For a JSON Lines export without optional dependencies, omit the PyArrow install and run `python3 hf_dataset/prepare_hf_dataset.py --no-parquet`. The exporter leaves existing Parquet files untouched in this mode.

## Citation and reuse

Cite the specific paper using its `bibtex` or `bibtex_enriched` field. For the catalog itself, see [CITATION.cff](https://github.com/reacher-z/citation/blob/main/CITATION.cff). To reproduce a particular snapshot, pass its Hub commit hash as the `revision` argument to `load_dataset`.

The [CC0 dedication](https://github.com/reacher-z/citation/blob/main/LICENSE-DATA) covers the compiled bibliographic metadata and BibTeX entries. The underlying papers and abstracts remain subject to their respective licenses.
