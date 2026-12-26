"""Exercise the release bundle in an isolated directory, without npm or network access."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "LICENSE": "LICENSE",
    "LICENSE-DATA": "LICENSE-DATA",
    "server/package.json": "npm_package/package.json",
    "server/index.mjs": "npm_package/index.mjs",
    "server/mcp.mjs": "npm_package/mcp.mjs",
    "server/data/CITEME.bib": "CITEME.bib",
    "server/data/papers.json": "data/papers.json",
    "server/data/llms-full.txt": "llms-full.txt",
}


class BundleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.checkout = self.work / "source tree"
        self.output = self.work / "yuxuan-citation-hub.mcpb"
        inputs = list(FILES.values()) + ["scripts/build_mcpb.py"]
        inputs += [key.replace("server/", "npm_package/") for key in FILES if key.startswith("server/data/")]
        for source in inputs:
            path = self.checkout / source
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / source, path)

    def build(self, check=True):
        return subprocess.run(
            [sys.executable, str(self.checkout / "scripts/build_mcpb.py"),
             "--output", str(self.output), "--tag", "v1.0.0"],
            cwd=self.work, capture_output=True, text=True, check=check, timeout=30,
        )

    def test_reproducible_archive_and_release_entry(self):
        descriptor = json.loads(self.build().stdout)
        archive = self.output.read_bytes()
        self.assertEqual(descriptor, {
            "registryType": "mcpb",
            "identifier": f"https://github.com/reacher-z/citation/releases/download/v1.0.0/{self.output.name}",
            "fileSha256": hashlib.sha256(archive).hexdigest(),
            "transport": {"type": "stdio"},
        })
        (self.checkout / "npm_package/.env").write_text("DO_NOT_PACKAGE=fixture")
        (self.checkout / "npm_package/mcp.mjs").chmod(0o755)
        self.build()
        self.assertEqual(self.output.read_bytes(), archive)
        with ZipFile(self.output) as bundle:
            self.assertCountEqual(bundle.namelist(), [*FILES, "manifest.json"])
            for name, source in FILES.items():
                self.assertEqual(bundle.read(name), (ROOT / source).read_bytes())
            manifest = json.loads(bundle.read("manifest.json"))
            self.assertEqual(manifest["manifest_version"], "0.3")
            self.assertEqual(manifest["version"], json.loads(bundle.read("server/package.json"))["version"])
            self.assertEqual(manifest["server"]["entry_point"], "server/mcp.mjs")

    def test_reject_stale_corpus(self):
        (self.checkout / "npm_package/data/CITEME.bib").write_bytes(b"stale fixture")
        result = self.build(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Stale npm_package/data/CITEME.bib", result.stderr)
        self.assertFalse(self.output.exists())

    def test_reject_symlinked_input(self):
        script = self.checkout / "npm_package/index.mjs"
        script.unlink()
        try:
            script.symlink_to(ROOT / "npm_package/index.mjs")
        except OSError as exc:
            self.skipTest(f"Symlinks unavailable: {exc}")
        result = self.build(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("without symlinks", result.stderr)
        self.assertFalse(self.output.exists())

    @unittest.skipUnless(shutil.which("node"), "Node.js is required to run the MCP server")
    def test_extracted_server(self):
        self.build()
        install = self.work / "extension with spaces"
        with ZipFile(self.output) as bundle:
            bundle.extractall(install)
        shutil.rmtree(self.checkout)
        manifest = json.loads((install / "manifest.json").read_bytes())
        config = manifest["server"]["mcp_config"]
        self.assertEqual(config["command"], "node")
        args = [arg.replace("${__dirname}", str(install)) for arg in config["args"]]
        requests = [
            {"id": 1, "method": "initialize", "params": {
                "protocolVersion": "2024-11-05", "capabilities": {},
                "clientInfo": {"name": "bundle-test", "version": "1.0.0"},
            }},
            {"method": "notifications/initialized"},
            {"id": 2, "method": "tools/list"},
            {"id": 3, "method": "tools/call", "params": {
                "name": "search_papers", "arguments": {"query": "WebsiteBench", "limit": 1},
            }},
            {"id": 4, "method": "tools/call", "params": {
                "name": "get_bibtex", "arguments": {"citekeys": ["zhang2026websitebench"]},
            }},
            {"id": 5, "method": "resources/read", "params": {"uri": "citation://bib/raw"}},
        ]
        messages = "".join(json.dumps({"jsonrpc": "2.0", **r}) + "\n" for r in requests)
        proc = subprocess.run(
            [config["command"], *args], cwd=self.work, input=messages.encode(),
            capture_output=True, check=True, timeout=30,
        )
        replies = [json.loads(line) for line in proc.stdout.splitlines()]
        self.assertCountEqual([r["id"] for r in replies], [1, 2, 3, 4, 5])
        results = {r["id"]: r["result"] for r in replies}
        self.assertEqual(results[1]["serverInfo"]["version"], manifest["version"])
        self.assertCountEqual([t["name"] for t in results[2]["tools"]],
                              [t["name"] for t in manifest["tools"]])
        hits = json.loads(results[3]["content"][0]["text"])["results"]
        self.assertEqual([h["citekey"] for h in hits], ["zhang2026websitebench"])
        entry = results[4]["content"][0]["text"]
        self.assertIn("{zhang2026websitebench,", entry)
        original = (ROOT / "CITEME.bib").read_bytes()
        self.assertIn(entry.encode(), original)
        self.assertEqual(results[5]["contents"][0]["text"].encode(), original)


if __name__ == "__main__":
    unittest.main()
