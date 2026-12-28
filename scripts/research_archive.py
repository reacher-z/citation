"""Package the public bibliography as a reproducible, self-contained RO-Crate."""

from __future__ import annotations

import hashlib
import io
import json
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

if __package__:
    from .data_package import RESOURCES
else:  # Imported by a script run directly from scripts/.
    from data_package import RESOURCES


RO_CRATE = "https://w3id.org/ro/crate/1.2"
DATA_PACKAGE = "https://datapackage.org/profiles/2.0/datapackage.json"
METADATA = "ro-crate-metadata.json"
DOCUMENTS = {
    "datapackage.json": ("Data Package 2.0 descriptor and CSV schema", "application/json"),
    "CITATION.cff": ("Citation for the bibliography", "application/yaml"),
    "LICENSE-DATA": ("Public domain dedication for the metadata", "text/plain"),
    "README.md": ("How to import and cite the bibliography", "text/markdown"),
}


def _read(root: Path, name: str) -> bytes:
    path = root / name
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Expected a regular file without symlinks: {name}")
    return path.read_bytes()


def _readme(package: dict) -> bytes:
    return f"""# {package['title']}

{package['description']}

## Import the records

Extract the ZIP with its directory structure intact. Open `datapackage.json` in a
Data Package 2.0 reader or select this folder in an RO-Crate reader. Each export
represents the same collection. Choose one format to avoid duplicate records.

- Import `CITEME.bib` or `exports/papers.ris` into a reference manager.
- Open `exports/papers.csv` as UTF-8. Keep `arxiv_id`, `doi` and `citekey` as text.
- Read `exports/papers.jsonl` one line at a time or use `exports/papers.json`
  for a single object with a `papers` array, topic definitions and statistics.

Run this example with Python 3 from the extracted folder to check the data
against the descriptor and load the records by citation key.

```python
import hashlib
import json
from pathlib import Path

package = json.loads(Path("datapackage.json").read_bytes())
for resource in package["resources"]:
    path = Path(resource["path"])
    data = path.read_bytes()
    if "sha256:" + hashlib.sha256(data).hexdigest() != resource["hash"]:
        raise ValueError(f"Checksum mismatch for {{path}}")

with open("exports/papers.jsonl", encoding="utf-8") as stream:
    papers = {{p["citekey"]: p for p in map(json.loads, stream)}}
print(len(papers))
```

## Cite and reuse

Use `CITATION.cff` to cite the catalog and `CITEME.bib` to cite individual papers.
`LICENSE-DATA` covers the bibliographic metadata. Linked papers retain their own licenses.

[Catalog]({package['homepage']}) · [Source repository]({package['sources'][0]['path']})
""".encode("utf-8")


def _metadata(package: dict, files: dict[str, bytes]) -> bytes:
    curator = package["contributors"][0]
    license_info = package["licenses"][0]
    graph = [
        {
            "@id": METADATA, "@type": "CreativeWork",
            "conformsTo": {"@id": RO_CRATE}, "about": {"@id": "./"},
        },
        {
            "@id": "./", "@type": "Dataset",
            "name": package["title"], "description": package["description"],
            "url": package["homepage"], "identifier": package["id"],
            "datePublished": package["created"][:10],
            "creator": {"@id": "#curator"},
            "license": {"@id": license_info["path"]},
            "hasPart": [{"@id": name} for name in sorted(files)],
        },
        {
            "@id": "#curator", "@type": "Person",
            "name": curator["title"], "url": curator["path"],
        },
        {
            "@id": license_info["path"], "@type": "CreativeWork",
            "name": license_info["name"],
            "description": "Creative Commons Zero v1.0 Universal Public Domain Dedication",
        },
        {"@id": DATA_PACKAGE, "@type": "Profile", "name": "Data Package 2.0"},
    ]
    formats = dict(DOCUMENTS)
    formats.update({r["path"]: (r["title"], r["mediatype"]) for r in package["resources"]})
    for name, data in sorted(files.items()):
        title, media_type = formats[name]
        entity = {
            "@id": name, "@type": "File", "name": title, "encodingFormat": media_type,
            "contentSize": str(len(data)), "sha256": hashlib.sha256(data).hexdigest(),
        }
        if name == "datapackage.json":
            entity["conformsTo"] = {"@id": DATA_PACKAGE}
        graph.append(entity)
    document = {"@context": RO_CRATE + "/context", "@graph": graph}
    return (json.dumps(document, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def build_research_archive(root: Path) -> bytes:
    """Read a completed Data Package and return ZIP bytes without writing to the checkout."""
    root = root.resolve()
    files = {"datapackage.json": _read(root, "datapackage.json")}
    package = json.loads(files["datapackage.json"])
    if package.get("$schema") != DATA_PACKAGE:
        raise ValueError("Expected a Data Package 2.0 descriptor")

    # Never use a path supplied by the descriptor to choose files from the checkout.
    resources = package["resources"]
    expected = {name: path for name, path, _, _ in RESOURCES}
    if len(resources) != len(expected) or {r["name"]: r["path"] for r in resources} != expected:
        raise ValueError("Data Package resources differ from the public export list")
    for item in resources:
        name = expected[item["name"]]
        data = _read(root, name)
        digest = "sha256:" + hashlib.sha256(data).hexdigest()
        if item["bytes"] != len(data) or item["hash"] != digest:
            raise ValueError(f"Stale Data Package resource: {name}")
        files[name] = data
    for name in ("CITATION.cff", "LICENSE-DATA"):
        files[name] = _read(root, name)
    files["README.md"] = _readme(package)
    files[METADATA] = _metadata(package, files)

    # Fixed headers and stored entries keep the bytes stable across zlib versions.
    output = io.BytesIO()
    with ZipFile(output, "w", compression=ZIP_STORED) as archive:
        for name, data in sorted(files.items()):
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    return output.getvalue()
