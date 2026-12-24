# `yuxuan-citation-hub` — MCP Server & CLI

Zero-dependency **Model Context Protocol (MCP)** stdio server and CLI for searching, verifying, and citing **Yuxuan Zhang's** AI research corpus ([`reacher-z/citation`](https://github.com/reacher-z/citation)).

- **Zero external runtime dependencies** — Python 3.9+ standard library only.
- **Spec-compliant MCP JSON-RPC 2.0 over stdio** (`protocolVersion: "2024-11-05"`), supporting both newline-delimited JSON-RPC and `Content-Length` framing.
- **BM25 token-weighted search** across title, abstract, authors, venue, topics, keywords, and citekey.
- **Local-first with remote fallback**: automatically loads `data/papers.json` -> `docs/api/v1/papers.json` -> `data/raw_metadata.json` -> `CITEME.bib`, or fetches `https://reacher-z.github.io/citation/api/v1/papers.json` when installed standalone via PyPI / `uvx` (or when `--remote` is passed).

---

## Quickstart

### Run directly from a local clone (no install needed)

```bash
# CLI
python3 -m mcp_server.cli search "agent harness" --limit 5
python3 -m mcp_server.cli bib zhang2026websitebench zhang2026clawbench --enriched
python3 -m mcp_server.cli topics
python3 -m mcp_server.cli stats
python3 -m mcp_server.cli export --format md

# MCP stdio server
python3 -m mcp_server.server
```

### Install via `pip` or run via `uvx` (after PyPI release)

```bash
# Install locally from source
pip install -e .

# Or install from PyPI
pip install yuxuan-citation-hub

# CLI entry point
yuxuan-cite search "website benchmark"

# MCP server entry point (fetches remote corpus if outside repo)
yuxuan-cite-mcp --remote

# Zero-install execution with uvx
uvx --from yuxuan-citation-hub yuxuan-cite-mcp --remote
```

---

## Agent & IDE Setup Configs

### 1. Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

**Option A — PyPI / `uvx` (recommended once published):**

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "uvx",
      "args": ["--from", "yuxuan-citation-hub", "yuxuan-cite-mcp", "--remote"]
    }
  }
}
```

**Option B — Local repository checkout (works immediately):**

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/ABSOLUTE/PATH/TO/citation"
    }
  }
}
```

### 2. Claude Code

```bash
# Local repository checkout
claude mcp add yuxuan-citation-hub -- python3 -m mcp_server.server --data-path /ABSOLUTE/PATH/TO/citation/data/papers.json

# Or via uvx (once published to PyPI)
claude mcp add yuxuan-citation-hub -- uvx --from yuxuan-citation-hub yuxuan-cite-mcp --remote
```

### 3. Cursor

Add to `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global):

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "uvx",
      "args": ["--from", "yuxuan-citation-hub", "yuxuan-cite-mcp", "--remote"]
    }
  }
}
```

Or point directly at a local checkout:

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "python3",
      "args": [
        "-m",
        "mcp_server.server",
        "--data-path",
        "/ABSOLUTE/PATH/TO/citation/data/papers.json"
      ],
      "cwd": "/ABSOLUTE/PATH/TO/citation"
    }
  }
}
```

### 4. Antigravity

Add to your Antigravity MCP configuration (`~/.gemini/antigravity/mcp_config.json` or workspace MCP config):

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/ABSOLUTE/PATH/TO/citation"
    }
  }
}
```

### 5. Codex CLI / OpenClaw

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.yuxuan-citation-hub]
command = "uvx"
args = ["--from", "yuxuan-citation-hub", "yuxuan-cite-mcp", "--remote"]
```

---

## MCP Capabilities Reference

### Tools (5)

| Tool | Arguments | Description |
| --- | --- | --- |
| `search_papers` | `query: str`, `topic?: str`, `year?: int`, `limit?: int` | BM25 token-weighted search across title, abstract, authors, venue, topics, keywords, and citekey. |
| `get_paper` | `citekey: str` | Full structured metadata, abstract, arXiv/project URLs, topics, and raw + enriched BibTeX for one paper. |
| `get_bibtex` | `citekeys: list[str]`, `enriched?: bool` | Canonical BibTeX entries for one or more citekeys (`enriched=true` adds `eprint`, `archivePrefix`, `primaryClass`, `url`, `doi`, `note`). |
| `list_topics` | *(none)* | All research topics sorted by paper count with sample citekeys. |
| `get_corpus_stats` | *(none)* | Corpus totals, year breakdown, topic counts, arXiv coverage, first-author papers, and latest papers. |

### Resources (3)

| URI | MIME Type | Description |
| --- | --- | --- |
| `citation://bib/raw` | `application/x-bibtex` | Canonical raw `CITEME.bib` file. |
| `citation://llms-full` | `text/markdown` | Full LLM-friendly Markdown corpus catalog (`llms-full.txt` or synthesized equivalent). |
| `citation://papers/json` | `application/json` | Full structured JSON catalog with normalized metadata and BibTeX. |

