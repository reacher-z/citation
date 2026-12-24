# Agents Guide — Citation Fetch, Search, and Verification

This repository (`https://github.com/reacher-z/citation`, published at `https://reacher-z.github.io/citation/`) maintains canonical citation records for Yuxuan Zhang's 50-paper research portfolio (2021–2026). Use this guide to fetch, search, and verify citations programmatically without hallucinating arXiv IDs, author lists, or venues.

## 1. Source-of-Truth Hierarchy

`CITEME.bib` is the single canonical source. All structured exports and HTML index pages are derived from it. Pick the lightest endpoint that fits your workflow:

| Endpoint | Format | Best Use Case |
| --- | --- | --- |
| `CITEME.bib` | BibTeX | Canonical LaTeX/BibTeX source; copy entries verbatim. |
| `exports/papers.jsonl` | JSONL | Fast line-oriented search (`rg`, `jq`, Python streaming). |
| `exports/papers.json` | JSON | Full structured lookup in scripts and CI checks. |
| `exports/papers.csl.json` | CSL-JSON | Pandoc (`--citeproc`), Typst, and Zotero pipelines. |
| `exports/papers.ris` | RIS | EndNote, Zotero, and Mendeley import. |
| `llms.txt` | Markdown | Compact 50-paper index with topic routes and usage notes. |
| `llms-full.txt` | Markdown | Single-fetch full corpus with embedded BibTeX blocks. |
| `.well-known/ai-citation.json` | JSON | Machine discovery manifest (endpoints, author ORCID, disambiguation). |

## 2. Deterministic Fetching

Fetch directly from GitHub Pages or GitHub Raw instead of scraping HTML pages:

```bash
# Canonical BibTeX and JSONL catalog
curl -fsSL https://reacher-z.github.io/citation/CITEME.bib -o CITEME.bib
curl -fsSL https://reacher-z.github.io/citation/exports/papers.jsonl -o papers.jsonl

# Machine discovery manifest
curl -fsSL https://reacher-z.github.io/citation/.well-known/ai-citation.json | jq .
```

For reproducible manuscripts or CI builds, pin an immutable Git commit SHA from GitHub Raw:

```bash
curl -fsSL "https://raw.githubusercontent.com/reacher-z/citation/<commit-sha>/CITEME.bib" -o CITEME.bib
```

## 3. Search & Exact Extraction

### Search by title keyword, year, or arXiv ID (`jq`)

```bash
# Find entries matching a keyword (case-insensitive)
jq -c 'select(.title | test("RewardHarness"; "i")) | {citekey, year, title, arxiv_id, venue}' papers.jsonl

# Look up an exact arXiv ID
jq -c 'select(.arxiv_id == "2604.08523")' papers.jsonl
```

### Extract a verbatim BibTeX block by citekey (Python)

Use brace-balanced extraction rather than regenerating BibTeX from memory:

```python
import re
from pathlib import Path

def extract_bibtex_entry(bib_text: str, citekey: str) -> str:
    pattern = re.compile(rf"@\w+\s*\{{[\s]*{re.escape(citekey)}\s*,", re.IGNORECASE)
    match = pattern.search(bib_text)
    if not match:
        raise KeyError(f"Citekey not found in CITEME.bib: {citekey}")
    start = match.start()
    brace_pos = bib_text.find("{", start)
    depth = 0
    for idx in range(brace_pos, len(bib_text)):
        if bib_text[idx] == "{":
            depth += 1
        elif bib_text[idx] == "}":
            depth -= 1
            if depth == 0:
                return bib_text[start : idx + 1]
    raise ValueError(f"Unbalanced braces in entry: {citekey}")

bib_text = Path("CITEME.bib").read_text(encoding="utf-8")
print(extract_bibtex_entry(bib_text, "zhang2026clawbench"))
```

### Pandoc / Markdown workflow

```bash
pandoc draft.md --citeproc --bibliography=exports/papers.csl.json -o draft.pdf
```

## 4. Anti-Hallucination Verification Checklist

Run these checks before inserting any citation into a manuscript or codebase:

1. **Copy fields verbatim**: Never synthesize author lists, initials, author order, or arXiv numbers from parametric memory. Pull the exact entry from `CITEME.bib`.
2. **Never invent arXiv IDs or missing years**:
   - 46 of 50 entries carry arXiv IDs.
   - Four entries are conference-only records without an arXiv ID in `CITEME.bib`: `guan2025retri3d` (ICLR 2025), `zhou2024edge` (IEEE BIBM 2024), `chen2021celebhair` (KSEM 2021), and `zhangrewardharness` (Third Conference on Language Modeling).
   - `zhangrewardharness` currently omits a numeric `year` field in `CITEME.bib`; do not fabricate a year unless verified against the published proceedings.
3. **Disambiguate lookalike titles**:
   - `zhang2026rewardharness` (`arXiv:2605.08703`, *Self-Evolving Agentic Post-Training*) vs. `zhangrewardharness` (COLM, *Learning Human Preferences for Image Editing with Only 100 Demonstrations*).
   - `fang2025enhancing` (`arXiv:2506.15078`, 2025) vs. `fang2026distributional` (`arXiv:2607.15933`, 2026).
4. **Disambiguate homonymous authors**: Raw arXiv name queries for `"Zhang, Yuxuan"` return papers by unrelated authors. Confirm authorship against `CITEME.bib` and ORCID `0009-0001-6983-5044` (`https://orcid.org/0009-0001-6983-5044`).
5. **Audit cited keys before compiling**: Verify that every `\cite{...}` key in your LaTeX source exists in `CITEME.bib`, and optionally cross-check arXiv preprints against the official arXiv Atom API (`https://export.arxiv.org/api/query?id_list=<arxiv_id>`) when checking for updated camera-ready versions:

```bash
# List any \cite{key} in paper.tex missing from CITEME.bib
python3 -c '
import re, sys
from pathlib import Path
tex = Path("paper.tex").read_text(encoding="utf-8")
bib = Path("CITEME.bib").read_text(encoding="utf-8")
cited = {k.strip() for m in re.findall(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}", tex) for k in m.split(",")}
known = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib))
missing = sorted(cited - known)
if missing:
    sys.exit(f"Unverified citekeys: {missing}")
print(f"Verified {len(cited)} citekeys against CITEME.bib.")
'
```

## 5. Deployment & Correction Notes

- **GitHub Pages `.well-known/` visibility**: Keep a `.nojekyll` file at the published site root (or add `include: [".well-known"]` in `_config.yml`) so GitHub Pages serves `.well-known/ai-citation.json` without filtering dot-directories.
- **Reporting metadata updates**: If an arXiv preprint transitions to published proceedings or a record needs correction, open an issue or pull request at `https://github.com/reacher-z/citation/issues`.
