"""Describe the bibliography and its exports as a portable Data Package 2.0."""

from __future__ import annotations

import csv
import hashlib
import json
import os
from pathlib import Path


# Use paths shared by a checkout and its published site. A reader can resolve
# them relative to datapackage.json without knowing how the site is hosted.
RESOURCES = (
    ("papers", "exports/papers.csv", "Citation table", "text/csv"),
    ("bibtex", "CITEME.bib", "Original BibTeX entries", "application/x-bibtex"),
    ("papers-jsonl", "exports/papers.jsonl", "One record per line", "application/x-ndjson"),
    ("catalog", "exports/papers.json", "Records, topics and statistics", "application/json"),
    ("csl-json", "exports/papers.csl.json", "CSL-JSON citations", "application/vnd.citationstyles.csl+json"),
    ("ris", "exports/papers.ris", "RIS citations", "application/x-research-info-systems"),
    ("yaml", "exports/papers.yaml", "Publication summaries", "application/yaml"),
)

INTEGER_FIELDS = {"index", "author_count", "year", "citation_count"}
DESCRIPTIONS = {
    "citekey": "Unique BibTeX key shared with CITEME.bib and the JSON Lines records.",
    "title": "Catalog title. See CITEME.bib for the original capitalization.",
    "authors": "Author names in byline order, separated by a semicolon and a space.",
    "published": "Publication or posting date at the precision available in the source.",
    "arxiv_id": "arXiv identifier kept as text to preserve all digits.",
    "doi": "DOI of the publication or preprint, without the resolver URL.",
    "categories": "arXiv categories separated by a semicolon and a space.",
    "topics": "Catalog topic slugs separated by a semicolon and a space.",
    "keywords": "Search terms separated by a semicolon and a space.",
    "tldr": "Editorial summary of the paper.",
}


def _field(name: str) -> dict:
    field = {"name": name, "type": "integer" if name in INTEGER_FIELDS else "string"}
    if name.endswith("_url"):
        field["format"] = "uri"
    if name in DESCRIPTIONS:
        field["description"] = DESCRIPTIONS[name]
    return field


def _table_schema(path: Path, dataset: dict) -> dict:
    # Read the emitted column order rather than maintaining a second CSV header.
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        header = reader.fieldnames or []
        if "citekey" not in header or len(header) != len(set(header)):
            raise ValueError("The CSV needs unique column names including citekey")
        keys = [row["citekey"] for row in reader]
    if not all(keys) or len(set(keys)) != len(keys):
        raise ValueError("The CSV contains a missing or duplicate citekey")
    if keys != [paper["citekey"] for paper in dataset["papers"]]:
        raise ValueError("CSV citekeys differ from the catalog")
    return {
        "fields": [_field(name) for name in header],
        "primaryKey": ["citekey"],
        "missingValues": [""],
    }


def write_data_package(root: Path, dataset: dict) -> None:
    """Write the descriptor after all exports are complete, without changing them."""
    resources = []
    for name, path, title, media_type in RESOURCES:
        file = root / path
        data = file.read_bytes()
        resource = {
            "name": name,
            "title": title,
            "path": path,
            "format": file.suffix[1:],
            "mediatype": media_type,
            "encoding": "utf-8",
            "bytes": len(data),
            "hash": "sha256:" + hashlib.sha256(data).hexdigest(),
        }
        if name == "papers":
            resource.update(type="table", schema=_table_schema(file, dataset))
        resources.append(resource)

    homepage = dataset["site_url"].rstrip("/") + "/"
    descriptor = {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": "agentic-ai-citations",
        "id": homepage + "#dataset",
        "title": f"{dataset['author']} Research Bibliography and Citation Catalog",
        "description": (
            f"{dataset['count']} citation records curated by {dataset['author']}. "
            "Join the CSV and JSON Lines records by citekey. Use CITEME.bib for original entries."
        ),
        "homepage": homepage,
        "created": dataset["generated_at"],
        "contributors": [{
            "title": dataset["author"],
            "path": dataset["author_website"],
            "roles": ["dataCurator"],
        }],
        "licenses": [{
            "name": "CC0-1.0",
            "path": "https://creativecommons.org/publicdomain/zero/1.0/",
        }],
        "sources": [{"title": "Bibliography source repository", "path": dataset["repository"]}],
        "resources": resources,
    }
    path = root / "datapackage.json"
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    try:
        tmp.write_bytes((json.dumps(descriptor, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)
