#!/usr/bin/env python3
"""Build the offline Node MCP bundle and optionally print its Registry package entry."""

import argparse
import hashlib
import io
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_STORED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/reacher-z/citation"
ENTRY_POINT = "server/mcp.mjs"
NODE_FILES = ("mcp.mjs", "index.mjs", "package.json")
CORPUS_FILES = ("CITEME.bib", "data/papers.json", "llms-full.txt")
TOOLS = {
    "search_papers": "Search papers by keyword, topic or year.",
    "get_paper": "Look up one paper by its exact citekey.",
    "get_bibtex": "Retrieve canonical or enriched BibTeX for selected citekeys.",
    "list_topics": "List research topics and paper counts.",
    "get_corpus_stats": "Summarize the catalog and its sources.",
}


def manifest(package: dict) -> dict:
    return {
        "manifest_version": "0.3",
        "name": package["name"],
        "display_name": "Yuxuan Zhang Citation Hub",
        "version": package["version"],
        "description": "Search the AI research catalog offline and retrieve exact BibTeX citations.",
        "author": package["author"],
        "homepage": package["homepage"],
        "repository": {"type": "git", "url": REPOSITORY},
        "support": package["bugs"]["url"],
        "license": package["license"],
        "keywords": package["keywords"],
        "compatibility": {"runtimes": {"node": package["engines"]["node"]}},
        "server": {
            "type": "node",
            "entry_point": ENTRY_POINT,
            "mcp_config": {"command": "node", "args": ["${__dirname}/" + ENTRY_POINT]},
        },
        "tools": [{"name": key, "description": value} for key, value in TOOLS.items()],
    }


def read_input(relative: str) -> bytes:
    path = ROOT / relative
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Expected a regular file without symlinks: {relative}")
    return path.read_bytes()


def build_bundle() -> bytes:
    # Only include the runtime and its resources. Never walk the checkout or run npm hooks.
    files = {name: read_input(name) for name in ("LICENSE", "LICENSE-DATA")}
    for name in NODE_FILES:
        files[f"server/{name}"] = read_input(f"npm_package/{name}")
    for source in CORPUS_FILES:
        name = Path(source).name
        data = read_input(f"npm_package/data/{name}")
        if data != read_input(source):
            raise ValueError(f"Stale npm_package/data/{name}. Run python3 scripts/build_all.py.")
        files[f"server/data/{name}"] = data

    package = json.loads(files["server/package.json"])
    files["manifest.json"] = (json.dumps(manifest(package), indent=2) + "\n").encode()

    # Fixed ZIP headers and uncompressed data keep the digest stable across zlib versions.
    buffer = io.BytesIO()
    with ZipFile(buffer, "w", compression=ZIP_STORED) as bundle:
        for name, data in sorted(files.items()):
            info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, data)
    return buffer.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist/yuxuan-citation-hub.mcpb")
    parser.add_argument("--tag", help="GitHub release tag to use in the printed package entry")
    args = parser.parse_args()
    output = args.output
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.mcpb", output.name) or output.is_symlink():
        parser.error("Choose a regular .mcpb output file with a URL-safe name")
    if args.tag is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", args.tag):
        parser.error("Choose a URL-safe release tag, e.g. v1.0.0")
    try:
        data = build_bundle()
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    output.parent.mkdir(parents=True, exist_ok=True)
    # A failed build must not truncate an existing release artifact.
    with TemporaryDirectory(dir=output.parent) as temporary:
        staged = Path(temporary) / output.name
        staged.write_bytes(data)
        staged.replace(output)
    digest = hashlib.sha256(data).hexdigest()
    if args.tag:
        entry = {
            "registryType": "mcpb",
            "identifier": f"{REPOSITORY}/releases/download/{args.tag}/{output.name}",
            "fileSha256": digest,
            "transport": {"type": "stdio"},
        }
        print(json.dumps(entry, indent=2))
    else:
        print(f"{digest}  {output}")


if __name__ == "__main__":
    main()
