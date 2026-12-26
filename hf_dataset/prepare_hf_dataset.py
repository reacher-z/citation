#!/usr/bin/env python3
"""Export the citation catalog as Hugging Face JSONL and optional Parquet.

Use the same paper records as the site, including empty fields. The exporter
never uploads files or modifies CITEME.bib.
"""

from __future__ import annotations

import argparse
import json
import shlex
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.build_all import REPO_URL, SITE_URL, build_canonical_dataset, parse_bibtex_file

DEFAULT_PAPERS_JSON = REPO_ROOT / "data" / "papers.json"
DEFAULT_RAW_JSON = REPO_ROOT / "data" / "raw_metadata.json"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "hf_dataset" / "data"
DEFAULT_HF_REPO_ID = "AgPerry/agentic-ai-citations"

# Keep the 20-column public schema stable across both file formats. The first
# 19 columns come directly from the catalog. Only the Markdown is HF-specific.
SOURCE_FIELDS = (
    "citekey", "title", "authors", "year", "published", "venue", "arxiv_id",
    "doi", "abs_url", "pdf_url", "project_url", "code_url", "primary_category",
    "topics", "keywords", "tldr", "abstract", "bibtex", "bibtex_enriched",
)
LIST_FIELDS = {"authors", "topics", "keywords"}


def build_full_text_markdown(record: dict[str, Any]) -> str:
    key = record["citekey"]
    page = f"{SITE_URL}/papers/{key}"
    lines = [
        f"# {record['title']}",
        "",
        f"- **Citekey** `{key}`",
        f"- **Authors** {', '.join(record['authors'])}",
        f"- **Year** {record['year']}",
    ]
    for field, label in (
        ("published", "Published"),
        ("venue", "Venue"),
        ("arxiv_id", "arXiv ID"),
        ("primary_category", "Primary category"),
        ("topics", "Topics"),
        ("keywords", "Keywords"),
    ):
        value = record[field]
        if value:
            text = ", ".join(value) if field in LIST_FIELDS else value
            lines.append(f"- **{label}** {text}")

    links = [f"[Citation Hub]({page}.html)", f"[BibTeX]({page}.bib)"]
    if record["doi"]:
        links.append(f"[DOI](https://doi.org/{record['doi']})")
    for field, label in (
        ("abs_url", "Paper"),
        ("pdf_url", "PDF"),
        ("project_url", "Project"),
        ("code_url", "Code"),
    ):
        if record[field]:
            links.append(f"[{label}]({record[field]})")
    lines.append("- **Links** " + " | ".join(links))

    for field, label in (("tldr", "Summary"), ("abstract", "Abstract")):
        if record[field]:
            lines.extend(["", f"## {label}", "", record[field]])
    lines.extend([
        "",
        "## BibTeX",
        "",
        "```bibtex",
        record["bibtex"],
        "```",
        "",
        f"[CITEME.bib]({SITE_URL}/CITEME.bib) · [Source repository]({REPO_URL})",
    ])
    return "\n".join(lines)


def transform_paper(paper: dict[str, Any]) -> dict[str, Any]:
    """Project canonical fields verbatim, with no guesses from titles or URLs."""
    key = paper.get("citekey")
    for field in SOURCE_FIELDS:
        value = paper.get(field)
        if field == "year":
            valid = type(value) is int
        elif field in LIST_FIELDS:
            valid = isinstance(value, list) and all(isinstance(s, str) and s.strip() for s in value)
        else:
            valid = isinstance(value, str)
        if not valid:
            raise ValueError(f"{key!r} has a missing or invalid {field}. Run scripts/build_all.py.")
    if not key or not paper["title"] or not paper["authors"] or not paper["bibtex"]:
        raise ValueError(f"Incomplete citation for {key!r}")
    record = {field: paper[field] for field in SOURCE_FIELDS}
    record["full_text_markdown"] = build_full_text_markdown(record)
    return record


