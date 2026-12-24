# `yuxuan-citation-hub` (npm / npx MCP Server & BibTeX Corpus)

Zero-dependency Node.js package bundling the canonical `CITEME.bib`, structured `papers.json`, and `llms-full.txt` from [`reacher-z/citation`](https://github.com/reacher-z/citation), plus a ready-to-run **Model Context Protocol (MCP)** stdio server for AI coding and research agents.

- **Web Portal:** https://reacher-z.github.io/citation/
- **Raw BibTeX (via unpkg / jsDelivr once published):**
  - `https://unpkg.com/yuxuan-citation-hub/data/CITEME.bib`
  - `https://cdn.jsdelivr.net/npm/yuxuan-citation-hub/data/CITEME.bib`
  - `https://cdn.jsdelivr.net/npm/yuxuan-citation-hub/data/papers.json`
  - `https://cdn.jsdelivr.net/npm/yuxuan-citation-hub/data/llms-full.txt`

## Use as MCP Server (`npx`)

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "npx",
      "args": ["-y", "yuxuan-citation-hub"]
    }
  }
}
```

## Programmatic ESM Usage

```js
import { searchPapers, getBibtex, loadBibtex } from "yuxuan-citation-hub";

const hits = searchPapers("WebsiteBench");
console.log(getBibtex([hits[0].paper.citekey]).bibtex);
```

## Publishing to npm

```bash
cd npm_package
npm login
npm publish --access public
```
