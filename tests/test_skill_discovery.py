"""Check the site-scoped discovery index without installing a skill or using the network."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.skill_discovery import write_skill_discovery


class SkillDiscoveryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / "public"
        self.index = self.output / ".well-known/agent-skills/index.json"
        self.artifact = self.index.parent / "yuxuan-citations/SKILL.md"
        self.source = self.root / "skills/yuxuan-citations/SKILL.md"
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes((ROOT / "skills/yuxuan-citations/SKILL.md").read_bytes())

    def test_site_prefix_and_original_skill(self):
        original = self.source.read_bytes()
        for base in ("https://yuxuan.world/citation/", "https://example.org/a/b", "https://example.org"):
            with self.subTest(base=base):
                write_skill_discovery(self.root, self.output, base)
                index = json.loads(self.index.read_bytes())
                self.assertEqual(index["$schema"], "https://schemas.agentskills.io/discovery/0.2.0/schema.json")
                entry, = index["skills"]
                self.assertEqual(entry["name"], "yuxuan-citations")
                self.assertIn("description: " + entry["description"], original.decode().splitlines())
                self.assertEqual(entry["type"], "skill-md")
                self.assertEqual(entry["url"], base.rstrip("/") + "/.well-known/agent-skills/yuxuan-citations/SKILL.md")
                self.assertEqual(self.artifact.read_bytes(), original)
                self.assertEqual(entry["digest"], "sha256:" + hashlib.sha256(original).hexdigest())
                before = self.index.read_bytes()
                write_skill_discovery(self.root, self.output, base.rstrip("/"))
                self.assertEqual(before, self.index.read_bytes())

    def test_regeneration_preserves_exact_bytes_and_refreshes_metadata(self):
        base = "https://example.org/citation"
        write_skill_discovery(self.root, self.output, base)
        updated = "---\r\nname: yuxuan-citations\r\ndescription: 核实引文\r\n---\r\nRead the catalog.\r\n".encode()
        self.source.write_bytes(updated)
        write_skill_discovery(self.root, self.output, base)
        entry, = json.loads(self.index.read_bytes())["skills"]
        self.assertEqual(entry["description"], "核实引文")
        self.assertEqual(self.artifact.read_bytes(), updated)
        self.assertEqual(entry["digest"], "sha256:" + hashlib.sha256(updated).hexdigest())

    def test_bad_front_matter_does_not_replace_published_skill(self):
        base = "https://example.org/citation"
        write_skill_discovery(self.root, self.output, base)
        before = (self.index.read_bytes(), self.artifact.read_bytes())
        for invalid in (
            "Missing header",
            "---\nname: ../other\ndescription: Test\n---\nBody",
            "---\nname: yuxuan-citations\n---\nBody",
            "---\nname: yuxuan-citations\ndescription: First\ndescription: Second\n---\nBody",
            "---\nname: yuxuan-citations\ndescription: Test\n---\n",
        ):
            with self.subTest(invalid=invalid):
                self.source.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    write_skill_discovery(self.root, self.output, base)
                self.assertEqual((self.index.read_bytes(), self.artifact.read_bytes()), before)


if __name__ == "__main__":
    unittest.main()
