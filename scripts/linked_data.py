"""Export the catalog as UTF-8 RDF Turtle using only the standard library."""

from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.parse import quote


PREFIXES = """@prefix bibo: <http://purl.org/ontology/bibo/> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix foaf: <http://xmlns.com/foaf/0.1/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> ."""


def _literal(value: str) -> str:
    # JSON string escapes also work in short Turtle strings. Keep Unicode intact.
    return json.dumps(value, ensure_ascii=False)


def write_linked_data(root: Path, dataset: dict) -> None:
    """Write exports/papers.ttl with the same article IRIs as the site's JSON-LD."""
    base = dataset["site_url"].rstrip("/")
    blocks = [PREFIXES]
    topics = {}
    for topic in dataset["topics"]:
        slug = topic["slug"]
        page = topic["site_url"]
        concept = f"<{page}#concept>"
        topics[slug] = concept
        blocks.append(
            f"{concept} a skos:Concept ;\n"
            f"    skos:prefLabel {_literal(topic['name'])} ;\n"
            f"    foaf:page <{page}> ."
        )

    for index, paper in enumerate(dataset["papers"], 1):
        key = paper["citekey"]
        page = paper["page_url"]
        bibtex = f"{base}/papers/{quote(key, safe='')}.bib"
        fields = [
            f"<{page}#article> a bibo:Article",
            f"dcterms:identifier {_literal(key)}",
            f"dcterms:title {_literal(paper['title'])}",
            f"foaf:page <{page}>",
            f"rdfs:seeAlso <{bibtex}>",
        ]
        if paper.get("year"):
            fields.append(f"dcterms:issued {_literal(str(paper['year']))}^^xsd:gYear")
        if paper.get("doi"):
            fields.append(f"bibo:doi {_literal(paper['doi'])}")
        if paper.get("abstract"):
            fields.append(f"dcterms:abstract {_literal(paper['abstract'])}")
        if paper["topics"]:
            fields.append("dcterms:subject " + ", ".join(topics[s] for s in paper["topics"]))

        # Scope each author to one byline position. Equal names alone cannot
        # identify a person across papers. Both predicates reuse the same nodes.
        authors = []
        names = []
        for position, name in enumerate(paper["authors"], 1):
            node = f"_:p{index}a{position}"
            authors.append(node)
            names.append(f"{node} a foaf:Person ; foaf:name {_literal(name)} .")
        if authors:
            fields.append("dcterms:creator " + ", ".join(authors))
            fields.append("bibo:authorList ( " + " ".join(authors) + " )")
        blocks.append(" ;\n    ".join(fields) + " .")
        if names:
            blocks.append("\n".join(names))

    path = root / "exports" / "papers.ttl"
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp.{os.getpid()}")
    try:
        tmp.write_bytes(("\n\n".join(blocks) + "\n").encode("utf-8"))
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)
