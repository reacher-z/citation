"""Exercise Gemini CLI's portable MCP launch configuration without Gemini credentials."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class GeminiExtensionTests(unittest.TestCase):
    def test_stdio_from_an_unrelated_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            install = Path(tmp) / "extension with spaces"
            workspace = Path(tmp) / "workspace"
            workspace.mkdir()
            for relative in ("gemini-extension.json", "CITEME.bib", "data/papers.json", "llms-full.txt"):
                (install / relative).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / relative, install / relative)
            shutil.copytree(ROOT / "mcp_server", install / "mcp_server",
                            ignore=shutil.ignore_patterns("__pycache__"))

            manifest = json.loads((install / "gemini-extension.json").read_bytes())
            self.assertEqual(manifest["name"], "yuxuan-citation-hub")
            self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
            self.assertTrue(manifest["description"].strip())
            config = manifest["mcpServers"][manifest["name"]]
            self.assertEqual(config["command"], "python3")
            self.assertIn("${extensionPath}/mcp_server/server.py", config["args"])
            args = [arg.replace("${extensionPath}", str(install)) for arg in config["args"]]
            requests = [
                {"id": 1, "method": "initialize", "params": {
                    "protocolVersion": "2025-11-25", "capabilities": {},
                    "clientInfo": {"name": "gemini-extension-test", "version": "1.0.0"},
                }},
                {"method": "notifications/initialized"},
                {"id": 2, "method": "tools/call", "params": {
                    "name": "get_bibtex", "arguments": {"citekeys": ["zhang2026websitebench"]},
                }},
            ]
            messages = "".join(json.dumps({"jsonrpc": "2.0", **r}) + "\n" for r in requests)
            proc = subprocess.run(
                [config["command"], *args], cwd=workspace, input=messages.encode(),
                env={"HOME": tmp, "PATH": os.environ["PATH"]},
                capture_output=True, check=True, timeout=30,
            )
            init, reply = [json.loads(line)["result"] for line in proc.stdout.splitlines()]
            self.assertEqual(init["serverInfo"]["name"], manifest["name"])
            entry = reply["content"][0]["text"]
            self.assertIn("{zhang2026websitebench,", entry)
            self.assertIn(entry.encode(), (install / "CITEME.bib").read_bytes())


if __name__ == "__main__":
    unittest.main()
