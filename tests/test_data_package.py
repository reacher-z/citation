"""Exercise Data Package creation against a temporary copy of the real exports."""

import csv
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.data_package import write_data_package


class DataPackageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(ROOT / "exports", self.root / "exports")
        shutil.copyfile(ROOT / "CITEME.bib", self.root / "CITEME.bib")
        self.dataset = json.loads((self.root / "exports/papers.json").read_bytes())
        self.path = self.root / "datapackage.json"
        write_data_package(self.root, self.dataset)
        self.package = json.loads(self.path.read_bytes())

    def test_resources_resolve_and_match_their_digests(self):
        package = self.package
        self.assertEqual(package["$schema"], "https://datapackage.org/profiles/2.0/datapackage.json")
        self.assertEqual(package["id"], self.dataset["site_url"] + "/#dataset")
        self.assertEqual(package["created"], self.dataset["generated_at"])
        self.assertEqual(package["contributors"][0]["title"], self.dataset["author"])
        self.assertEqual(package["licenses"][0]["name"], "CC0-1.0")
        names = [r["name"] for r in package["resources"]]
        self.assertEqual(len(set(names)), len(names))
        self.assertCountEqual(
            [r["path"] for r in package["resources"]],
            ["CITEME.bib"] + ["exports/papers." + ext for ext in
                               ("csv", "jsonl", "json", "csl.json", "ris", "yaml")],
        )
        for item in package["resources"]:
            with self.subTest(name=item["name"]):
                content = (self.root / item["path"]).read_bytes()
                self.assertEqual(item["bytes"], len(content))
                self.assertEqual(item["hash"], "sha256:" + hashlib.sha256(content).hexdigest())
                self.assertEqual((ROOT / item["path"]).read_bytes(), content)
        first = self.path.read_bytes()
        write_data_package(self.root, self.dataset)
        self.assertEqual(self.path.read_bytes(), first)

    def test_table_schema_preserves_identifiers_and_numeric_fields(self):
        table, = [r for r in self.package["resources"] if r.get("type") == "table"]
        schema = table["schema"]
        self.assertEqual(schema["primaryKey"], ["citekey"])
        self.assertEqual(schema["missingValues"], [""])
        fields = {f["name"]: f["type"] for f in schema["fields"]}
        with (self.root / table["path"]).open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(list(fields), reader.fieldnames)
            rows = list(reader)
        self.assertEqual(len(rows), self.dataset["count"])
        self.assertEqual({k for k, t in fields.items() if t == "integer"},
                         {"year", "index", "author_count", "citation_count"})
        for name in ("arxiv_id", "doi", "citekey", "published"):
            self.assertEqual(fields[name], "string")
        for row, source in zip(rows, self.dataset["papers"]):
            for key, kind in fields.items():
                if kind == "integer" and row[key]:
                    self.assertEqual(int(row[key]), source[key])
            for key in ("citekey", "arxiv_id", "doi"):
                self.assertEqual(row[key], source[key])

    def test_invalid_primary_keys_do_not_replace_previous_descriptor(self):
        first = self.path.read_bytes()
        path = self.root / "exports/papers.csv"
        for invalid in ("title\nA\n", "citekey\nx\nx\n", "citekey\nwrong\n"):
            with self.subTest(csv=invalid):
                path.write_text(invalid, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "citekey"):
                    write_data_package(self.root, self.dataset)
                self.assertEqual(self.path.read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
