# yuxuan-citation-hub

Search the [citation catalog](https://yuxuan.world/citation/) and retrieve verbatim BibTeX in Node.js 18 or later. The package includes [CITEME.bib](https://yuxuan.world/citation/CITEME.bib), structured metadata, and a Markdown digest. The library and MCP server run offline without dependencies.

## Install from a local tarball

Download the npm tarball from [GitHub Releases](https://github.com/reacher-z/citation/releases) when available, or run `npm pack` in the repository's `npm_package` directory. In the consuming project, install the file and confirm the executable is available.

```sh
npm install --offline --no-audit --ignore-scripts ./yuxuan-citation-hub-1.0.1.tgz
./node_modules/.bin/yuxuan-citation-mcp
```

The server reads newline-delimited JSON-RPC from standard input. It waits for a client before printing a response.

To run directly from the downloaded tarball without installing it in a project, use

```sh
npx --yes --offline --ignore-scripts --package=./yuxuan-citation-hub-1.0.1.tgz yuxuan-citation-mcp
```

## Look up a citation in JavaScript

```js
import { searchPapers, getBibtex, getPaper } from "yuxuan-citation-hub";

const [hit] = searchPapers("WebsiteBench", { topic: "gui-web-agents", limit: 1 });
if (hit) {
  const key = hit.paper.citekey;
  console.log(getPaper(key).title);
  console.log(getBibtex([key]).bibtex);
}
```

- Search by title, author, topic keywords, citekey, DOI, arXiv ID, or paper URL. A standalone identifier only matches a record with that identifier. Use an empty query to browse by `topic` or `year`.
- A full name found in the catalog matches only papers listing that name. For example, `searchPapers("Julian Zhang", { limit: 50 })` and `searchPapers("Yuxuan Zhang", { limit: 50 })` preserve the separate bylines. Case and extra spaces are ignored. A partial name uses keyword search.
- `getBibtex(keys)` returns `{ bibtex, foundCount, missing }` in the requested order. Check `missing` before using the result. Set `{ enriched: true }` as the second argument to opt into supplemental metadata.
- `loadBibtex()`, `loadCatalog()`, and `loadLlmsFull()` return the full BibTeX text, parsed JSON catalog, and Markdown digest respectively.

## Connect an MCP client

Replace the path below with the absolute path to the installed server.

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "node",
      "args": ["/absolute/path/to/node_modules/yuxuan-citation-hub/mcp.mjs"]
    }
  }
}
```

Once version 1.0.1 is published on npm, clients can also run `npx -y yuxuan-citation-hub@1.0.1`. The server accepts both `server/discover` and the earlier `initialize` handshake.

| Tool | Purpose |
| --- | --- |
| `search_papers` | Find citekeys and links using a query with optional topic, year, and limit. |
| `get_paper` | Read a single record by exact citekey. |
| `get_bibtex` | Fetch canonical or enriched BibTeX for a list of citekeys. |
| `list_topics` | List topic slugs, counts, and matching papers. |
| `get_corpus_stats` | Check counts, publication years, and source addresses. |

Read the bundled files directly via `citation://bib/raw`, `citation://papers/json`, and `citation://llms-full`.

## Data and license

The [source repository](https://github.com/reacher-z/citation) maintains the catalog. See `LICENSE` and `LICENSE-DATA` for the MIT code license and bibliographic metadata terms. The collection includes collaborator papers. Use each paper's own byline when citing it.
