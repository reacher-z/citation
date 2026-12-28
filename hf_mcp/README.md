---
title: AI Paper Search and BibTeX
emoji: 📖
colorFrom: indigo
colorTo: blue
sdk: gradio
sdk_version: 6.34.0
python_version: "3.12"
app_file: app.py
pinned: false
license: mit
suggested_hardware: cpu-basic
short_description: Find AI papers and retrieve original citations with MCP
datasets:
  - AgPerry/agentic-ai-citations
tags:
  - mcp
  - research
  - bibtex
  - information-retrieval
---

# AI paper search and BibTeX

Yuxuan Zhang, Frontier Lab Research Scientist, curates this [research catalog](https://yuxuan.world/citation/).
It includes collaborators' work. Use each paper's byline when citing it.

Search by title, author, DOI, arXiv ID or keyword. Use a citekey to return the original BibTeX entry.
The [dataset](https://huggingface.co/datasets/AgPerry/agentic-ai-citations) contains the full bylines and abstracts.
The [source repository](https://github.com/reacher-z/citation) also provides [offline packages](https://github.com/reacher-z/citation/releases/latest).

## Connect an MCP client

Use Streamable HTTP at `https://agperry-citation-mcp.hf.space/mcp`. No API key is required.
A cold start may take a moment on CPU Basic. Send only public research queries.

```json
{
  "mcpServers": {
    "citation": {
      "type": "http",
      "url": "https://agperry-citation-mcp.hf.space/mcp"
    }
  }
}
```

- `search(query)` returns paper identifiers, titles and citation URLs.
- `fetch(id)` returns the full record text, source links and original BibTeX.
- `search_papers`, `get_paper`, `get_bibtex`, `list_topics` and `get_corpus_stats` support structured retrieval.
- The Gradio interface also exposes its two form actions via `/gradio_api/mcp/`.

All queries use the same bundled snapshot. A query cannot fetch an arbitrary URL or change a record.
The app does not store a query history. Hosting infrastructure can log requests.
Use the local package for confidential searches.

## Run from the source repository

Install the dependencies in `hf_mcp/requirements.txt` in a dedicated environment and run
`python -m hf_mcp.app` from the repository root. The standalone Space copies this file,
`app.py` and `requirements.txt` to its root alongside the public catalog, the Python loader and `scripts/public_links.py`.
The raw resources preserve the deposited snapshot. Live paper lookups omit
unavailable arXiv HTML links and keep the paper’s abstract and PDF URLs.

The code uses the MIT license. The [bibliographic metadata](https://github.com/reacher-z/citation/blob/main/LICENSE-DATA) is available under CC0.