def load_source_papers(input_path: Path | None) -> tuple[Path, list[dict[str, Any]]]:
    chosen = input_path or (DEFAULT_PAPERS_JSON if DEFAULT_PAPERS_JSON.exists() else DEFAULT_RAW_JSON)
    chosen = chosen.resolve()
    if not chosen.is_file():
        raise FileNotFoundError(f"Catalog not found at {chosen}. Run scripts/build_all.py.")

    root = chosen.parent.parent
    if chosen == root / "data" / "raw_metadata.json":
        # A raw snapshot lacks some author lists, abstracts and venue details.
        # Apply the same BibTeX and curated overrides as the main builder.
        payload = build_canonical_dataset(root)
    else:
        payload = json.loads(chosen.read_text(encoding="utf-8"))
    papers = payload.get("papers") if isinstance(payload, dict) else payload
    if not isinstance(papers, list) or not papers or not all(isinstance(p, dict) for p in papers):
        raise ValueError(f"Expected a nonempty list of paper records in {chosen}")
    if isinstance(payload, dict) and payload.get("count", len(papers)) != len(papers):
        raise ValueError(f"Incorrect paper count in {chosen}")
    keys = [p.get("citekey") for p in papers]
    if not all(isinstance(k, str) and k for k in keys) or len(set(keys)) != len(keys):
        raise ValueError(f"Missing or duplicate citekey in {chosen}")

    # A stale local catalog should never silently produce a new Hub release.
    if chosen.parent.name == "data" and (root / "CITEME.bib").is_file():
        entries = parse_bibtex_file(root / "CITEME.bib")
        original = {p["citekey"]: p["bibtex"] for p in entries}
        exported = {p["citekey"]: p.get("bibtex") for p in papers}
        if len(original) != len(entries) or original != exported:
            raise ValueError("Catalog differs from CITEME.bib. Run scripts/build_all.py.")
    return chosen, papers


def write_jsonl(records: list[dict[str, Any]], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for record in records:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def try_write_parquet(records: list[dict[str, Any]], path: Path) -> bool:
    try:
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError:
        return False

    types = {field: pa.list_(pa.string()) for field in LIST_FIELDS}
    types["year"] = pa.int64()
    schema = pa.schema([
        (key, types.get(key, pa.string())) for key in (*SOURCE_FIELDS, "full_text_markdown")
    ])
    table = pa.Table.from_pylist(records, schema=schema)
    pq.write_table(table, path, compression="snappy")
    if pq.ParquetFile(path).read().to_pylist() != records:
        raise ValueError("Parquet round trip changed one or more records")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, help="A catalog JSON file or a checkout's data/raw_metadata.json."
    )
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--repo-id", default=DEFAULT_HF_REPO_ID,
                        help="Dataset ID used only in the suggested upload command.")
    parquet = parser.add_mutually_exclusive_group()
    parquet.add_argument("--no-parquet", action="store_true", help="Write only JSONL.")
    parquet.add_argument("--require-parquet", action="store_true",
                         help="Fail before replacing any output if PyArrow is unavailable.")
    args = parser.parse_args(argv)

    source, papers = load_source_papers(args.input)
    records = [transform_paper(p) for p in papers]
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    files = ["train.jsonl"]
    with tempfile.TemporaryDirectory(dir=out) as scratch:
        stage = Path(scratch)
        write_jsonl(records, stage / "train.jsonl")
        if not args.no_parquet and try_write_parquet(records, stage / "train.parquet"):
            files.append("train.parquet")
        elif args.require_parquet:
            parser.error("--require-parquet needs pyarrow. Install it before publishing.")
        for name in files:
            (stage / name).replace(out / name)

    print(f"Source: {source}")
    print(f"Records: {len(records)}")
    for field in ("arxiv_id", "doi", "abstract", "project_url", "code_url"):
        print(f"  {field}: {sum(bool(r[field]) for r in records)}")
    print("Years:", dict(sorted(Counter(r["year"] for r in records).items())))
    print("Topics:", dict(Counter(t for r in records for t in r["topics"]).most_common()))
    for name in files:
        print(f"Wrote {out / name} ({(out / name).stat().st_size:,} bytes)")

    if "train.parquet" not in files:
        print("The Hub split uses train.parquet, which was not refreshed. "
              "Rebuild with --require-parquet before publishing.", file=sys.stderr)
        return 0

    # Include only files produced by this run, even when --output-dir is set.
    if out == DEFAULT_OUTPUT_DIR.resolve():
        folder, target = out.parent, "."
        include = ["README.md", *(f"data/{name}" for name in files)]
    else:
        folder, target, include = out, "data", files
    print("Optional upload command for these files (not executed):")
    command = ["hf", "upload", args.repo_id, str(folder), target, "--repo-type", "dataset"]
    for name in include:
        command.extend(["--include", name])
    print(shlex.join(command))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
