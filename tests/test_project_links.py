"""Check curated paper links without querying any external services."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import build_all, enrich_metadata


class ProjectLinksTests(unittest.TestCase):
    def test_refresh_keeps_only_reviewed_urls_for_matching_keys(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "raw.json"
            target = Path(td) / "overrides.json"
            source.write_text('{"papers": []}', encoding="utf-8")
            old = {
                "paper": {"code_url": "https://github.com/example/project", "project_url": "", "year": 2024},
                "other": {"project_url": "https://example.org/"},
                "removed": {"code_url": "https://github.com/example/removed"},
            }
            target.write_text(json.dumps(old), encoding="utf-8")
            fresh = {
                "abstract": "", "doi": "", "pdf_url": "", "openalex_id": "", "year": 2026,
                "code_url": "https://github.com/example/detected", "project_url": "https://example.net/",
            }
            result = {k: fresh.copy() for k in ("paper", "other", "new")}
            argv = ["enrich_metadata.py", "--input", str(source), "--output", str(target)]
            with patch.object(sys, "argv", argv), patch.object(
                enrich_metadata, "build_overrides", return_value=result
            ), redirect_stdout(StringIO()):
                self.assertEqual(enrich_metadata.main(), 0)
            refreshed = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(refreshed, {
                "paper": {**fresh, "code_url": old["paper"]["code_url"]},
                "other": {**fresh, "project_url": old["other"]["project_url"]},
                "new": fresh,
            })

    def test_catalog_keeps_each_curated_destination(self):
        overrides, _ = build_all.load_overrides(ROOT / "data" / "enrichment_overrides.json")
        papers = {p["citekey"]: p for p in build_all.build_canonical_dataset(ROOT)["papers"]}
        for key, record in overrides.items():
            for field in ("code_url", "project_url"):
                if record.get(field):
                    with self.subTest(citekey=key, field=field):
                        self.assertEqual(papers[key][field], record[field])
                        self.assertIn(record[field], papers[key]["urls"])


if __name__ == "__main__":
    unittest.main()
