"""Check the public MCP interface locally. Install hf_mcp/requirements.txt to run."""

import asyncio
import hashlib
from importlib.util import find_spec
import json
import os
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@unittest.skipUnless(all(find_spec(name) for name in ("gradio", "mcp", "fastapi")),
                     "optional hosted server dependencies")
class HostedMCPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from fastapi.testclient import TestClient

        # Gradio creates extra event loops when constructing Blocks outside
        # a running loop. Use the same startup context as an ASGI import.
        async def load_app():
            from hf_mcp.app import app
            return app

        cls.session = TestClient(asyncio.run(load_app()), base_url="http://127.0.0.1:7860")
        cls.session.__enter__()
        cls.addClassCleanup(cls.session.__exit__, None, None, None)
        cls.headers = {"Accept": "application/json, text/event-stream"}
        cls.original = (ROOT / "CITEME.bib").read_bytes()
        cls.records = json.loads((ROOT / "data/papers.json").read_bytes())["papers"]

    def rpc(self, method, params):
        request = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
        response = self.session.post("/mcp", headers=self.headers, json=request)
        self.assertEqual(response.status_code, 200, response.text[:200])
        self.assertIn("result", response.json())
        return response.json()["result"]

    def call(self, name, **params):
        result = self.rpc("tools/call", {"name": name, "arguments": params})
        self.assertFalse(result.get("isError"), result["content"][0]["text"][:200])
        return result

    def test_head_probes_do_not_open_a_stream(self):
        probe = self.session.head("/mcp")
        self.assertEqual(probe.status_code, 204)
        self.assertEqual(probe.content, b"")
        self.assertIn("POST", probe.headers["allow"])
        self.assertIn("https://yuxuan.world/citation/server.json", probe.headers["link"])
        self.assertEqual(self.session.get("/health").json()["records"], len(self.records))

    def test_versions_and_read_only_tools(self):
        result = self.rpc("initialize", {
            "clientInfo": {"name": "test", "version": "1"},
            "capabilities": {}, "protocolVersion": "2025-11-25",
        })
        manifest = json.loads((ROOT / "server.json").read_bytes())
        self.assertEqual(result["serverInfo"]["version"], manifest["version"])
        tools = {t["name"]: t for t in self.rpc("tools/list", {})["tools"]}
        self.assertEqual(set(tools), {"search", "fetch", "get_bibtex", "get_paper",
                                      "search_papers", "list_topics", "get_corpus_stats"})
        for tool in tools.values():
            self.assertTrue(tool["annotations"]["readOnlyHint"])
            self.assertFalse(tool["annotations"]["destructiveHint"])
            self.assertFalse(tool["annotations"]["openWorldHint"])
        for key in ("search", "fetch"):
            self.assertIn("outputSchema", tools[key])

    def test_compatible_search_and_fetch(self):
        paper = self.records[0]
        search = self.call("search", query=paper["citekey"])
        fetch = self.call("fetch", id=paper["citekey"])
        for result in (search, fetch):
            self.assertEqual(json.loads(result["content"][0]["text"]), result["structuredContent"])
        hit, = search["structuredContent"]["results"]
        self.assertEqual(hit, {"id": paper["citekey"], "title": paper["title"], "url": paper["page_url"]})
        doc = fetch["structuredContent"]
        self.assertEqual(doc["url"], hit["url"])
        self.assertIn(paper["abstract"], doc["text"])
        self.assertIn(paper["bibtex"], doc["text"])
        unknown = self.rpc("tools/call", {"name": "fetch", "arguments": {"id": "unknown-citekey"}})
        self.assertTrue(unknown["isError"])

    def test_known_missing_html_has_pdf_and_abstract(self):
        paper = self.call("get_paper", citekey="wang2026webharbor")["structuredContent"]
        self.assertFalse(paper["html_url"])
        self.assertEqual(paper["abs_url"], "https://arxiv.org/abs/2611.03634")
        self.assertTrue(paper["pdf_url"])
        self.assertIn(paper["bibtex"].encode(), self.original)

    def test_exact_snapshot_and_downloads(self):
        self.assertEqual(self.session.get("/health").json()["sha256"], hashlib.sha256(self.original).hexdigest())
        for name in ("CITEME.bib", "llms.txt", "llms-full.txt"):
            self.assertEqual(self.session.get("/" + name).content, (ROOT / name).read_bytes())
        result = self.call("get_bibtex", citekeys=[p["citekey"] for p in self.records])
        self.assertEqual(result["content"][0]["text"], "\n\n".join(p["bibtex"] for p in self.records))
        bib = self.rpc("resources/read", {"uri": "citation://bib/raw"})
        self.assertEqual(bib["contents"][0]["text"].encode(), self.original)


if __name__ == "__main__":
    unittest.main()
