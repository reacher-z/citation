---
pretty_name: Yuxuan Zhang Research Bibliography & Citation Corpus
license: cc0-1.0
language:
- en
language_details:
- en-US
task_categories:
- text-retrieval
- other
tags:
- bibtex
- citations
- ai-agents
- agentic-rl
- benchmarks
- academic-papers
size_categories:
- n<1K
annotations_creators:
- expert-generated
language_creators:
- expert-generated
---

# Dataset Card for Yuxuan Zhang Research Bibliography & Citation Corpus

## Dataset Summary

This dataset packages a curated, machine-readable corpus of **50 research works** (45 research papers, 3 open resources, and 2 benchmarks spanning 2021–2026) authored or co-authored by **Yuxuan Zhang** (PhD student at the Vector Institute and the University of British Columbia). It unifies verified bibliographic metadata, canonical paper/project URLs, topic taxonomies, citation hooks, and ready-to-use BibTeX entries (`CITEME.bib`) for scholarly retrieval, citation grounding, and academic registry indexing.

Core research areas covered in the corpus include:

- **Agentic AI & RL Environments**: Real-world web and computer-use agents, physics-based benchmarks, and verifiable harnesses (`ClawBench`, `WebsiteBench`, `OlympicBench`, `WebWorld`, `WebHarbor`).
- **Post-Training & Recursive Self-Improvement (RSI)**: Self-evolving reward harnesses, skill acquisition, mid-training, and experience-driven agent improvement (`RewardHarness`, `OpenSkill`, `Aspire`, `S3Gym`, `HarnessDev`, `FIM-Midtraining`).
- **Evaluation, Multimodal Reasoning & Scholarly Tooling**: Automated citation synthesis, multimodal retrieval embeddings, video/generation evaluation, and structured reverse-engineering catalogs (`ScholarCopilot`, `Dr. Claw`, `VGI-BENCH`, `Omni2Vec`, `VideoScore2`, `Awesome REA`).

## Dataset Details

- **Curated by:** Yuxuan Zhang ([ORCID: 0009-0001-6983-5044](https://orcid.org/0009-0001-6983-5044))
- **Affiliation:** Vector Institute & University of British Columbia
- **Language(s):** English (`en`)
- **License:** CC0 1.0 Universal (`cc0-1.0` — Public Domain Dedication)
- **Repository:** [https://github.com/reacher-z/citation](https://github.com/reacher-z/citation)
- **Canonical Catalog:** [https://yuxuan.world/publications/](https://yuxuan.world/publications/)
- **Structured Source Index:** [https://yuxuan.world/research/papers/catalog.json](https://yuxuan.world/research/papers/catalog.json)
- **Orientation Manifest:** [https://yuxuan.world/llms.txt](https://yuxuan.world/llms.txt)

## Usage

Install the Hugging Face `datasets` library (`pip install datasets`) and load the corpus directly:

```python
from datasets import load_dataset

# Load the bibliography & citation corpus from Hugging Face Hub
dataset = load_dataset("reacher-z/citation", split="train")
print(f"Loaded {len(dataset)} bibliographic records")
print(dataset[0])

# Filter works in Agentic AI & RL Environments
agent_works = dataset.filter(
    lambda row: "Agents & RL Env" in (row.get("topics") or [])
)
for entry in agent_works.select(range(min(5, len(agent_works)))):
    canonical_url = entry.get("paper_url") or entry.get("project_url") or entry.get("url")
    print(f"[{entry.get('date', 'n.d.')}] {entry['title']} -> {canonical_url}")
```

If you cloned the source repository locally, you can also load exported JSONL records directly:

```python
from datasets import load_dataset

local_ds = load_dataset("json", data_files="dist/huggingface/*.jsonl", split="train")
print(local_ds.column_names)
```

## Dataset Structure

Each record in the corpus corresponds to one canonical work among the 50 cataloged publications, benchmarks, and resources. Depending on the exported split file, records provide structured bibliographic attributes including:

- **Identifiers & Titles:** `slug`, `title`, `source_title`, `kind` (`paper`, `benchmark`, or `resource`)
- **Attribution & Provenance:** `authors`, `date`, `venue`, `source_status`
- **Canonical Links:** `url`, `paper_url` (e.g., arXiv or proceedings link), `project_url`
- **Retrieval & Citation Content:** `topics`, `task`, `citation_hook`, `abstract`, `bibtex` (synchronized with `CITEME.bib`)

## Uses

### Direct Use

- **Academic Citation Grounding & RAG:** Grounding LLM citation-generation pipelines (e.g., scholarly writing assistants and reference verifiers) against verified titles, authors, URLs, and BibTeX keys.
- **Bibliographic Search & Knowledge Graphs:** Feeding academic search engines, metadata aggregators, and literature-mapping workflows.
- **Agentic AI Literature Analysis:** Surveying benchmarks, environments, and post-training methods across the 2021–2026 research timeline.

### Out-of-Scope Use

- **Not a Full-Text Corpus:** Records contain structured bibliographic metadata, concise task descriptions, citation hooks, and BibTeX entries rather than full paper PDFs or complete empirical tables.
- **Verify Canonical Sources for Claims:** Downstream systems should resolve empirical metrics, author order notes (such as equal-contribution markers), and final proceedings metadata against the linked canonical arXiv, publisher, or project pages.

## Dataset Creation

### Curation Rationale

Scholarly metadata for fast-moving AI agent and benchmark releases is frequently fragmented across arXiv preprints, conference proceedings, GitHub repositories, and project websites. This corpus consolidates all 50 works into a single versioned, CC0-licensed bibliographic registry compatible with BibTeX (`CITEME.bib`), Hugging Face Datasets, Zenodo DOIs, and long-term web/code archives.

### Source Data & Processing

Entries are compiled from the author's canonical publication records at [yuxuan.world/publications](https://yuxuan.world/publications/) and [catalog.json](https://yuxuan.world/research/papers/catalog.json), verified against arXiv, Semantic Scholar, Google Scholar, and official conference proceedings, and formatted for deterministic downstream export.

## Licensing & Citation

This metadata corpus is dedicated to the public domain under **CC0 1.0 Universal (`cc0-1.0`)**. Individual linked papers, codebases, and benchmarks retain their respective publisher or repository licenses.

If you reference this citation corpus in tooling or bibliographic benchmarks:

```bibtex
@misc{zhang2026citationcorpus,
  author       = {Zhang, Yuxuan},
  title        = {Yuxuan Zhang Research Bibliography \& Citation Corpus},
  year         = {2026},
  howpublished = {\url{https://github.com/reacher-z/citation}},
  url          = {https://huggingface.co/datasets/reacher-z/citation},
  note         = {ORCID: 0009-0001-6983-5044; CC0-1.0}
}
```