---

## CLI Reference (`yuxuan-cite`)

```bash
# Search papers (human-readable or JSON)
yuxuan-cite search "browser exploration website" --limit 5
yuxuan-cite search "self-evolving harness" --year 2026 --json
yuxuan-cite search "" --topic "benchmark" --limit 15

# Retrieve raw or enriched BibTeX
yuxuan-cite bib zhang2026websitebench zhang2026rewardharness
yuxuan-cite bib zhang2026clawbench --enriched

# Inspect a single paper
yuxuan-cite show zhang2026websitebench
yuxuan-cite show lu2026omni2vec --json

# Browse topics and corpus stats
yuxuan-cite topics
yuxuan-cite stats --json

# Export the entire corpus
yuxuan-cite export --format bib --enriched --output references.bib
yuxuan-cite export --format json --output papers.json
yuxuan-cite export --format md --output llms-full.md
```

Environment variable override: set `YUXUAN_CITATION_DATA=/path/to/papers.json` (or `CITEME.bib`) to pin a specific local file.

---

## Publishing & Registry Submission Checklist

Follow this exact checklist to publish `yuxuan-citation-hub` across PyPI, MCP directories, and Agent Skill hubs:

### 1. PyPI (`yuxuan-citation-hub`)

- [ ] Verify build tools are installed: `python3 -m pip install --upgrade build twine`
- [ ] Verify clean build from repo root:
  ```bash
  rm -rf dist/ build/ *.egg-info
  python3 -m build
  python3 -m twine check dist/*
  ```
- [ ] Test installing the wheel into a fresh virtual environment and running smoke tests:
  ```bash
  python3 -m venv /tmp/test-cite-venv
  /tmp/test-cite-venv/bin/pip install dist/yuxuan_citation_hub-*.whl
  /tmp/test-cite-venv/bin/yuxuan-cite --remote stats
  ```
- [ ] Configure [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/) for `reacher-z/citation`, or upload manually:
  ```bash
  python3 -m twine upload dist/*
  ```
- [ ] Verify `uvx --from yuxuan-citation-hub yuxuan-cite --remote stats` works from outside the repo.

### 2. Smithery (`smithery.ai`)

- [ ] Ensure `reacher-z/citation` is public and PyPI package `yuxuan-citation-hub` is live.
- [ ] Visit <https://smithery.ai/new> and submit repository `https://github.com/reacher-z/citation`.
- [ ] Provide stdio launch command: `uvx --from yuxuan-citation-hub yuxuan-cite-mcp --remote`.
- [ ] Tag categories: `Research`, `Citations`, `BibTeX`, `AI Agents`, `Benchmarks`.

### 3. Glama (`glama.ai`)

- [ ] Visit <https://glama.ai/mcp/servers> and submit `https://github.com/reacher-z/citation`.
- [ ] Verify Glama inspects `mcp_server/server.py` and `pyproject.toml`, then claim the listing via GitHub OAuth.
- [ ] Confirm all 5 tools (`search_papers`, `get_paper`, `get_bibtex`, `list_topics`, `get_corpus_stats`) and 3 resources render on the server card.

### 4. `mcp.so` & `awesome-mcp-servers`

- [ ] Submit `https://github.com/reacher-z/citation` on <https://mcp.so/submit> with package name `yuxuan-citation-hub` and category `Research & Knowledge`.
- [ ] Open a PR to `punkpeye/awesome-mcp-servers` (and `modelcontextprotocol/servers` community list) under **Research / Academic / Knowledge**:
  ```markdown
  - [reacher-z/citation](https://github.com/reacher-z/citation) 🐍 🏠 - Zero-dependency MCP server & CLI (`yuxuan-citation-hub`) for searching and retrieving verified BibTeX citations across Yuxuan Zhang's AI agent, benchmark, and multimodal research corpus.
  ```

### 5. ClawHub & `skills.sh` (`skills/yuxuan-citations/SKILL.md`)

- [ ] Verify `skills/yuxuan-citations/SKILL.md` has valid YAML frontmatter (`name: yuxuan-citations` and concise `description`).
- [ ] Test installation via `skills.sh` CLI:
  ```bash
  npx skills add reacher-z/citation --skill yuxuan-citations
  ```
- [ ] Publish to ClawHub (OpenClaw skill registry):
  ```bash
  clawhub publish skills/yuxuan-citations \
    --slug yuxuan-citations \
    --name "Yuxuan Zhang Citations" \
    --version 1.0.0 \
    --changelog "Initial release covering 50 verified papers in reacher-z/citation"
  ```
- [ ] Verify listing resolves on `https://skills.sh/reacher-z/citation/yuxuan-citations` and ClawHub search.
