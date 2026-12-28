# Publishing a citation catalog snapshot

A catalog release uses a date tag such as `v2026.12.28`. Installable tools have
separate semantic versions in `pyproject.toml`, `npm_package/package.json`,
`mcp_server/__init__.py`, and `server.json`. Keep the package names, versions and
registry namespace consistent.

## Dataset DOI

[10.57967/hf/12847](https://doi.org/10.57967/hf/12847) identifies the
[December 28 dataset](https://huggingface.co/datasets/AgPerry/agentic-ai-citations/tree/602eb9a606b7a42a2923718038871436e4b14f54).
The record in `data/catalog_citation.json` binds it to the SHA-256 of that
revision’s `data/papers.jsonl`. When the corpus changes, keep this link
as an earlier edition or add a separately registered version. Update
`CITATION.cff` and any snapshot-specific links together. Each paper retains
its own citation identifiers.

## Live links and archived files

The website, per-paper API, topic guides, full Markdown digest and hosted
`get_paper` lookups use `scripts/public_links.py` to exclude two unavailable
arXiv HTML renderings. Their abstracts and PDFs remain linked. Archived
files, downloaded releases and raw dataset resources preserve the deposited
values. Rebuild a published package from its release tag when reproducing a
specific checksum.

## Rebuild

Set the catalog version and date in `CITATION.cff` and `codemeta.json`. Use
`data/publication_metadata.json` for version-specific publisher records, with
source links. `CITEME.bib` supplies the exact original citation keys and text.
The enriched entry is a separate field. After reviewing the inputs, run the
following from the repository root with Python, Node.js, npm and uv available.

```sh
tag=v2026.12.28
python3 scripts/build_all.py
uv run --no-project --python 3.12 --with pyarrow==27.0.0 python hf_dataset/prepare_hf_dataset.py --require-parquet
python3 scripts/build_mcpb.py --tag "$tag"
```

Copy the emitted package object to the MCPB entry in `server.json`. Keep only
installable, publicly available sources in the published manifest. Regenerate
the site after updating the manifest, then run the checks.

```sh
python3 scripts/build_all.py
python3 scripts/verify_discoverability.py --strict
uv run --no-project --python 3.12 --with pyarrow==27.0.0 python -m unittest discover -s tests -v
mcp-publisher validate server.json
uv run --no-project --python 3.12 --with pyarrow==27.0.0 python scripts/prepare_release.py --tag "$tag" --output "dist/$tag"
(cd "dist/$tag" && shasum -a 256 -c SHA256SUMS)
```

The staging script verifies the three installable archives against the exact
catalog inputs, compares every Parquet row with JSONL and checks the MCPB
digest. It writes a new local directory and does not publish.

## Verify the published copies

Publish the staged files together on the reviewed commit. Compare each
download against the release's `SHA256SUMS`. The site's own
[checksum file](https://yuxuan.world/citation/SHA256SUMS) uses paths relative
to the site, and covers the site build including its SQLite index. SQLite
files may have different bytes across SQLite versions.

Use the [AgPerry dataset](https://huggingface.co/datasets/AgPerry/agentic-ai-citations)
for the data files and the [Space](https://huggingface.co/spaces/AgPerry/agentic-ai-citations-hub)
for the static site. Upload the dataset card, JSONL and Parquet together.
Check the dataset row count and compare original BibTeX against the raw
GitHub file. Verify the [MCPB](mcpb.md) URL and digest before publishing
the manifest to the [official registry](https://modelcontextprotocol.io/registry/package-types).
A successful upload establishes availability. Search visibility and use by a
training pipeline require separate evidence.
