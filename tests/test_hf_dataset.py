"""Check the Hugging Face export offline, with all output confined to temp dirs."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "hf_dataset" / "prepare_hf_dataset.py"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from hf_dataset import prepare_hf_dataset as hf


class HuggingFaceTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.output = self.work / "output data"

    def export(self, *args):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--output-dir", str(self.output), *args],
            cwd=self.work, check=True, capture_output=True, text=True, timeout=120,
        )

    def read_jsonl(self):
        content = (self.output / "train.jsonl").read_text(encoding="utf-8")
        return [json.loads(line) for line in content.splitlines()]

    def test_jsonl_matches_catalog_and_canonical_entries(self):
        completed = self.export("--no-parquet")
        self.assertNotIn("hf upload", completed.stdout)
        self.assertIn("--require-parquet", completed.stderr)
        records = self.read_jsonl()
        catalog = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
        bibtex = (ROOT / "CITEME.bib").read_text(encoding="utf-8")
        self.assertEqual(len(records), catalog["count"])
        self.assertEqual(len(records), len({row["citekey"] for row in records}))
        for row, source in zip(records, catalog["papers"]):
            key = source["citekey"]
            with self.subTest(citekey=key):
                self.assertEqual(len(row), 20)
                markdown = row.pop("full_text_markdown")
                self.assertEqual(row, {field: source[field] for field in row})
                self.assertIn(row["bibtex"], bibtex)
                self.assertIn(row["bibtex"], markdown)
                self.assertIn(source["page_url"], markdown)
                self.assertIn(f"https://yuxuan.world/citation/papers/{key}.bib", markdown)
                self.assertNotIn("reacher-z.github.io", markdown)
                self.assertNotIn("[arXiv Abstract]", markdown)
                self.assertIn(", ".join(source["authors"]), markdown)
                if not source["primary_category"]:
                    self.assertNotIn("**Primary category**", markdown)

    def test_fallback_uses_catalog_enrichment(self):
        self.export("--input", str(ROOT / "data/raw_metadata.json"), "--no-parquet")
        fallback = self.read_jsonl()
        self.export("--no-parquet")
        self.assertEqual(self.read_jsonl(), fallback)

    def test_invalid_catalog_rejected_before_replacing_existing_data(self):
        folder = self.work / "data"
        folder.mkdir()
        self.output.mkdir()
        old = self.output / "train.jsonl"
        old.write_text("previous export")
        shutil.copyfile(ROOT / "CITEME.bib", self.work / "CITEME.bib")
        src = folder / "papers.json"
        rows = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
        for modified, error in [
            (rows + [rows[0]], "duplicate citekey"),
            (rows[1:], "differs from CITEME.bib"),
            ([dict(rows[0], bibtex=rows[1]["bibtex"]), *rows[1:]], "differs from CITEME.bib"),
            ([dict(rows[0], authors=[]), *rows[1:]], "Incomplete citation"),
        ]:
            with self.subTest(error=error):
                src.write_text(json.dumps(modified), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, error):
                    hf.main(["--input", str(src), "--output-dir", str(self.output)])
                self.assertEqual(old.read_text(), "previous export")

    def test_missing_pyarrow_does_not_advertise_stale_parquet(self):
        self.output.mkdir()
        existing = self.output / "train.parquet"
        existing.write_bytes(b"old")
        completed = self.export("--no-parquet")
        self.assertIn("not refreshed", completed.stderr)
        self.assertNotIn("hf upload", completed.stdout)
        self.assertEqual(existing.read_bytes(), b"old")
        jsonl = self.output / "train.jsonl"
        jsonl.write_text("previous export")
        with mock.patch.dict(sys.modules, {"pyarrow": None}), contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as exc:
                hf.main(["--output-dir", str(self.output), "--require-parquet"])
        self.assertEqual(exc.exception.code, 2)
        self.assertEqual(jsonl.read_text(), "previous export")
        self.assertEqual(existing.read_bytes(), b"old")

    @unittest.skipUnless(importlib.util.find_spec("pyarrow"), "PyArrow is optional")
    def test_parquet_matches_jsonl(self):
        import pyarrow.parquet as pq

        completed = self.export("--require-parquet")
        table = pq.ParquetFile(self.output / "train.parquet").read()
        self.assertEqual(self.read_jsonl(), table.to_pylist())
        card = (ROOT / "hf_dataset/README.md").read_text(encoding="utf-8")
        self.assertIn("path: data/train.parquet", card.split("---", 2)[1])
        self.assertEqual(str(table.schema.field("published").type), "string")
        command = shlex.split(completed.stdout.splitlines()[-1])
        self.assertEqual(command[:5], ["hf", "upload", "AgPerry/agentic-ai-citations",
                                       str(self.output.resolve()), "data"])
        self.assertEqual(command[-4:], ["--include", "train.jsonl", "--include", "train.parquet"])


if __name__ == "__main__":
    unittest.main()
