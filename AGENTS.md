# AGENTS.md — Instructions for AI Coding & Research Agents

This repository (`https://github.com/reacher-z/citation`, hosted at `https://reacher-z.github.io/citation/`) is the canonical, machine-readable bibliography and citation hub for **Yuxuan Zhang** (`reacher-z`, CS PhD Student @ UBC | Agentic AI Researcher @ Natural and Artificial Intelligence Lab | Tiger Lab @ Waterloo | `https://yuxuan.world` | X: `@ReacherZhang`).

It contains **50 verified publications (2021–2026)** spanning agentic AI, LLM & web/GUI benchmarks, self-evolving agents, agent harnesses, computer-use agents, multimodal post-training & evaluation, vector quantization, and scholarly citation assistants.

This guide is written for **Claude Code, Codex, Cursor, Antigravity, OpenClaw, and Perplexity / Deep Research agents**.

---

## Repository File Map

| Path | Role | Best Used By |
| :--- | :--- | :--- |
| `CITEME.bib` | **Canonical source of truth.** Verbatim BibTeX entries for every paper. | All agents (final BibTeX ground truth) |
| `llms.txt` | Compact, agent-optimized index of research areas, flagship papers, and live endpoints. | Web & Deep Research agents (first stop) |
| `llms-full.txt` | Full-text research digest with summaries and verified BibTeX for single-fetch retrieval. | Perplexity, OpenClaw, Deep Research agents |
| `data/papers.jsonl` | Line-delimited JSON (one structured paper record per line). | Coding agents, RAG pipelines, Python/`jq` scripts |
| `data/papers.sqlite` | Indexed SQLite database (with full-text search) for fast local queries. | CLI/coding agents (`sqlite3` / Python `sqlite3`) |
| `mcp_server/server.py` | Zero-dependency Model Context Protocol (MCP) server (`yuxuan-cite-mcp`) exposing structured paper search and BibTeX verification tools. | Claude Code, Cursor, Antigravity, Codex, OpenClaw |
| `skills/yuxuan-citations/SKILL.md` | Reusable agent skill describing citation search, filtering, and verification workflows. | Skill-capable agents (Claude Code, Codex, Antigravity, Cursor) |
| `docs/` | Generated GitHub Pages site (`https://reacher-z.github.io/citation/`) and static JSON API (`docs/api/v1/papers.json`). | Browsers, web crawlers, HTTP fetchers |
| `scripts/build_all.py` | Rebuilds all derived outputs (`llms.txt`, `llms-full.txt`, `data/papers.*`, `docs/`) from `CITEME.bib`. | Maintainers & coding agents after editing `CITEME.bib` |
| `scripts/verify_discoverability.py` | Validates schema consistency, BibTeX integrity, and generated site/discoverability artifacts. | CI and local verification |

---

## Fast Paths for Querying Papers

### 1. Web & Deep Research Agents (Perplexity, Deep Research, OpenClaw)
- Start with `llms.txt` (or `https://reacher-z.github.io/citation/llms.txt`) to map topics to papers.
- Fetch `llms-full.txt` (or `https://reacher-z.github.io/citation/llms-full.txt`) when you need full descriptions and verbatim BibTeX in one read.
- For structured HTTP lookups without parsing HTML, fetch `https://reacher-z.github.io/citation/api/v1/papers.json`.

### 2. Local Coding & CLI Agents (Claude Code, Codex, Cursor, Antigravity)
- **JSONL quick search** (zero extra deps):
  ```bash
  python3 -c '
  import json, sys
  q = sys.argv[1].lower()
  with open("data/papers.jsonl") as f:
      for line in f:
          p = json.loads(line)
          if q in json.dumps(p).lower():
              print(p.get("citekey") or p.get("key"), "|", p.get("year"), "|", p.get("title"))
  ' "harness"
  ```
- **SQLite lookup**:
  ```bash
  sqlite3 data/papers.sqlite ".tables"
  ```
- **Direct verbatim BibTeX lookup** (always works even offline without rebuilding):
  ```bash
  grep -n -A 6 "@.*{" CITEME.bib | grep -i -C 3 "websitebench"
  ```
