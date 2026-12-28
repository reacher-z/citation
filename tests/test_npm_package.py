"""Verify the installed npm tarball, including offline lookup and MCP over stdio."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODERN = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientCapabilities": {},
}


@unittest.skipUnless(shutil.which("node") and shutil.which("npm"), "Needs Node.js and npm")
class NpmPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        work = Path(tmp.name)
        source = work / "package source"
        shutil.copytree(ROOT / "npm_package", source,
                        ignore=shutil.ignore_patterns("node_modules", ".*", "*.tgz"))
        cls.client = work / "isolated client"
        cls.client.mkdir()
        (cls.client / "package.json").write_text('{"private":true}')
        npm = ["npm", "--offline", "--ignore-scripts", "--no-audit", "--no-fund",
               "--cache", str(work / "npm-cache")]
        packed = subprocess.check_output([*npm, "pack", "--json"], cwd=source, timeout=60)
        archive = source / json.loads(packed)[0]["filename"]
        subprocess.run([*npm, "install", "--no-save", str(archive)], cwd=cls.client,
                       capture_output=True, check=True, timeout=60)
        shutil.rmtree(source)
        cls.installed = cls.client / "node_modules/yuxuan-citation-hub"
        cls.package = json.loads((cls.installed / "package.json").read_bytes())
        cls.catalog = json.loads((ROOT / "data/papers.json").read_bytes())

    def test_registry_identity_and_bytes(self):
        registry = json.loads((ROOT / "server.json").read_bytes())
        self.assertEqual(self.package["mcpName"], registry["name"])
        for item in registry.get("packages", []):
            if item["registryType"] == "npm":
                self.assertEqual(item["identifier"], self.package["name"])
                self.assertEqual(item["version"], self.package["version"])
        for file, source in {
            "data/CITEME.bib": "CITEME.bib", "data/llms-full.txt": "llms-full.txt",
            "data/papers.json": "data/papers.json", "LICENSE": "LICENSE", "LICENSE-DATA": "LICENSE-DATA",
        }.items():
            self.assertEqual((self.installed / file).read_bytes(), (ROOT / source).read_bytes(), file)

    def test_esm_search_and_verbatim_bibtex(self):
        script = """
        import assert from 'node:assert/strict';
        import { getPaper, getBibtex, loadBibtex, loadCatalog, searchPapers } from 'yuxuan-citation-hub';
        const { papers, count } = loadCatalog();
        assert.equal(papers.length, count);
        const raw = loadBibtex();
        const keys = (q, opts) => searchPapers(q, opts).map(hit => hit.paper.citekey);
        for (const p of papers) {
          const { citekey, arxiv_id, doi } = p;
          assert.equal(getPaper(citekey).title, p.title);
          assert.equal(keys(citekey)[0], citekey);
          assert.equal(keys(p.title)[0], citekey);
          const ids = [p.abs_url, p.page_url, p.paper_url, p.title_bib, p.related_doi];
          if (doi) ids.push(doi, 'https://doi.org/' + doi.toUpperCase());
          for (const value of [doi, p.related_doi].filter(Boolean)) {
            ids.push('https://doi.org/' + value + '?utm_source=catalog',
                     'https://dx.doi.org/' + value.toUpperCase() + '#section');
          }
          if (arxiv_id) ids.push(arxiv_id, 'arXiv:' + arxiv_id + 'v2', 'https://arxiv.org/pdf/' + arxiv_id + '.pdf');
          for (const id of ids.filter(Boolean)) assert.deepEqual(keys(id), [citekey], id);
          const { bibtex } = getBibtex([citekey]);
          assert.ok(bibtex.startsWith('@') && raw.includes(bibtex));
          assert.equal(bibtex, p.bibtex);
          assert.equal(getBibtex([citekey], { enriched: true }).bibtex, p.bibtex_enriched);
        }
        const p = papers[0];
        assert.deepEqual(keys(p.citekey, { year: p.year, topic: p.topics[0] }), [p.citekey]);
        assert.deepEqual(keys(p.citekey, { year: 1901 }), []);
        assert.deepEqual(keys('https://doi.org/10.0000/unknown'), []);
        assert.deepEqual(keys('https://doi.org/10.0000/unknown?utm_source=WebsiteBench'), []);
        assert.ok(keys('WebsiteBench').includes('zhang2026websitebench'));
        assert.ok(keys('Zhang', { limit: 50 }).includes('zheng2026emoreward'));
        assert.deepEqual(keys('不存在的检索词'), []);
        assert.deepEqual(keys('⚠️'), []);
        assert.equal(keys('', { limit: 2 }).length, 2);
        assert.equal(getPaper('unknown'), null);
        assert.deepEqual(getBibtex([p.citekey, 'unknown']).missing, ['unknown']);
        assert.throws(() => getBibtex(p.citekey), TypeError);
        """
        subprocess.run(["node", "--input-type=module", "-e", script], cwd=self.client,
                       check=True, timeout=60)

    def test_author_search_uses_full_published_names_before_filters(self):
        papers = sorted(self.catalog["papers"], key=lambda p: p["year"], reverse=True)
        cases = [
            ("Julian Zhang", "  JuLIan   ZhAng ", {}),
            ("Yuxuan Zhang", "Yuxuan Zhang", {}),
            ("Julian Zhang", "Julian Zhang", {"year": 2025}),
            ("Julian Zhang", "Julian Zhang", {"topic": "multimodal-video-image"}),
            ("Yuxuan Zhang", "Yuxuan Zhang", {"year": 2026, "topic": "agent-benchmarks"}),
            ("Julian Zhang", "Julian Zhang", {"limit": 1}),
        ]
        replies = self.rpc(*(
            {"id": i, "method": "tools/call", "params": {
                "name": "search_papers", "arguments": {"query": query, "limit": 50, **filters},
            }}
            for i, (_, query, filters) in enumerate(cases)
        ))
        self.assertEqual(len(replies), len(cases))
        for reply, (author, query, filters) in zip(replies, cases):
            hits = json.loads(reply["result"]["content"][0]["text"])["results"]
            expected = [
                p["citekey"] for p in papers if author in p["authors"]
                and ("year" not in filters or p["year"] == filters["year"])
                and ("topic" not in filters or filters["topic"] in p["topics"])
            ]
            self.assertEqual([p["citekey"] for p in hits], expected[:filters.get("limit", 50)], query)

    def rpc(self, *messages):
        lines = [m if isinstance(m, str) else json.dumps({"jsonrpc": "2.0", **m}) for m in messages]
        binary = self.client / "node_modules/.bin/yuxuan-citation-mcp"
        if os.name == "nt":
            binary = binary.with_suffix(".cmd")
        self.assertTrue(binary.is_file(), f"Missing npm command: {binary}")
        reply = subprocess.check_output([str(binary)], input=("\n".join(lines) + "\n").encode(),
                                        cwd=self.client, timeout=30)
        return [json.loads(line) for line in reply.splitlines()]

    def test_legacy_initialize_and_resource_bytes(self):
        resources = {
            "citation://bib/raw": "CITEME.bib", "citation://llms-full": "llms-full.txt",
            "citation://papers/json": "data/papers.json",
        }
        result = self.rpc(
            {"id": 0, "method": "initialize", "params": {"protocolVersion": "2024-11-05"}},
            {"method": "notifications/initialized"},
            {"id": 1, "method": "resources/list"},
            *({"id": uri, "method": "resources/read", "params": {"uri": uri}} for uri in resources),
        )
        self.assertEqual([r["id"] for r in result], [0, 1, *resources])
        self.assertEqual(result[0]["result"]["protocolVersion"], "2024-11-05")
        self.assertCountEqual([r["uri"] for r in result[1]["result"]["resources"]], resources)
        for reply in result[2:]:
            data = reply["result"]["contents"][0]["text"].encode()
            self.assertEqual(data, (ROOT / resources[reply["id"]]).read_bytes())

    def test_modern_discovery_and_tools(self):
        p = self.catalog["papers"][0]
        args = {
            "search_papers": {"query": p["doi"] or p["citekey"]},
            "get_paper": {"citekey": p["citekey"]},
            "get_bibtex": {"citekeys": [p["citekey"]]},
            "list_topics": {}, "get_corpus_stats": {},
        }
        replies = self.rpc(
            {"id": 1, "method": "server/discover", "params": {"_meta": MODERN}},
            {"id": 2, "method": "tools/list", "params": {"_meta": MODERN}},
            *({"id": name, "method": "tools/call", "params": {
                "_meta": MODERN, "name": name, "arguments": values,
            }} for name, values in args.items()),
        )
        for reply in replies:
            self.assertEqual(reply["result"]["resultType"], "complete")
        for reply in replies[:2]:
            self.assertEqual(reply["result"]["cacheScope"], "public")
            self.assertGreater(reply["result"]["ttlMs"], 0)
        self.assertIn("2026-07-28", replies[0]["result"]["supportedVersions"])
        self.assertCountEqual([tool["name"] for tool in replies[1]["result"]["tools"]], args)
        text = {r["id"]: r["result"]["content"][0]["text"] for r in replies[2:]}
        self.assertEqual(json.loads(text["search_papers"])["results"][0]["citekey"], p["citekey"])
        self.assertEqual(json.loads(text["get_paper"]), p)
        self.assertEqual(text["get_bibtex"], p["bibtex"])
        self.assertEqual(json.loads(text["list_topics"]), self.catalog["topics"])
        self.assertEqual(json.loads(text["get_corpus_stats"])["count"], self.catalog["count"])

    def test_data_errors_do_not_terminate_the_server(self):
        replies = self.rpc(
            "{bad",
            {"id": "bad", "method": "tools/call", "params": {"name": "unknown"}},
            {"id": 2, "method": "tools/call", "params": {"name": "get_bibtex", "arguments": {"citekeys": "x"}}},
            {"id": 3, "method": "server/discover", "params": {"_meta": {
                **MODERN, "io.modelcontextprotocol/protocolVersion": "2099-01-01",
            }}},
            {"id": 4, "method": "ping"},
        )
        self.assertEqual([r["id"] for r in replies], [None, "bad", 2, 3, 4])
        self.assertEqual(replies[0]["error"]["code"], -32700)
        self.assertEqual(replies[1]["error"]["code"], -32602)
        self.assertTrue(replies[2]["result"]["isError"])
        self.assertEqual(replies[3]["error"]["code"], -32022)
        self.assertEqual(replies[4]["result"], {})


if __name__ == "__main__":
    unittest.main()
