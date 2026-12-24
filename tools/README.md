# Citation developer tools

Requires Python 3.10+; no third-party runtime packages or network access.
From the citation repository root:

```sh
python3 tools/cite_cli.py search "reinforcement learning"
python3 tools/cite_cli.py get arXiv:2501.00001
python3 tools/cite_cli.py topic reinforcement-learning
python3 tools/cite_cli.py verify
python3 tools/cite_cli.py export --format csl > citations.json
```

Search and topic output JSON arrays; `get` outputs BibTeX. `verify` reports
syntax and metadata problems to stderr and exits nonzero. arXiv validation
checks the identifier format, not whether the paper exists online.

For an MCP client, set the stdio command to `python3` and the arguments to
`/absolute/path/to/citation/tools/mcp_citation_server.py`. The tools are
`search_papers(query, limit=20)`, `get_bibtex(key_or_arxiv)`, and `list_topics()`.
Search and topic results are JSON in MCP text content; BibTeX is plain text.

Both commands look for `CITEME.bib` and `exports/papers.json` in the current
directory, then next to `tools/`. Override the sources with `--bib PATH` or
`--papers PATH` before the CLI subcommand. The optional JSON index accepts an
array of papers or an object with a `papers` array. Rows have a citation `key`,
optional BibTeX fields, `topics`, and optional raw `bibtex`. BibTeX wins when
both files exist; JSON supplies additional metadata for matching keys. Topic
slugs also come from `topic`, `topics`, `keywords`, and `tags` BibTeX fields.

The package installs `reacher-cite` and `reacher-citation-mcp`. The installed
commands still need a local catalog; the package does not bundle citation data.
