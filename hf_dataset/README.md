---
language:
  - en
license: cc0-1.0
pretty_name: "Agentic AI & Multimodal Research Citation Corpus (Yuxuan Zhang)"
size_categories:
  - n<1K
task_categories:
  - text-retrieval
  - question-answering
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
        path: data/train.jsonl
---

# Agentic AI & Multimodal Research Citation Corpus (Yuxuan Zhang)

A curated, machine-readable bibliography and annotated research metadata corpus covering **50 verified papers** (2021–2026) curated by **Yuxuan Zhang** (`reacher-z`, PhD student at UBC / Tiger Lab, [yuxuan.world](https://yuxuan.world), [@ReacherZhang](https://x.com/ReacherZhang)) and collaborators.

Every record pairs canonical and enriched BibTeX entries with verified arXiv metadata, DOIs, project/code links, multi-label topic taxonomy, extracted keywords, concise TL;DR summaries, full abstracts, and a clean **`full_text_markdown`** document formatted for direct ingestion by RAG pipelines, citation-grounding tools, academic research agents, and text-pretraining loaders.

- **Interactive Citation Hub**: [https://yuxuan.world/citation/](https://yuxuan.world/citation/)
- **Hugging Face Interactive Space**: [https://huggingface.co/spaces/xyz-harbor/agentic-ai-citations-hub](https://huggingface.co/spaces/xyz-harbor/agentic-ai-citations-hub)
- **Source Repository**: [https://github.com/reacher-z/citation](https://github.com/reacher-z/citation)
- **Canonical BibTeX (`CITEME.bib`)**: Included directly in this dataset (`CITEME.bib`) and mirrored at [`https://yuxuan.world/citation/CITEME.bib`](https://yuxuan.world/citation/CITEME.bib)
- **Author Homepage**: [https://yuxuan.world](https://yuxuan.world) (ORCID: [`0009-0001-6983-5044`](https://orcid.org/0009-0001-6983-5044))
- **X / Twitter**: [@ReacherZhang](https://x.com/ReacherZhang)

---

## Quickstart

```python
from datasets import load_dataset

# Load the full 50-paper corpus
ds = load_dataset("xyz-harbor/agentic-ai-citations", split="train")
print(f"Loaded {len(ds)} papers")

# Inspect a flagship paper record
sample = ds[0]
print(sample["citekey"], "|", sample["title"])
print("Topics:", sample["topics"])
print("TL;DR:", sample["tldr"])
print(sample["bibtex_enriched"])

# Filter papers on self-evolving agents or GUI/web agents
agent_papers = ds.filter(
    lambda row: any(
        t in row["topics"]
        for t in ("self-evolving-agents", "gui-web-agents")
    )
)
print(f"Matched {len(agent_papers)} agent papers")

# Retrieve ready-to-index Markdown documents for RAG / citation grounding
docs = [row["full_text_markdown"] for row in ds]
```

> **Format note**: The canonical split is stored at `data/train.jsonl` (zero-dependency UTF-8 JSON Lines), which Hugging Face Hub automatically converts to Parquet on its `refs/convert/parquet` branch. If you regenerate locally with `pyarrow` installed, `prepare_hf_dataset.py` also emits `data/train.parquet` (you may switch `configs[0].data_files[0].path` to `data/train.parquet` if you prefer hosting native Parquet directly).

---

## Dataset Schema

Each row in `data/train.jsonl` is a flat JSON object with **20 typed fields**:

| Column | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `citekey` | `string` | Unique BibTeX citation key | `"zhang2026websitebench"` |
| `title` | `string` | Full paper title | `"WebsiteBench: Can AI Agents Rebuild Websites through Browser Exploration?"` |
| `authors` | `list[string]` | Full ordered list of author names | `["Yuxuan Zhang", "Yiwen Xie", ...]` |
| `year` | `int64` | Publication / preprint year | `2026` |
| `published` | `string` | ISO publication date (`YYYY-MM-DD`) or year (`YYYY`) | `"2026-12-23"` |
| `venue` | `string` | Accepted conference/journal venue or arXiv preprint string | `"NeurIPS 2026 Evaluations and Datasets Track"` |
| `arxiv_id` | `string` | Canonical arXiv identifier (`""` for non-arXiv conference papers) | `"2612.39766"` |
| `doi` | `string` | Resolvable DOI (including arXiv DataCite DOI `10.48550/arXiv.<id>`) | `"10.48550/arXiv.2612.39766"` |
| `abs_url` | `string` | arXiv abstract landing page URL (`""` if non-arXiv) | `"https://arxiv.org/abs/2612.39766"` |
| `pdf_url` | `string` | Direct arXiv PDF URL (`""` if non-arXiv) | `"https://arxiv.org/pdf/2612.39766.pdf"` |
| `project_url` | `string` | Official project / benchmark website URL (`""` if none) | `"https://website-bench.com/"` |
| `code_url` | `string` | Official open-source code repository URL (`""` if none) | `"https://github.com/EIT-NLP/Omni2Vec"` |
| `primary_category` | `string` | Primary arXiv subject category | `"cs.CL"` |
| `topics` | `list[string]` | Curated multi-label research topic slugs (1–3 per paper) | `["agent-benchmarks", "gui-web-agents"]` |
| `keywords` | `list[string]` | System/benchmark names, technical methods, and subject terms | `["WebsiteBench", "browser agents", "benchmark", ...]` |
| `tldr` | `string` | Concise 1–2 sentence core contribution summary | `"Introduces WebsiteBench, a benchmark of 70 expert-built full-stack websites..."` |
| `abstract` | `string` | Full verified abstract (50/50 coverage across arXiv, OpenReview, IEEE, Springer) | `"Can AI agents rebuild a website simply by interacting with it? ..."` |
| `bibtex` | `string` | Original canonical BibTeX entry from `CITEME.bib` | `"@article{zhang2026websitebench, ...}"` |
| `bibtex_enriched` | `string` | Enriched BibTeX with full author list, `eprint`, `doi`, `url`, and `note` | `"@article{zhang2026websitebench, ..., doi={10.48550/arXiv.2612.39766}}"` |
| `full_text_markdown` | `string` | Self-contained Markdown document (metadata, TL;DR, abstract, links, BibTeX) | `"# WebsiteBench: Can AI Agents Rebuild Websites..."` |

---

## Corpus Statistics & Research Topic Coverage

### Overview
- **Total Papers**: 50 (**50/50 verified abstracts**, **48 arXiv identifiers**, **49 DOIs**, including verified peer-reviewed venues at NeurIPS 2026, EMNLP 2026, COLM 2025/2026, ICLR 2025 Spotlight, TMLR 2026, IEEE BIBM 2024, and KSEM 2021)
- **Publication Span**: 2021 (1), 2022 (1), 2024 (1), 2025 (9), 2026 (38)
- **External Resources**: 12 dedicated project websites + 9 open-source code repositories directly linked

### Research Themes & Representative Papers

| Topic Slug | Papers | Representative Works |
| :--- | :---: | :--- |
| `self-evolving-agents` | 19 | *ModularRSI*, *RSI-Master*, *HarnessDev*, *Aspire*, *S3Gym*, *OpenSkill*, *ReGE*, *StopLoss*, *EvoMemState* |
| `post-training-reasoning` | 18 | *RewardHarness* (arXiv & COLM 2026), *EmoReward*, *LP-SFT*, *MIRA*, *d-OPSD*, *LEV*, *Persona Dosing*, *IntentionReasoner* |
| `agent-benchmarks` | 14 | *WebsiteBench*, *ClawBench*, *StartupBench*, *xDailyBench*, *Workflow-GYM*, *StructEval*, *Dr. Bench*, *LongBanana* |
| `multimodal-video-image` | 13 | *LongBanana* (NeurIPS 2026), *EmoReward*, *VideoScore2*, *VGI-BENCH*, *Watch Before You Answer*, *Omni2Vec*, *PLAICraft* |
| `retrieval-memory-data` | 12 | *Omni2Vec*, *EvoMemState*, *CompRank*, *MIRA*, *ScholarCopilot*, *Retri3D* (ICLR 2025), *WikiGap* |
| `scientific-academic-ai` | 6 | *Dr. Claw* (EMNLP 2026 Demos), *ScholarCopilot* (COLM 2025), *PremiseCheck*, *Dr. Bench*, *WikiGap*, *RSI-Master* |
| `vision-medical-3d` | 6 | *MedClaw*, *Retri3D* (ICLR 2025 Spotlight), *Multimodal Medical Image Fusion* (IEEE BIBM 2024 & arXiv), *CelebHair* (KSEM 2021) |
| `gui-web-agents` | 5 | *WebsiteBench*, *ClawBench*, *WebHarbor*, *WebWorld*, *Workflow-GYM* |

---

## Intended Uses

- **Citation Grounding & Academic RAG**: Verifying BibTeX keys, author lists, venues, arXiv IDs, and DOIs for LLM academic writing assistants (e.g., *ScholarCopilot* and *Dr. Claw* workflows).
- **Research Agent Benchmarking**: Retrieval, question answering, and multi-paper synthesis over modern agentic AI, GUI agents, recursive self-improvement, and multimodal post-training literature.
- **Pretraining & Knowledge-Graph Ingestion**: Clean, deduplicated Markdown documents (`full_text_markdown`) paired with structured identifiers (`arxiv_id`, `doi`, `project_url`, `code_url`).

---

## Reproducing Locally

```bash
git clone https://github.com/reacher-z/citation.git
cd citation
python3 hf_dataset/prepare_hf_dataset.py
```

The builder uses only the Python 3 standard library. It reads `data/papers.json` when available (falling back to `data/raw_metadata.json`) and generates `hf_dataset/data/train.jsonl` (plus `hf_dataset/data/train.parquet` when `pyarrow` is installed).

---

## Citation

If you use this corpus or cite papers from this collection, please cite the individual papers using `bibtex` / `bibtex_enriched` (or [`CITEME.bib`](https://github.com/reacher-z/citation/blob/main/CITEME.bib)), and optionally cite the corpus itself:

```bibtex
@misc{zhang2026citationcorpus,
  title={Agentic AI \& Multimodal Research Citation Corpus},
  author={Zhang, Yuxuan},
  year={2026},
  howpublished={Hugging Face Datasets \& GitHub},
  url={https://yuxuan.world/citation/},
  note={Source repository: https://github.com/reacher-z/citation}
}
```

---

## License & Attribution

- **Dataset metadata, annotations, and BibTeX records**: Released under [CC0 1.0 Universal (Public Domain Dedication)](https://creativecommons.org/publicdomain/zero/1.0/).
- **Underlying research papers and abstracts**: Copyright remains with the respective authors and publishers; arXiv abstracts and links are provided for scholarly indexing and citation purposes.
