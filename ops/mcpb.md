# Offline citation bundle

Download `yuxuan-citation-hub.mcpb` from the [GitHub release](https://github.com/reacher-z/citation/releases/latest).
Compare the SHA-256 of the file with `fileSha256` in the matching release's
`server.json` before importing it into an MCPB-compatible client.

```sh
openssl dgst -sha256 yuxuan-citation-hub.mcpb
```

The bundle includes the Node.js server, the raw bibliography, the JSON catalog
and the full text digest. It runs offline with Node.js 18 or newer. A client
with a bundled Node runtime can launch it directly.

For a client that only supports stdio, extract the ZIP archive into a dedicated
directory and configure the server with the absolute path to `server/mcp.mjs`.

```json
{
  "mcpServers": {
    "yuxuan-citation-hub": {
      "command": "node",
      "args": ["/absolute/path/to/extracted-bundle/server/mcp.mjs"]
    }
  }
}
```

Try asking the client to search for WebsiteBench and return the canonical
BibTeX for `zhang2026websitebench`. The `citation://bib/raw` resource returns
the complete, unchanged `CITEME.bib`.

## Reproduce a release

From the repository root, replace the example tag below with the target tag.
Run the tests with Node.js on the path so the extracted server test runs.

```sh
python3 scripts/build_all.py
python3 scripts/verify_discoverability.py --strict
python3 tests/test_mcpb.py -v
python3 scripts/build_mcpb.py --tag v1.0.0
```

The final command writes `dist/yuxuan-citation-hub.mcpb` and prints its
[MCP Registry package entry](https://modelcontextprotocol.io/registry/package-types#mcpb-packages).
Use that entry in the `packages` array of `server.json`. Upload the same bytes
to the specified GitHub release and verify the downloaded hash. Recompute
the hash if you sign the bundle or change its contents. The builder uses
the [MCPB 0.3 manifest](https://github.com/modelcontextprotocol/mcpb/blob/main/MANIFEST.md)
and creates an unsigned archive.
