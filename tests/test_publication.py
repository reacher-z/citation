"""Verify the catalog consumers actually fetch, including the per-paper APIs."""

import hashlib
from contextlib import closing
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
import unittest
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mcp_server import load_corpus
from scripts.build_all import SITE_URL, catalog_reference, parse_bibtex_file
from scripts.build_site import catalog_graph


DOCS = ROOT / "docs"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.metadata = {}
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("a", "link") and "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "meta" and attrs.get("name"):
            self.metadata.setdefault(attrs["name"], []).append(attrs.get("content"))


class PublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = {e["citekey"]: e["bibtex"] for e in parse_bibtex_file(ROOT / "CITEME.bib")}
        cls.papers = {p["citekey"]: p for p in read(ROOT / "data/papers.json")["papers"]}
        cls.api = read(DOCS / "api/v1/papers.json")
        cls.manifest = read(DOCS / ".well-known/ai-citation.json")

    def test_single_fetch_original_entries(self):
        bib = (ROOT / "CITEME.bib").read_bytes()
        header = "Yuxuan Zhang, Frontier Lab Research Scientist"
        index = (ROOT / "llms.txt").read_text(encoding="utf-8")
        full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        for filename in ("llms.txt", "llms-full.txt", "CITEME.bib", "CITATION.cff", "server.json"):
            self.assertEqual((DOCS / filename).read_bytes(), (ROOT / filename).read_bytes())
        self.assertEqual(index, (DOCS / ".well-known/llms.txt").read_text(encoding="utf-8"))
        self.assertEqual((DOCS / ".well-known/mcp.json").read_bytes(), (ROOT / "server.json").read_bytes())
        self.assertIn(header, index.splitlines()[0])
        self.assertIn(header, full.splitlines()[0])
        self.assertEqual(self.manifest["endpoints"]["bibtex"]["sha256"], hashlib.sha256(bib).hexdigest())
        blocks = re.findall(r"```bibtex\n(.*?)\n```", full, re.DOTALL)
        self.assertCountEqual(blocks, self.source.values())
        self.assertCountEqual(re.findall(r"/papers/([\w.-]+)\.md\)", index), self.source)
        self.assertCountEqual(self.source, self.papers)
        self.assertEqual(self.api["count"], len(self.source))
        self.assertEqual(self.manifest["portfolio"]["paper_count"], len(self.source))

    def test_dataset_identifier_is_bound_to_the_registered_snapshot(self):
        edition = catalog_reference(ROOT)
        self.assertEqual(edition, self.manifest["dataset_citation"])
        graph = read(DOCS / "dataset.jsonld")["@graph"]
        dataset = next(node for node in graph if node["@type"] == "Dataset")
        if edition["matches_catalog"]:
            self.assertEqual(dataset["identifier"], "https://doi.org/" + edition["doi"])
            self.assertIn(edition["url"] + "/tree/" + edition["revision"], dataset["sameAs"])
            self.assertIn(edition["doi"], (ROOT / "CITATION.cff").read_text())
        else:
            self.assertNotIn("identifier", dataset)
        self.assertNotIn(edition["doi"].lower(), {p["doi"].lower() for p in self.papers.values()})
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "data").mkdir()
            ref = Path("data/catalog_citation.json")
            (root / ref).write_bytes((ROOT / ref).read_bytes())
            (root / "data/papers.jsonl").write_bytes(b"changed snapshot")
            changed = catalog_reference(root)
            self.assertFalse(changed["matches_catalog"])
            data = catalog_graph(list(self.papers.values()), [], SITE_URL, "2026-12-28", changed)
            entity = next(n for n in data["@graph"] if n["@type"] == "Dataset")
            self.assertNotIn("identifier", entity)

    def test_api_paper_and_html_agree(self):
        templates = self.manifest["url_templates"]
        self.assertCountEqual([p["citekey"] for p in self.api["papers"]], self.source)
        for record in self.api["papers"]:
            key = record["citekey"]
            with self.subTest(citekey=key):
                p = self.papers[key]
                urls = record["urls"]
                for rel, fmt in (("json", "json"), ("markdown", "markdown"), ("bibtex", "bibtex"), ("portal", "html")):
                    self.assertEqual(urls[rel], templates[f"paper_{fmt}"].format(citekey=key))
                file = DOCS / f"api/v1/papers/{key}.json"
                self.assertEqual(read(file), record)
                self.assertEqual(record["bibtex"], self.source[key])
                self.assertEqual((DOCS / f"papers/{key}.bib").read_text().strip(), self.source[key])
                self.assertIn(self.source[key], (DOCS / f"papers/{key}.md").read_text())
                for field in ("title", "abstract", "authors", "bibtex_enriched", "year"):
                    self.assertEqual(record[field], p[field], field)
                html = Page(DOCS / f"papers/{key}.html")
                self.assertEqual(html.metadata["citation_author"], p["authors"])
                self.assertEqual(html.metadata["citation_title"], [p["title"]])
                if p["booktitle"]:
                    self.assertEqual(html.metadata["citation_conference_title"], [p["booktitle"]])
                    self.assertNotIn("citation_journal_title", html.metadata)
                if not p["arxiv_id"]:
                    for field in ("arxiv_abs", "arxiv_pdf", "arxiv_html"):
                        self.assertIsNone(urls[field])
                    self.assertEqual(urls["abstract"], p["abs_url"])
                if p["pages"]:
                    self.assertIn(p["pages"], p["bibtex_enriched"])

    def test_published_data_package_and_skill_match_their_sources(self):
        for item in read(DOCS / "datapackage.json")["resources"]:
            with self.subTest(resource=item["name"]):
                published = (DOCS / item["path"]).read_bytes()
                self.assertEqual(published, (ROOT / item["path"]).read_bytes())
                self.assertEqual("sha256:" + hashlib.sha256(published).hexdigest(), item["hash"])
        skills = DOCS / ".well-known/agent-skills"
        entry, = read(skills / "index.json")["skills"]
        source = (ROOT / "skills" / entry["name"] / "SKILL.md").read_bytes()
        self.assertEqual(entry["digest"], "sha256:" + hashlib.sha256(source).hexdigest())
        self.assertEqual((skills / entry["name"] / "SKILL.md").read_bytes(), source)
        self.assertEqual(entry["url"], f"{SITE_URL}/.well-known/agent-skills/{entry['name']}/SKILL.md")

    def test_registered_tools_match_build_inputs(self):
        from io import BytesIO
        from zipfile import ZipFile

        from mcp_server import __version__
        from scripts.build_mcpb import build_bundle

        manifest = read(ROOT / "server.json")
        node = read(ROOT / "npm_package/package.json")
        extension = read(ROOT / "gemini-extension.json")
        self.assertEqual(node["mcpName"], manifest["name"])
        self.assertEqual({manifest["version"], extension["version"], node["version"]}, {__version__})
        self.assertEqual(manifest["remotes"][0]["url"], self.api["endpoints"]["mcp_endpoint"])
        package, = [p for p in manifest["packages"] if p["registryType"] == "mcpb"]
        # The release hash is checked by prepare_release.py. The live catalog
        # can receive new records before the next tagged bundle is published.
        self.assertRegex(package["fileSha256"], r"^[0-9a-f]{64}$")
        self.assertTrue(package["identifier"].startswith("https://github.com/reacher-z/citation/releases/download/"))
        with ZipFile(BytesIO(build_bundle())) as bundle:
            self.assertEqual(bundle.read("server/data/CITEME.bib"), (ROOT / "CITEME.bib").read_bytes())
            self.assertEqual(bundle.read("server/data/papers.json"), (ROOT / "data/papers.json").read_bytes())

    def test_optional_arxiv_links_in_live_views(self):
        from scripts.public_links import UNAVAILABLE_ARXIV_HTML, live_record

        digest = (DOCS / "llms-full.txt").read_text()
        topics = "\n".join(p.read_text() for p in (ROOT / "topics").glob("*.md"))
        for entry in self.api["papers"]:
            key = entry["citekey"]
            source = self.papers[key]
            pair = (source["arxiv_id"], source["arxiv_version"])
            if pair not in UNAVAILABLE_ARXIV_HTML:
                self.assertEqual(entry["urls"]["arxiv_html"], source["html_url"] or None)
                continue
            url = source["html_url"]
            page = (DOCS / f"papers/{key}.html").read_text()
            self.assertIsNone(entry["urls"]["arxiv_html"])
            self.assertNotIn(url, page)
            self.assertNotIn(url, digest)
            self.assertNotIn(url, topics)
            self.assertIn(source["abs_url"], page)
            self.assertIn(source["pdf_url"], page)
            self.assertEqual(entry["bibtex"], self.source[key])
            current = {**source, "arxiv_version": "v99"}
            self.assertEqual(live_record(current)["html_url"], url)
            self.assertTrue(url)

    def test_all_downloads_and_links(self):
        def assert_local(url):
            path = urlsplit(url).path
            self.assertTrue(path.startswith("/citation/"), url)
            if path.endswith("/"):
                path += "index.html"
            self.assertTrue((DOCS / path[len("/citation/"):]).is_file(), url)

        for html in DOCS.rglob("*.html"):
            base = f"{SITE_URL}/{html.relative_to(DOCS)}"
            for href in Page(html).links:
                url = urljoin(base, href)
                if url.startswith(SITE_URL + "/"):
                    assert_local(url)
        locs = [x.text for x in ET.parse(DOCS / "sitemap.xml").findall(".//{*}loc")]
        self.assertEqual(len(locs), len(set(locs)))
        for url in locs:
            assert_local(url)
        for endpoint in self.manifest["endpoints"].values():
            assert_local(endpoint["url"])
        for p in self.api["papers"]:
            for key in ("portal", "bibtex", "json", "markdown"):
                self.assertIn(p["urls"][key], locs)
        graph = read(DOCS / "dataset.jsonld")["@graph"]
        dataset = next(node for node in graph if node["@type"] == "Dataset")
        self.assertIn("creativecommons.org/publicdomain/zero/", dataset["license"])
        for file in dataset["distribution"]:
            if file["contentUrl"].startswith(SITE_URL + "/"):
                assert_local(file["contentUrl"])
        for line in (DOCS / "SHA256SUMS").read_text().splitlines():
            digest, name = line.split("  ", 1)
            self.assertEqual(hashlib.sha256((DOCS / name).read_bytes()).hexdigest(), digest, name)
        with closing(sqlite3.connect(f"file:{DOCS / 'papers.sqlite'}?mode=ro", uri=True)) as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(dict(db.execute("SELECT citekey, bibtex_original FROM papers")), self.source)

    def test_identifiers_never_fall_back_to_keyword_search(self):
        for path in (ROOT / "data/papers.json", DOCS / "api/v1/papers.json"):
            corpus = load_corpus(path)
            for key, record in self.papers.items():
                ids = [key, record["title"], record["title_bib"], record["abs_url"], record["page_url"]]
                if record["doi"]:
                    ids.extend([record["doi"], "https://doi.org/" + record["doi"].upper()])
                if record["related_doi"]:
                    ids.append(record["related_doi"])
                if record["arxiv_id"]:
                    ids.extend([record["arxiv_id"], f"arXiv:{record['arxiv_id']}v2", record["pdf_url"]])
                for query in filter(None, ids):
                    hits = corpus.search(query)
                    self.assertEqual([paper.citekey for paper, _ in hits], [key], query)
            self.assertFalse(corpus.search("10.48550/arXiv.0000.00000"))
            self.assertFalse(corpus.search("https://doi.org/10.18653/nonexistent"))
        key = next(iter(self.source))
        single = load_corpus(DOCS / f"api/v1/papers/{key}.json")
        self.assertEqual(single.get_paper(key).bibtex, self.source[key])
        self.assertEqual(len(single.papers), 1)


if __name__ == "__main__":
    unittest.main()
