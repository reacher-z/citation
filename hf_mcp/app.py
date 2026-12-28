"""Two read-only interfaces over one bundled bibliography, with no query-time downloads."""
from __future__ import annotations

from contextlib import asynccontextmanager
import hashlib
import html
import json
import os
from pathlib import Path
from typing import Annotated, Any

os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")

import gradio as gr
import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse, Response
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from pydantic import BaseModel, Field

from mcp_server import __version__, load_corpus
from scripts.public_links import live_record

HERE = Path(__file__).resolve().parent
ROOT = HERE if (HERE / "CITEME.bib").is_file() else HERE.parent
BASE = "https://yuxuan.world/citation"
PUBLIC_HOST = "agperry-citation-mcp.hf.space"
ENDPOINT = f"https://{PUBLIC_HOST}/mcp"
DATA = ROOT / "data" / "papers.json"
RECORDS = json.loads(DATA.read_bytes())
PAPERS = {paper["citekey"]: paper for paper in RECORDS["papers"]}
CORPUS = load_corpus(data_path=DATA)
BIB = (ROOT / "CITEME.bib").read_bytes()
if not PAPERS or len(PAPERS) != RECORDS["count"] or len(CORPUS.papers) != len(PAPERS):
    raise ValueError("Inconsistent citation catalog")
if not all(p["bibtex"] and p["bibtex"].encode() in BIB for p in PAPERS.values()):
    raise ValueError("The hosted catalog must contain the original BibTeX entries")

Query = Annotated[str, Field(max_length=512)]
Key = Annotated[str, Field(min_length=1, max_length=128)]
COMMON = {
    "annotations": ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False, idempotentHint=True),
    "meta": {"securitySchemes": [{"type": "noauth"}]},
}
server = FastMCP(
    name="Yuxuan Zhang Citation Hub",
    website_url=BASE + "/",
    stateless_http=True,
    json_response=True,
    max_request_body_size=64 * 1024,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[PUBLIC_HOST, PUBLIC_HOST + ":443", "localhost:*", "127.0.0.1:*", "[::1]:*"],
        allowed_origins=[
            "https://" + PUBLIC_HOST, "https://huggingface.co", "https://yuxuan.world",
            "https://chatgpt.com", "https://claude.ai", "https://vscode.dev",
            "http://localhost:*", "http://127.0.0.1:*", "http://[::1]:*",
        ],
    ),
)


# FastMCP 1.x otherwise reports its own PyPI version as our application version.
server._mcp_server.version = __version__


class Hit(BaseModel):
    id: str
    title: str
    url: str


class Results(BaseModel):
    results: list[Hit]


class Record(Hit):
    text: str
    metadata: dict[str, str]


def record_for(key: str) -> dict[str, Any]:
    paper = CORPUS.get_paper(key)
    if not paper:
        raise ValueError("Unknown citekey. Search the catalog for a matching paper first.")
    return PAPERS[paper.citekey]


@server.tool(**COMMON)
def search(query: Query) -> Results:
    """Search the curated AI bibliography by title, full author name, DOI, arXiv ID, citekey or keywords."""
    return Results(results=[
        Hit(id=p.citekey, title=p.title, url=p.page_url) for p, _ in CORPUS.search(query, limit=50)
    ])


@server.tool(**COMMON)
def fetch(id: Key) -> Record:
    """Read one search result by its citekey, including the full byline, abstract, links and original BibTeX."""
    p = record_for(id)
    text = [
        p["title"], ", ".join(p["authors"]), f"{p['venue']} ({p['year']})",
        p["abstract"], f"Paper: {p['paper_url']}",
    ]
    for k, label in (("doi", "DOI"), ("arxiv_id", "arXiv"), ("project_url", "Project"), ("code_url", "Code")):
        if p[k]:
            text.append(f"{label}: {p[k]}")
    text.extend(["Original BibTeX", p["bibtex"]])
    return Record(
        id=p["citekey"], title=p["title"], url=p["page_url"], text="\n\n".join(text),
        metadata={k: str(p[k]) for k in ("year", "venue", "doi", "arxiv_id", "paper_url") if p[k]},
    )


@server.tool(**COMMON)
def search_papers(
    query: Query,
    topic: Annotated[str, Field(max_length=128)] = "",
    year: Annotated[int, Field(ge=0, le=9999)] = 0,
    limit: Annotated[int, Field(ge=1, le=50)] = 10,
) -> dict[str, Any]:
    """Search with optional topic and year filters. An empty query browses the matching subset."""
    hits = CORPUS.search(query=query, topic=topic, year=year, limit=limit)
    return {"count": len(hits), "results": [
        {"citekey": p.citekey, "title": p.title, "year": p.year, "url": p.page_url,
         "doi": p.doi or None, "arxiv_id": p.arxiv_id or None, "tldr": p.tldr}
        for p, _ in hits
    ]}


@server.tool(**COMMON)
def get_paper(citekey: Key) -> dict[str, Any]:
    """Return the public catalog record, including the separate original and enriched BibTeX fields."""
    return live_record(record_for(citekey))


@server.tool(**COMMON)
def get_bibtex(
    citekeys: Annotated[list[Key], Field(min_length=1, max_length=50)], enriched: bool = False
) -> str:
    """Return original BibTeX for the requested keys. Set enriched to use expanded author and publication fields."""
    keys = [record_for(key)["citekey"] for key in citekeys]
    return CORPUS.get_bibtex(keys, enriched=enriched)[0]


