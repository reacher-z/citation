#!/usr/bin/env python3
"""Stage and verify a public release in a new directory. No upload or Git writes."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
from zipfile import ZipFile

from build_mcpb import build_bundle


ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "CITEME.bib", "CITATION.cff", "LICENSE", "LICENSE-DATA", "codemeta.json",
    "llms.txt", "llms-full.txt", "server.json", ".well-known/ai-citation.json",
    "docs/dataset.jsonld", "data/cleaned.bib", "data/papers.json",
    "data/papers.jsonl", "data/papers.csv", "data/papers.sqlite",
    "exports/papers.csl.json", "exports/papers.ris", "exports/papers.yaml",
    "hf_dataset/data/train.jsonl", "hf_dataset/data/train.parquet",
    "exports/papers.ttl", "docs/citation-ro-crate.zip", "docs/openapi.json", "README.zh-CN.md",
)
BUNDLE = "yuxuan-citation-hub.mcpb"


def verify_data() -> None:
    import pyarrow.parquet as pq

    rows = [json.loads(line) for line in (ROOT / "hf_dataset/data/train.jsonl").read_text().splitlines()]
    if pq.ParquetFile(ROOT / "hf_dataset/data/train.parquet").read().to_pylist() != rows:
        raise ValueError("Stale Parquet file. Regenerate the Hugging Face export.")
    catalog = json.loads((ROOT / "data/papers.json").read_bytes())
    if len(rows) != catalog["count"]:
        raise ValueError("Incorrect Hugging Face row count")
    for row, paper in zip(rows, catalog["papers"]):
        if any(row[k] != paper[k] for k in row if k != "full_text_markdown"):
            raise ValueError(f"Stale Hugging Face record for {paper['citekey']}")


def verify_archives(stage: Path) -> None:
    wheel, = stage.glob("*.whl")
    source, = stage.glob("*.tar.gz")
    node, = stage.glob("*.tgz")
    with ZipFile(wheel) as whl, tarfile.open(source) as sdist, tarfile.open(node) as npm:
        for path in ("CITEME.bib", "data/papers.json", "llms-full.txt"):
            original = (ROOT / path).read_bytes()
            copies = (
                whl.read(f"mcp_server/{path}"),
                sdist.extractfile(f"{source.name[:-7]}/{path}").read(),
                npm.extractfile(f"package/data/{Path(path).name}").read(),
            )
            if any(value != original for value in copies):
                raise ValueError(f"Packaged file differs from source: {path}")


def stage_release(stage: Path, tag: str) -> None:
    verify_data()
    manifest = json.loads((ROOT / "server.json").read_bytes())
    package, = [p for p in manifest["packages"] if p["registryType"] == "mcpb"]
    bundle = build_bundle()
    if package["fileSha256"] != hashlib.sha256(bundle).hexdigest():
        raise ValueError("MCP bundle changed. Update its fileSha256 in server.json.")
    if package["identifier"] != f"{manifest['repository']['url']}/releases/download/{tag}/{BUNDLE}":
        raise ValueError("MCP bundle URL does not match this release tag")
    (stage / BUNDLE).write_bytes(bundle)
    for name in FILES:
        shutil.copyfile(ROOT / name, stage / Path(name).name)
    subprocess.run(["uv", "build", "--out-dir", stage], cwd=ROOT, check=True)
    subprocess.run(["npm", "pack", "--ignore-scripts", "--pack-destination", stage],
                   cwd=ROOT / "npm_package", check=True)
    verify_archives(stage)
    # Some versions of uv place a .gitignore in the build directory.
    (stage / ".gitignore").unlink(missing_ok=True)
    wanted = {Path(name).name for name in FILES}
    for pattern in ("*.whl", "*.tar.gz", "*.tgz", "*.mcpb"):
        artifact, = stage.glob(pattern)
        wanted.add(artifact.name)
    if wanted != {x.name for x in stage.iterdir()}:
        raise ValueError("Unexpected release files")
    sums = [f"{hashlib.sha256((stage / name).read_bytes()).hexdigest()}  {name}\n" for name in sorted(wanted)]
    (stage / "SHA256SUMS").write_text("".join(sums), encoding="ascii")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Release tag appearing in server.json")
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists():
        parser.error(f"Output already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp) / "assets"
        stage.mkdir()
        stage_release(stage, args.tag)
        stage.rename(output)
    print(f"Verified {len(list(output.iterdir()))} assets in {output}")


if __name__ == "__main__":
    main()
