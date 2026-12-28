"""Exercise the OpenAPI generator against a temporary copy of the published records."""

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.openapi_catalog import write_openapi_catalog


class OpenApiCatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.site = Path(tmp.name)
        docs = ROOT / "docs"
        shutil.copytree(docs / "api", cls.site / "api")
        shutil.copyfile(docs / "CITEME.bib", cls.site / "CITEME.bib")
        (cls.site / "papers").mkdir()
        for path in (docs / "papers").glob("*.bib"):
            shutil.copyfile(path, cls.site / "papers" / path.name)
        cls.base = "https://example.org/custom/citation"
        cls.path = cls.site / "openapi.json"
        write_openapi_catalog(cls.site, cls.base + "/")
        cls.spec = json.loads(cls.path.read_bytes())
        cls.catalog = json.loads((cls.site / "api/v1/papers.json").read_bytes())

    def resolve(self, ref):
        value = self.spec
        for key in ref["$ref"].removeprefix("#/").split("/"):
            value = value[key]
        return value

    def test_get_only_routes_and_media_types(self):
        self.assertEqual(self.spec["openapi"], "3.1.0")
        self.assertEqual(self.spec["servers"], [{"url": self.base}])
        self.assertEqual(self.spec["security"], [])
        paths = self.spec["paths"]
        expected = {
            "/api/v1/papers.json": "PaperCatalog",
            "/api/v1/topics.json": "TopicCatalog",
            "/api/v1/papers/{citekey}.json": "Paper",
            "/CITEME.bib": "BibTeX",
            "/papers/{citekey}.bib": "BibTeX",
        }
        self.assertEqual(set(paths), set(expected))
        ids = set()
        for path, schema in expected.items():
            with self.subTest(path=path):
                self.assertEqual(list(paths[path]), ["get"])
                get = paths[path]["get"]
                self.assertNotIn("requestBody", get)
                self.assertNotIn("security", get)
                ids.add(get["operationId"])
                content = get["responses"]["200"]["content"]
                mime = "application/json" if path.endswith(".json") else "application/octet-stream"
                self.assertEqual(list(content), [mime])
                self.assertEqual(self.resolve(content[mime]["schema"]), self.spec["components"]["schemas"][schema])
                if "{citekey}" in path:
                    param = self.resolve(get["parameters"][0])
                    self.assertEqual((param["name"], param["in"], param["required"]), ("citekey", "path", True))
                    self.assertTrue((self.site / path[1:].format(citekey=param["example"])).is_file())
                    error = self.resolve(get["responses"]["404"])
                    self.assertEqual(list(error["content"]), ["text/html"])
                else:
                    self.assertNotIn("parameters", get)
                    self.assertTrue((self.site / path[1:]).is_file())
        self.assertEqual(len(ids), len(paths))

    def test_catalog_and_individual_records_match(self):
        schemas = self.spec["components"]["schemas"]
        self.assertEqual(set(schemas["PaperCatalog"]["required"]), set(self.catalog))
        self.assertEqual(self.resolve(schemas["PaperCatalog"]["properties"]["papers"]["items"]), schemas["Paper"])
        self.assertIn("null", schemas["Paper"]["properties"]["doi"]["type"])
        for paper in self.catalog["papers"]:
            key = paper["citekey"]
            with self.subTest(key=key):
                self.assertEqual(set(schemas["Paper"]["required"]), set(paper))
                record = self.site / f"api/v1/papers/{key}.json"
                self.assertEqual(json.loads(record.read_bytes()), paper)
                raw = (self.site / f"papers/{key}.bib").read_text(encoding="utf-8")
                self.assertEqual(raw.strip(), paper["bibtex"].strip())
        topics = json.loads((self.site / "api/v1/topics.json").read_bytes())
        self.assertEqual(set(schemas["TopicCatalog"]["required"]), set(topics))
        for topic in topics["topics"]:
            self.assertEqual(set(schemas["Topic"]["required"]), set(topic))

    def test_repeatable_and_missing_file_does_not_replace_catalog(self):
        original = self.path.read_bytes()
        write_openapi_catalog(self.site, self.base)
        self.assertEqual(self.path.read_bytes(), original)
        key = self.catalog["papers"][0]["citekey"]
        raw = self.site / f"papers/{key}.bib"
        self.addCleanup(raw.write_bytes, raw.read_bytes())
        raw.unlink()
        with self.assertRaisesRegex(ValueError, "Missing files"):
            write_openapi_catalog(self.site, self.base)
        self.assertEqual(self.path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