@server.tool(**COMMON)
def list_topics() -> dict[str, Any]:
    """Return the topic slugs, descriptions and matching citation keys."""
    return {"topics": [
        {k: t[k] for k in ("slug", "name", "count", "paper_citekeys", "site_url")}
        for t in RECORDS["topics"]
    ]}


@server.tool(**COMMON)
def get_corpus_stats() -> dict[str, Any]:
    """Return the catalog date, coverage counts and the original bibliography digest."""
    return {**RECORDS["stats"], "generated_at": RECORDS["generated_at"],
            "sha256": hashlib.sha256(BIB).hexdigest(), "catalog": BASE + "/"}


@server.resource("citation://bib/raw", mime_type="application/x-bibtex")
def raw_bibliography() -> str:
    """Read the exact canonical bibliography."""
    return BIB.decode("utf-8")


@server.resource("citation://llms-full", mime_type="text/markdown")
def full_catalog() -> str:
    """Read the annotated bibliography in one response."""
    return (ROOT / "llms-full.txt").read_text(encoding="utf-8")


@server.resource("citation://papers/json", mime_type="application/json")
def paper_metadata() -> str:
    """Read all catalog records and topic information."""
    return DATA.read_text(encoding="utf-8")


def find_papers(query: str) -> str:
    """Search for AI papers and return citekeys, years, descriptions and links.

    Args:
        query: A paper title, DOI, arXiv ID, author name or research topic.
    """
    if len(query) > 512:
        return "Enter up to 512 characters."
    hits = search(query).results
    if not hits:
        return "No results. Try a shorter keyword, an author’s full name or a DOI."
    lines = [f"**{len(hits)} matching {'paper' if len(hits) == 1 else 'papers'}**"]
    for hit in hits:
        paper = PAPERS[hit.id]
        lines.append(
            f"### [{html.escape(hit.title)}]({hit.url})\n\n"
            f"`{hit.id}` · {paper['year']} · [BibTeX]({BASE}/papers/{hit.id}.bib) · "
            f"[JSON]({BASE}/api/v1/papers/{hit.id}.json)\n\n{html.escape(paper['tldr'])}"
        )
    return "\n\n".join(lines)


def original_bibtex(citekey: str) -> str:
    """Look up an original BibTeX entry by the citation key returned by search.

    Args:
        citekey: One exact paper identifier, for example zhang2026websitebench.
    """
    paper = CORPUS.get_paper(citekey) if len(citekey) <= 128 else None
    return paper.bibtex if paper else "No such key. Copy a citekey from the search results."


@asynccontextmanager
async def lifespan(_app: FastAPI):
    async with server.session_manager.run():
        yield


app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)


@app.head("/mcp")
def mcp_headers():
    """Let link checkers probe the loaded catalog without opening an event stream."""
    return Response(
        status_code=204,
        headers={
            "Allow": "GET, HEAD, POST, DELETE",
            "Cache-Control": "no-store",
            "Link": f'<{BASE}/server.json>; rel="describedby"; type="application/json"',
        },
    )


# Keep /mcp ahead of the Gradio mount so a connection never requires a redirect.
app.router.routes.extend(server.streamable_http_app().routes)


@app.get("/health")
def health():
    return {"status": "ok", "version": __version__, "records": len(PAPERS),
            "sha256": hashlib.sha256(BIB).hexdigest()}


@app.get("/CITEME.bib")
def bibliography():
    return FileResponse(ROOT / "CITEME.bib", media_type="application/x-bibtex")


@app.get("/llms.txt")
def index():
    return FileResponse(ROOT / "llms.txt", media_type="text/plain")


@app.get("/llms-full.txt")
def catalog():
    return FileResponse(ROOT / "llms-full.txt", media_type="text/plain")


with gr.Blocks(title="AI paper search and BibTeX", analytics_enabled=False) as demo:
    gr.Markdown(
        f"# AI paper search and BibTeX\n\n"
        f"Search {len(PAPERS)} papers curated by [Yuxuan Zhang](https://yuxuan.world). "
        f"[Browse topics]({BASE}/topics/) · [Download CITEME.bib]({BASE}/CITEME.bib) · "
        "[Get the dataset](https://huggingface.co/datasets/AgPerry/agentic-ai-citations)"
    )
    with gr.Row():
        with gr.Column(scale=3):
            with gr.Row(equal_height=True):
                query_input = gr.Textbox(label="Title, author, topic or identifier", placeholder="Try WebsiteBench or GUI agents", scale=4)
                find = gr.Button("Search", variant="primary", scale=1)
            matches = gr.Markdown(value=find_papers("WebsiteBench"), label="Matches")
            gr.on([query_input.submit, find.click], find_papers, query_input, matches,
                  api_name="find_papers", queue=False)
        with gr.Column(scale=2):
            key_input = gr.Textbox(label="Citekey", value="zhang2026websitebench")
            lookup = gr.Button("Get original BibTeX")
            entry = gr.Code(label="CITEME.bib", interactive=False,
                            value=original_bibtex("zhang2026websitebench"), lines=12)
            gr.on([key_input.submit, lookup.click], original_bibtex, key_input, entry,
                  api_name="original_bibtex", queue=False)
            gr.Markdown(
                f"### Connect an agent\n\nStreamable HTTP · No API key\n\n`{ENDPOINT}`\n\n"
                f"[Use offline packages](https://github.com/reacher-z/citation/releases/latest) "
                "for private queries."
            )

app = gr.mount_gradio_app(
    app, demo, path="/", mcp_server=True, show_error=False,
    max_file_size="1mb", enable_monitoring=False, ssr_mode=False,
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0" if os.getenv("SPACE_ID") else "127.0.0.1", port=int(os.environ.get("PORT", "7860")), access_log=False)