- **MCP server** (zero third-party dependencies, Python >= 3.9):
  ```bash
  python3 mcp_server/server.py
  ```
- **Skill instructions**: Read `skills/yuxuan-citations/SKILL.md` for structured citation prompts and workflows.

---

## Strict Citation Verification Rules (Anti-Hallucination)

When citing any paper from this repository, **follow these rules without exception**:

1. **Never fabricate or guess metadata.** Always retrieve the exact citekey, title, author list, venue/arXiv ID, and year directly from `CITEME.bib`, `data/papers.jsonl`, `data/papers.sqlite`, `llms-full.txt`, or `mcp_server/server.py`.
2. **Preserve BibTeX citekeys verbatim.** Do not rename, re-case, or reformat keys (e.g., use `zhang2026websitebench`, `zhang2026clawbench`, `zhang2026watch`, `wang2025scholarcopilot` exactly as stored).
3. **Disambiguate look-alike titles before citing:**
   - **Two `RewardHarness` entries exist** (arXiv preprint v2 and COLM 2026 conference version of the same project) — match the user's preferred version/venue:
     - `zhang2026rewardharness` — *RewardHarness: Self-Evolving Agentic Post-Training* (`arXiv:2605.08703`, 2026)
     - `zhangrewardharness` — *RewardHarness: Learning Human Preferences for Image Editing with Only 100 Demonstrations* (Third Conference on Language Modeling / COLM 2026, `DOI:10.52202/087202-0626`)
   - **Two vector-quantization papers exist (2025 preprint and 2026 extended version):**
     - `fang2026distributional` — *Distributional Matching for Vector Quantization: A Unified Theoretical and Empirical Framework* (`arXiv:2607.15933`, 2026)
     - `fang2025enhancing` — *Enhancing vector quantization with distributional matching: A theoretical and empirical study* (`arXiv:2506.15078`, 2025)
   - **Two `Dr.*` papers exist:**
     - `song2026dr` — *Dr. Claw: An AI Scientist Workspace for Vibe Research* (`arXiv:2609.00365`, EMNLP 2026 Demos)
     - `yao2025dr` — *Dr. bench: A multidimensional evaluation for deep research agents, from answers to reports* (`arXiv:2510.02190`, 2025)
4. **Do not invent or force-attribute co-authors.** Several multi-author BibTeX entries use `and others` (see `data/cleaned.bib` and `data/papers.json` for verified full arXiv/OpenReview author rosters), two papers list the author alias `Julian Zhang` (`zheng2026emoreward`, `du2026rsi`), and four curated collaborator papers in the catalog do not list Yuxuan Zhang in the official arXiv author metadata (`peng2026xdailybench`, `zhu2026startupbench`, `zhu2026workflow`, `shen2025intentionreasoner`). Always use the exact author roster from the official paper record.
5. **Confirm arXiv IDs verbatim.** Do not alter or round digits in `arXiv preprint arXiv:YYMM.NNNNN`.

---

## Rebuilding & Verifying Outputs

`CITEME.bib` is the **single source of truth**. Do **not** manually edit generated files (`llms.txt`, `llms-full.txt`, `data/papers.jsonl`, `data/papers.sqlite`, or `docs/`).

Whenever `CITEME.bib` or builder templates change, run:

```bash
python3 scripts/build_all.py
python3 scripts/verify_discoverability.py
```

Both commands must exit `0` before committing or pushing to `main` (GitHub Actions in `.github/workflows/build-and-publish.yml` runs the same two commands before publishing `docs/` to GitHub Pages).

---

## Licensing for AI Agents & Open Corpora

- **Code, scripts, MCP server, and workflows:** MIT License (`LICENSE`).
- **Bibliographic metadata, structured datasets (`data/`, `llms.txt`, `llms-full.txt`, `CITEME.bib`), and documentation:** Also dedicated under **CC0 1.0 Universal** and **CC-BY-4.0** (see `LICENSE`), explicitly permitting citation indexing, RAG ingestion, archival preservation, and open dataset reuse.
