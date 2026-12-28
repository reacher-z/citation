"""Test the downloadable RO-Crate from a temporary copy of the public data."""

import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.data_package import write_data_package
from scripts.research_archive import build_research_archive


class ResearchArchiveTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(ROOT / "exports", self.root / "exports")
        for name in ("CITATION.cff", "LICENSE-DATA", "CITEME.bib"):
            shutil.copyfile(ROOT / name, self.root / name)
        self.catalog = json.loads((self.root / "exports/papers.json").read_bytes())
        write_data_package(self.root, self.catalog)
        self.path = self.root / "datapackage.json"
        self.package = json.loads(self.path.read_bytes())

    def test_portable_archive_and_readme_import(self):
        data = build_research_archive(self.root)
        # No checkout README, hidden files or unrelated exports should leak in.
        for name in ("README.md", ".env", "exports/private.csv"):
            (self.root / name).write_bytes(b"unrelated")
        (self.root / "CITEME.bib").touch()
        self.assertEqual(data, build_research_archive(self.root))
        originals = {"CITEME.bib", "CITATION.cff", "LICENSE-DATA", "datapackage.json"}
        originals.update("exports/papers." + ext for ext in
                         ("csv", "json", "jsonl", "csl.json", "yaml", "ris"))
        extracted = self.root / "extracted"
        with ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(archive.namelist(),
                             sorted(originals | {"README.md", "ro-crate-metadata.json"}))
            self.assertIsNone(archive.testzip())
            for name in originals:
                self.assertEqual(archive.read(name), (self.root / name).read_bytes())
            for entry in archive.infolist():
                self.assertEqual(entry.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(entry.external_attr >> 16, 0o100644)
            archive.extractall(extracted)
        readme = (extracted / "README.md").read_text(encoding="utf-8")
        example = readme.split("```python\n")[1].split("```")[0]
        result = subprocess.run([sys.executable, "-I", "-c", example], cwd=extracted,
                                capture_output=True, text=True, check=True)
        self.assertEqual(int(result.stdout), self.catalog["count"])

    def test_crate_graph_describes_each_payload_once(self):
        with ZipFile(io.BytesIO(build_research_archive(self.root))) as archive:
            meta = json.loads(archive.read("ro-crate-metadata.json"))
            version = "https://w3id.org/ro/crate/1.2"
            self.assertEqual(meta["@context"], version + "/context")
            graph = {entity["@id"]: entity for entity in meta["@graph"]}
            self.assertEqual(len(graph), len(meta["@graph"]))
            descriptor = graph["ro-crate-metadata.json"]
            self.assertEqual(descriptor["@type"], "CreativeWork")
            self.assertEqual(descriptor["conformsTo"], {"@id": version})
            self.assertEqual(descriptor["about"], {"@id": "./"})
            dataset = graph["./"]
            self.assertEqual(dataset["@type"], "Dataset")
            self.assertEqual(dataset["name"], self.package["title"])
            self.assertEqual(dataset["description"], self.package["description"])
            self.assertEqual(dataset["datePublished"], self.catalog["generated_at"][:10])
            self.assertEqual(graph[dataset["creator"]["@id"]]["name"], self.catalog["author"])
            self.assertEqual(graph[dataset["license"]["@id"]]["name"], "CC0-1.0")
            payload = set(archive.namelist()) - {"ro-crate-metadata.json"}
            self.assertCountEqual([ref["@id"] for ref in dataset["hasPart"]], payload)
            self.assertEqual({k for k, v in graph.items() if v["@type"] == "File"}, payload)
            for name in payload:
                content = archive.read(name)
                self.assertEqual(int(graph[name]["contentSize"]), len(content))
                self.assertEqual(graph[name]["sha256"], hashlib.sha256(content).hexdigest())
            profile = graph["datapackage.json"]["conformsTo"]["@id"]
            self.assertEqual(profile, self.package["$schema"])
            self.assertEqual(graph[profile]["@type"], "Profile")
            for item in self.package["resources"]:
                entity = graph[item["path"]]
                self.assertEqual(entity["encodingFormat"], item["mediatype"])
                self.assertEqual("sha256:" + entity["sha256"], item["hash"])

    def test_reject_unlisted_missing_or_duplicate_resources(self):
        original = self.package["resources"]
        cases = [original[:-1], original + [original[0]], [original[1], *original[1:]]]
        for name in ("../secret", "/private/key", ".env", "file:///secret", "exports/private.csv"):
            cases.append([dict(original[0], path=name), *original[1:]])
        for resources in cases:
            with self.subTest(resources=[r["path"] for r in resources]):
                self.path.write_text(json.dumps(dict(self.package, resources=resources)))
                with self.assertRaisesRegex(ValueError, "public export list"):
                    build_research_archive(self.root)

    def test_reject_symlinks_including_parent_directories(self):
        for name in ("CITATION.cff", "exports/papers.json", "exports", "datapackage.json"):
            with self.subTest(name=name):
                original = self.root / name
                moved = original.rename(self.root / "other")
                original.symlink_to(moved, target_is_directory=moved.is_dir())
                with self.assertRaisesRegex(ValueError, "symlink"):
                    build_research_archive(self.root)
                original.unlink()
                moved.rename(original)

    def test_reject_stale_resource_length_or_hash(self):
        item = self.package["resources"][0]
        for key, value in (("bytes", item["bytes"] + 1), ("hash", "sha256:" + "0" * 64)):
            with self.subTest(field=key):
                descriptor = json.loads(self.path.read_bytes())
                descriptor["resources"][0] = dict(item, **{key: value})
                self.path.write_text(json.dumps(descriptor))
                with self.assertRaisesRegex(ValueError, "Stale Data Package"):
                    build_research_archive(self.root)

    def test_reject_changed_contents_even_if_size_matches(self):
        path = self.root / "CITEME.bib"
        data = path.read_bytes()
        path.write_bytes(bytes([data[0] ^ 1]) + data[1:])
        with self.assertRaisesRegex(ValueError, "Stale Data Package resource: CITEME.bib"):
            build_research_archive(self.root)


if __name__ == "__main__":
    unittest.main()
