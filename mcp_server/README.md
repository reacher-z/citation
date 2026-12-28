# `yuxuan-citation-hub` — MCP Server & CLI

<!-- mcp-name: io.github.reacher-z/citation -->

Search [Yuxuan Zhang’s AI bibliography](https://yuxuan.world/citation/) and
retrieve the original BibTeX from the CLI or a local Model Context Protocol
(MCP) server. The catalog includes related work by collaborators. Check each
record for its author list.

- Python 3.9 or later. No third-party runtime dependencies.
- Both the wheel and source archive include [`CITEME.bib`](https://yuxuan.world/citation/CITEME.bib), [`data/papers.json`](https://github.com/reacher-z/citation/blob/main/data/papers.json) and [`llms-full.txt`](https://yuxuan.world/citation/llms-full.txt). After installation, searches and exports work offline.
- Paste a DOI, arXiv link, exact title or citekey to retrieve a record. DOI links can include query parameters and fragments.
- A full name found in the catalog matches that byline exactly, ignoring case and extra spaces. For example, `Julian Zhang` and `Yuxuan Zhang` have separate results. Other text queries use BM25 keyword ranking.
- The stdio server accepts [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover) and legacy `initialize` handshakes. Send one JSON-RPC message per line.
- Use `--remote` before the command to request newer records from the public catalog. If the network is unavailable, the server falls back to the packaged snapshot. An explicit `--data-path` or `YUXUAN_CITATION_DATA` takes precedence.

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

### Install from GitHub

```bash
python3 -m pip install https://github.com/reacher-z/citation/archive/refs/heads/main.zip
yuxuan-cite search "website benchmark"
yuxuan-cite export --format bib --output references.bib
yuxuan-cite-mcp
```

From a checkout, use `python3 -m pip install .` instead. The two commands
`yuxuan-citation-hub` and `yuxuan-cite-mcp` start the same server. Once the
package is on PyPI, `uvx yuxuan-citation-hub` starts it directly.

---

## Agent & IDE Setup Configs

### 1. Claude Desktop

Edit `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

**Option A — Installed package:**

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "yuxuan-cite-mcp"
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
# Installed package
claude mcp add yuxuan-citation-hub -- yuxuan-cite-mcp

# Local checkout
claude mcp add yuxuan-citation-hub -- python3 /ABSOLUTE/PATH/TO/citation/mcp_server/server.py
```

### 3. Cursor

Add to `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global):

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "yuxuan-cite-mcp"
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

### 5. Codex CLI

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.yuxuan-citation-hub]
command = "yuxuan-cite-mcp"
```

---

## MCP Capabilities Reference

### Tools (5)

| Tool | Arguments | Description |
| --- | --- | --- |
| `search_papers` | `query: str`, `topic?: str`, `year?: int`, `limit?: int` | Look up a paper by identifier or title, find an author by full name, or search by keyword. |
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
yuxuan-cite search "Julian Zhang" --json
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

## Verify a release locally

From a checkout with `uv` installed, run the following commands. The tests
install the wheel and source distribution outside the checkout, run the CLI and
MCP server, and check the bytes of the raw bibliography.

```bash
python3 -m unittest discover -s tests -p test_python_package.py -v
uv build
uvx twine check --strict dist/*
```

The [source repository](https://github.com/reacher-z/citation) contains the
[agent skill](https://github.com/reacher-z/citation/tree/main/skills/yuxuan-citations)
and [MCP manifest](https://github.com/reacher-z/citation/blob/main/server.json).
See [LICENSE](https://github.com/reacher-z/citation/blob/main/LICENSE) for the
code and [LICENSE-DATA](https://github.com/reacher-z/citation/blob/main/LICENSE-DATA)
for the bibliographic metadata.
