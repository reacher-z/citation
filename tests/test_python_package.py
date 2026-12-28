"""Install both Python artifacts and exercise the commands from an unrelated directory."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]
FILES = ("CITEME.bib", "data/papers.json", "llms-full.txt")
META = {
    "io.modelcontextprotocol/protocolVersion": "2026-07-28",
    "io.modelcontextprotocol/clientCapabilities": {},
}


def rpc(method, **params):
    return {"jsonrpc": "2.0", "id": method, "method": method, "params": params}


class OfflinePackageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.work = Path(directory.name)
        cls.files = {name: (ROOT / name).read_bytes() for name in FILES}
        cls.records = json.loads(cls.files["data/papers.json"])["papers"]

        # MCP clients often launch in another project's checkout.
        for name in FILES:
            path = cls.work / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("unrelated project", encoding="utf-8")
        (cls.work / "sitecustomize.py").write_text(
            "import sys\n"
            "def offline(event, args):\n"
            "    if event in ('socket.connect', 'socket.getaddrinfo'):\n"
            "        raise AssertionError('unexpected network access')\n"
            "sys.addaudithook(offline)\n",
            encoding="utf-8",
        )

    def offline(self, *command, messages=()):
        env = dict(os.environ, HOME=str(self.work), PYTHONPATH=str(self.work), PYTHONUTF8="1")
        env.pop("YUXUAN_CITATION_DATA", None)
        return subprocess.check_output(
            command, cwd=self.work, env=env, timeout=60,
            input=b"".join(json.dumps(req).encode() + b"\n" for req in messages),
        )

    def test_source_launch_and_override(self):
        server = ROOT / "mcp_server/server.py"
        cli = ROOT / "mcp_server/cli.py"
        result = self.offline(sys.executable, server, messages=[rpc("server/discover", _meta=META)])
        self.assertIn("2026-07-28", json.loads(result)["result"]["supportedVersions"])
        record = self.records[0]
        source = self.work / "single.json"
        source.write_text(json.dumps([record]), encoding="utf-8")
        bib = self.offline(sys.executable, cli, "--data-path", source, "export", "--format", "bib")
        self.assertEqual(bib.decode().strip(), record["bibtex"])

    def test_stdio_versions(self):
        responses = self.offline(sys.executable, ROOT / "mcp_server/server.py", messages=[
            rpc("initialize", protocolVersion="2025-03-26"),
            [rpc("ping"), {"jsonrpc": "2.0", "method": "notifications/initialized"}],
            rpc("server/discover"),
            rpc("tools/call", _meta=META, name="search_papers", arguments={"query": "x", "limit": 0}),
        ])
        init, batch, missing_meta, invalid_limit = map(json.loads, responses.splitlines())
        self.assertEqual(init["result"]["protocolVersion"], "2025-03-26")
        self.assertEqual(batch, [{"jsonrpc": "2.0", "id": "ping", "result": {}}])
        self.assertEqual(missing_meta["error"]["code"], -32602)
        self.assertTrue(invalid_limit["result"]["isError"])

    def test_byline_and_doi_search(self):
        def byline(name):
            return [p["citekey"] for p in self.records if name in p["authors"]]

        # A surname-only keyword hit must not conflate distinct bylines.
        yuxuan = byline("Yuxuan Zhang")
        julian = byline("Julian Zhang")
        self.assertEqual(set(julian), {"zheng2026emoreward", "du2026rsi"})
        self.assertTrue(set(yuxuan).isdisjoint(julian))
        cases = [
            ({"query": " Yuxuan   ZHANG "}, yuxuan),
            ({"query": "julian zhang"}, julian),
            ({"query": "Yinda Chen"}, byline("Yinda Chen")),
            ({"query": "Julian Zhang", "limit": 1}, julian[:1]),
            ({"query": "Julian Zhang", "topic": "multimodal"}, ["zheng2026emoreward"]),
            ({"query": "Julian Zhang", "year": 2025}, []),
            ({"query": "https://doi.org/10.52202/087202-0626?utm_source=ref#p1"}, ["zhangrewardharness"]),
            ({"query": "http://dx.doi.org/10.18653/2026.EMNLP-DEMOS.82#p2"}, ["song2026dr"]),
            ({"query": "https://doi.org/10.52202/nonexistent?query=Zhang"}, []),
        ]
        requests = [
            rpc("tools/call", _meta=META, name="search_papers", arguments={"limit": 50, **args})
            for args, _ in cases
        ]
        replies = self.offline(sys.executable, ROOT / "mcp_server/server.py", messages=requests).splitlines()
        self.assertEqual(len(replies), len(cases))
        for (args, expected), reply in zip(cases, replies):
            with self.subTest(args=args):
                data = json.loads(json.loads(reply)["result"]["content"][0]["text"])
                self.assertEqual([p["citekey"] for p in data["results"]], expected)
        keyword = self.offline(sys.executable, ROOT / "mcp_server/cli.py", "search", "agent harness", "--json")
        self.assertGreater(json.loads(keyword)["count"], 0)

    def test_abstract_hosts_in_text(self):
        cli = ROOT / "mcp_server/cli.py"
        subset = self.work / "abstract-hosts.json"
        labels = {"zhangrewardharness": "OpenReview", "guan2025retri3d": "Proceedings",
                  "zhang2026rewardharness": "arXiv"}
        records = [p for p in self.records if p["citekey"] in labels]
        self.assertEqual(len(records), len(labels))
        subset.write_text(json.dumps(records), encoding="utf-8")
        command = (sys.executable, cli, "--data-path", subset)
        digest = self.offline(*command, "export", "--format", "md").decode()
        search = self.offline(*command, "search", "").decode()
        for paper in records:
            key, url = paper["citekey"], paper["abs_url"]
            with self.subTest(key=key):
                show = self.offline(*command, "show", key).decode()
                self.assertIn(f"{labels[key]}: {url}", show)
                self.assertIn(f"{labels[key]}: {url}", search)
                self.assertIn(f"**{labels[key]}**: {url}", digest)

    @unittest.skipUnless(shutil.which("uv"), "requires uv to build the distributions")
    def test_distributions(self):
        dist = self.work / "dist"
        subprocess.run(
            ["uv", "build", "--python", sys.executable, "--out-dir", dist],
            cwd=ROOT, check=True, timeout=300,
        )
        wheel, = dist.glob("*.whl")
        sdist, = dist.glob("*.tar.gz")
        with zipfile.ZipFile(wheel) as archive:
            metadata, = (p for p in archive.namelist() if p.endswith(".dist-info/METADATA"))
            marker = "mcp-name: " + json.loads((ROOT / "server.json").read_bytes())["name"]
            self.assertIn(marker.encode(), archive.read(metadata))
            for name, data in self.files.items():
                self.assertEqual(archive.read(f"mcp_server/{name}"), data)
        with tarfile.open(sdist) as archive:
            for name, data in self.files.items():
                self.assertEqual(archive.extractfile(f"{sdist.name[:-7]}/{name}").read(), data)

        for artifact in (wheel, sdist):
            with self.subTest(artifact=artifact.name):
                env = self.work / ("venv" + artifact.suffix)
                bins = env / ("Scripts" if os.name == "nt" else "bin")
                subprocess.run(["uv", "venv", "--python", sys.executable, env], check=True, cwd=self.work)
                subprocess.run(
                    ["uv", "pip", "install", "--no-deps", "--python", bins / "python", artifact],
                    check=True, cwd=self.work, timeout=300,
                )
                self.check_install(bins)

    def check_install(self, bins):
        cli = bins / "yuxuan-cite"
        stats = json.loads(self.offline(cli, "stats", "--json"))
        self.assertEqual(stats["total_papers"], len(self.records))
        self.assertIn("mcp_server", Path(stats["source"].removeprefix("local:")).parts)
        output = self.work / "export.bib"
        self.offline(cli, "export", "--format", "bib", "--output", output)
        self.assertEqual(output.read_bytes(), self.files["CITEME.bib"])

        legacy = self.offline(bins / "yuxuan-cite-mcp", messages=[
            rpc("initialize", protocolVersion="2024-11-05", capabilities={}),
            rpc("resources/read", uri="citation://bib/raw"),
        ])
        init, bib = map(json.loads, legacy.splitlines())
        self.assertEqual(init["result"]["protocolVersion"], "2024-11-05")
        self.assertEqual(bib["result"]["contents"][0]["text"].encode(), self.files["CITEME.bib"])

        keys = [paper["citekey"] for paper in self.records]
        modern = self.offline(bins / "yuxuan-citation-hub", messages=[
            rpc("server/discover", _meta=META),
            rpc("tools/call", _meta=META, name="get_bibtex", arguments={"citekeys": keys}),
            rpc("resources/read", _meta=META, uri="citation://llms-full"),
            rpc("tools/list", _meta={"io.modelcontextprotocol/protocolVersion": "2099-01-01",
                                     "io.modelcontextprotocol/clientCapabilities": {}}),
        ])
        discover, bib, digest, unsupported = map(json.loads, modern.splitlines())
        self.assertEqual(discover["result"]["resultType"], "complete")
        entries = bib["result"]["content"][0]["text"]
        self.assertEqual(entries, "\n\n".join(p["bibtex"] for p in self.records))
        for paper in self.records:
            self.assertIn(paper["bibtex"].encode(), self.files["CITEME.bib"])
        self.assertEqual(digest["result"]["contents"][0]["text"].encode(), self.files["llms-full.txt"])
        self.assertEqual(unsupported["error"]["code"], -32022)


if __name__ == "__main__":
    unittest.main()
