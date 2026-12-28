"""Describe the citation site's read-only JSON and BibTeX downloads."""

from __future__ import annotations

import json
from pathlib import Path


def _ref(name: str) -> dict:
    return {"$ref": f"#/components/schemas/{name}"}


def _array(item: dict) -> dict:
    return {"type": "array", "items": item}


def _record(**fields: dict) -> dict:
    # The site emits every field, using null for unavailable metadata.
    return {"type": "object", "required": list(fields), "properties": fields}


def _schemas() -> dict:
    text = {"type": "string"}
    url = {"type": "string", "format": "uri"}
    optional_text = {"type": ["string", "null"]}
    optional_url = {**optional_text, "format": "uri"}
    date = {**optional_text, "format": "date"}
    count = {"type": "integer", "minimum": 0}
    key = _ref("Citekey")
    header = dict(schema_version=text, site_url=url,
                  generated_at={"type": "string", "format": "date-time"}, count=count)
    summary = dict(citekey=key, title=text, year={"type": "integer"}, published=date)
    topic = dict(slug=text, name=text, url=url)
    return {
        "Citekey": {
            "type": "string", "minLength": 1,
            "description": "Case-sensitive BibTeX key from the papers or topics index.",
        },
        "PaperCatalog": _record(
            **header,
            author=_record(name=text, job_title=text, alternate_name=_array(text), handle=text,
                           url=url, orcid=url, github=url, twitter=url, huggingface=url, same_as=_array(url)),
            endpoints={"type": "object", "additionalProperties": text,
                       "properties": {"papers": url, "paper_template": text, "topics": url, "bibtex": url}},
            papers=_array(_ref("Paper")),
        ),
        "Paper": _record(
            **summary,
            authors=_array(text), has_et_al={"type": "boolean"}, updated=date,
            entry_type=text, publication_type=text, title_bib=text,
            pages=optional_text, publisher=optional_text, conference=optional_text,
            arxiv_version=optional_text, related_doi=optional_text, venue=optional_text,
            venue_bib=optional_text, accepted_venue=optional_text, arxiv_id=optional_text,
            doi=optional_text, primary_category=optional_text, categories=_array(text),
            topics=_array(_record(**topic)), abstract=optional_text,
            urls=_record(
                portal=url, json=url, markdown=url, bibtex=url, publication=optional_url,
                metadata_source=optional_url, abstract=optional_url, pdf=optional_url, openalex=optional_url,
                arxiv_abs=optional_url, arxiv_pdf=optional_url, arxiv_html=optional_url,
                project=optional_url, code=optional_url, huggingface=optional_url, extra=_array(url),
            ),
            bibtex={**text, "description": "Original entry from CITEME.bib."},
            bibtex_enriched={**text, "description": "Entry with additional bibliographic metadata."},
        ),
        "TopicCatalog": _record(**header, topics=_array(_ref("Topic"))),
        "Topic": _record(
            **topic, description=text, paper_count=count, citekeys=_array(key),
            papers=_array(_record(**summary, url=url)),
        ),
        "BibTeX": {"type": "string", "description": "UTF-8 BibTeX source."},
    }


def _get(operation: str, summary: str, schema: str, *, by_key: bool = False) -> dict:
    # GitHub Pages serves .bib files as downloads and missing records as HTML.
    media_type = "application/octet-stream" if schema == "BibTeX" else "application/json"
    success = {"description": summary, "content": {media_type: {"schema": _ref(schema)}}}
    get = {"operationId": operation, "summary": summary, "responses": {"200": success}}
    if by_key:
        get["parameters"] = [{"$ref": "#/components/parameters/Citekey"}]
        get["responses"]["404"] = {"$ref": "#/components/responses/UnknownCitekey"}
    return {"get": get}


def write_openapi_catalog(output_dir: Path, base_url: str) -> None:
    """Write openapi.json after the corresponding static files have been built."""
    catalog = json.loads((output_dir / "api/v1/papers.json").read_bytes())
    keys = [paper["citekey"] for paper in catalog["papers"]]
    if not keys or len(keys) != len(set(keys)) or not all(keys):
        raise ValueError("Expected a nonempty catalog with unique, nonempty citekeys")
    for name in ("CITEME.bib", "api/v1/topics.json"):
        if not (output_dir / name).is_file():
            raise FileNotFoundError(output_dir / name)
    for folder, pattern in (("papers", "*.bib"), ("api/v1/papers", "*.json")):
        published = {p.stem for p in (output_dir / folder).glob(pattern) if p.is_file()}
        missing = set(keys) - published
        if missing:
            raise ValueError(f"Missing files in {folder} for citekeys {sorted(missing)}")

    base_url = base_url.rstrip("/")
    spec = {
        "openapi": "3.1.0",
        "info": {
            "title": f"{catalog['author']['name']} Citation Catalog",
            "version": catalog["schema_version"],
            "description": (
                "Look up papers by BibTeX citekey or download the full bibliography. "
                "Use the topic index to find keys. Filter downloaded records locally. "
                "All endpoints are public and require no API key."
            ),
            "license": {"name": "CC0 1.0 Universal", "identifier": "CC0-1.0"},
        },
        "servers": [{"url": base_url}],
        "externalDocs": {"url": base_url + "/"},
        "security": [],
        "paths": {
            "/api/v1/papers.json": _get("listPapers", "List all paper records", "PaperCatalog"),
            "/api/v1/topics.json": _get("listTopics", "List topics and their papers", "TopicCatalog"),
            "/api/v1/papers/{citekey}.json": _get(
                "getPaper", "Get a paper record by citekey", "Paper", by_key=True,
            ),
            "/CITEME.bib": _get("getBibliography", "Download the complete original bibliography", "BibTeX"),
            "/papers/{citekey}.bib": _get(
                "getBibTeX", "Download one original BibTeX entry by citekey", "BibTeX", by_key=True,
            ),
        },
        "components": {
            "parameters": {
                "Citekey": {
                    "name": "citekey", "in": "path", "required": True,
                    "schema": _ref("Citekey"), "example": keys[0],
                },
            },
            "responses": {
                "UnknownCitekey": {
                    "description": "No file exists for this citekey.",
                    "content": {"text/html": {"schema": {"type": "string"}}},
                },
            },
            "schemas": _schemas(),
        },
    }
    (output_dir / "openapi.json").write_text(
        json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
