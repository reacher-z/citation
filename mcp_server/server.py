"""Spec-compliant Model Context Protocol (MCP) JSON-RPC 2.0 server over stdio.

Zero external runtime dependencies (Python 3.9+ standard library only).
Supports both standard MCP newline-delimited JSON-RPC framing and
``Content-Length`` header framing cleanly over stdin/stdout.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, BinaryIO, Optional

from . import SERVER_NAME, __version__
from .data_loader import CitationCorpus, load_corpus

PROTOCOL_VERSION = "2024-11-05"

SERVER_INSTRUCTIONS = (
    "Use this server to search, verify, and retrieve canonical BibTeX citations "
    "from Yuxuan Zhang's AI research corpus (reacher-z/citation). Always look up "
    "exact citekeys with search_papers or get_paper before citing in academic writing."
)

TOOLS_SCHEMA: list[dict[str, Any]] = [
    {
        "name": "search_papers",
        "description": (
            "Search Yuxuan Zhang's research corpus using BM25 token-weighted ranking "
            "across title, abstract, authors, venue, topics, keywords, and citekey. "
            "Optionally filter by topic substring and/or publication year."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": (
                        "Search query (keywords, paper name, arXiv ID, author, or citekey). "
                        "Pass an empty string '' to browse filtered by topic or year."
                    ),
                },
                "topic": {
                    "type": "string",
                    "description": "Optional topic or category filter (case-insensitive substring).",
                    "default": "",
                },
                "year": {
                    "type": "integer",
                    "description": "Optional publication year filter (0 for all years).",
                    "default": 0,
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of papers to return (default: 10, max: 50).",
                    "default": 10,
                    "minimum": 1,
                    "maximum": 50,
                },
            },
            "required": ["query"],
            "additionalProperties": False,
        },
    },
    {
        "name": "get_paper",
        "description": (
            "Retrieve complete structured metadata, abstract, URLs, topics, and both "
            "raw and enriched BibTeX for a single paper by its exact citekey."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "citekey": {
                    "type": "string",
                    "description": "Exact BibTeX citekey (e.g., 'zhang2026websitebench').",
                },
            },
            "required": ["citekey"],
            "additionalProperties": False,
        },
    },
    {
        "name": "get_bibtex",
        "description": (
            "Retrieve canonical BibTeX entries for one or more citekeys, ready to paste "
            "into a .bib file. Set enriched=true to include arXiv eprint, primaryClass, "
            "URL, DOI, and project link fields."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "citekeys": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of BibTeX citekeys to retrieve.",
                    "minItems": 1,
                },
                "enriched": {
                    "type": "boolean",
                    "description": "Include enriched URL, eprint, archivePrefix, and project note fields.",
                    "default": False,
                },
            },
            "required": ["citekeys"],
            "additionalProperties": False,
        },
    },
    {
        "name": "list_topics",
        "description": (
            "List all research topics in the citation corpus along with paper counts "
            "and representative citekeys."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
    {
        "name": "get_corpus_stats",
        "description": (
            "Get aggregate statistics for the citation corpus: total papers, counts by "
            "year/topic/venue/category, first-author papers, and latest publications."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
]

RESOURCES_LIST: list[dict[str, Any]] = [
    {
        "uri": "citation://bib/raw",
        "name": "Raw BibTeX (CITEME.bib)",
        "description": "Canonical BibTeX file containing all papers in reacher-z/citation.",
        "mimeType": "application/x-bibtex",
    },
    {
        "uri": "citation://llms-full",
        "name": "LLM-Friendly Full Corpus Catalog (llms-full.txt)",
        "description": "Complete Markdown reference of all papers, abstracts, links, and BibTeX.",
        "mimeType": "text/markdown",
    },
    {
        "uri": "citation://papers/json",
        "name": "Structured Paper Corpus JSON",
        "description": "Full machine-readable JSON catalog with normalized metadata and BibTeX.",
        "mimeType": "application/json",
    },
]


def _jsonrpc_result(req_id: Any, result: Any) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(
    req_id: Any,
    code: int,
    message: str,
    data: Any = None,
) -> dict[str, Any]:
    err: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    return {"jsonrpc": "2.0", "id": req_id, "error": err}


def _tool_text_result(text: str, is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": text}],
        "isError": is_error,
    }


class CitationMCPServer:
    """MCP JSON-RPC 2.0 protocol handler backed by a ``CitationCorpus``."""

    def __init__(self, corpus: CitationCorpus) -> None:
        self.corpus = corpus

    def handle_message(self, message: Any) -> Optional[dict[str, Any]]:
        """Process one parsed JSON-RPC 2.0 message and return a response or None."""
        if not isinstance(message, dict):
            return _jsonrpc_error(None, -32600, "Invalid Request: expected JSON object")

        method = message.get("method")
        has_id = "id" in message
        req_id = message.get("id")

        if not isinstance(method, str) or not method:
            if not has_id:
                return None
            return _jsonrpc_error(req_id, -32600, "Invalid Request: missing method")

        # Notifications do not have an "id" and must never receive a response.
        if not has_id or method.startswith("notifications/"):
            return None

        params = message.get("params")
        if params is None:
            params = {}
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid params: expected JSON object")

        try:
            if method == "initialize":
                return _jsonrpc_result(
                    req_id,
                    {
                        "protocolVersion": PROTOCOL_VERSION,
                        "capabilities": {
                            "tools": {},
                            "resources": {},
                        },
                        "serverInfo": {
                            "name": SERVER_NAME,
                            "version": __version__,
                        },
                        "instructions": SERVER_INSTRUCTIONS,
                    },
                )

            if method == "ping":
                return _jsonrpc_result(req_id, {})

            if method == "tools/list":
                return _jsonrpc_result(req_id, {"tools": TOOLS_SCHEMA})

            if method == "tools/call":
                return _jsonrpc_result(req_id, self._handle_tool_call(params))

            if method == "resources/list":
                return _jsonrpc_result(req_id, {"resources": RESOURCES_LIST})

            if method == "resources/templates/list":
                return _jsonrpc_result(req_id, {"resourceTemplates": []})

            if method == "resources/read":
                return self._handle_resource_read(req_id, params)

            return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")
        except Exception as exc:  # pragma: no cover - defensive boundary
            return _jsonrpc_error(req_id, -32603, f"Internal error: {exc}")

    def _handle_tool_call(self, params: dict[str, Any]) -> dict[str, Any]:
        name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(name, str) or not name:
            return _tool_text_result("Missing required 'name' parameter.", is_error=True)
        if not isinstance(arguments, dict):
            return _tool_text_result("Tool 'arguments' must be a JSON object.", is_error=True)

        if name == "search_papers":
            query = str(arguments.get("query", ""))
            topic = str(arguments.get("topic", ""))
            try:
                year = int(arguments.get("year", 0) or 0)
                limit = int(arguments.get("limit", 10) or 10)
            except (TypeError, ValueError):
                return _tool_text_result(
                    "Parameters 'year' and 'limit' must be integers.", is_error=True
                )
            hits = self.corpus.search(query=query, topic=topic, year=year, limit=limit)
            payload = {
                "query": query,
                "topic": topic or None,
                "year": year or None,
                "count": len(hits),
                "results": [
                    {
                        "score": score,
                        "citekey": p.citekey,
                        "title": p.title,
                        "year": p.year,
                        "authors": p.authors[:6] + (["et al."] if len(p.authors) > 6 else []),
                        "venue": p.venue,
                        "arxiv_id": p.arxiv_id or None,
                        "abs_url": p.abs_url or None,
                        "project_urls": p.project_urls,
                        "topics": p.topics,
                        "tldr": p.tldr,
                    }
                    for p, score in hits
                ],
            }
            return _tool_text_result(json.dumps(payload, indent=2, ensure_ascii=False))

        if name == "get_paper":
            citekey = str(arguments.get("citekey", "")).strip()
            if not citekey:
                return _tool_text_result("Parameter 'citekey' is required.", is_error=True)
            paper = self.corpus.get_paper(citekey)
            if paper is None:
                suggestions = self.corpus.suggest_citekeys(citekey)
                msg = {"error": f"Paper not found for citekey '{citekey}'", "suggestions": suggestions}
                return _tool_text_result(json.dumps(msg, indent=2, ensure_ascii=False), is_error=True)
            return _tool_text_result(
                json.dumps(
                    paper.to_dict(include_bibtex=True, include_abstract=True),
                    indent=2,
                    ensure_ascii=False,
                )
            )

        if name == "get_bibtex":
            raw_keys = arguments.get("citekeys")
            if isinstance(raw_keys, str):
                citekeys = [raw_keys]
            elif isinstance(raw_keys, list) and all(isinstance(k, str) for k in raw_keys):
                citekeys = raw_keys
            else:
                return _tool_text_result(
                    "Parameter 'citekeys' must be a non-empty list of strings.", is_error=True
                )
            if not citekeys:
                return _tool_text_result(
                    "Parameter 'citekeys' must contain at least one citekey.", is_error=True
                )
            enriched = bool(arguments.get("enriched", False))
            bib_text, missing = self.corpus.get_bibtex(citekeys, enriched=enriched)
            if missing and not bib_text:
                suggestions = {k: self.corpus.suggest_citekeys(k, n=3) for k in missing}
                return _tool_text_result(
                    json.dumps(
                        {"error": "None of the requested citekeys were found.", "missing": missing, "suggestions": suggestions},
                        indent=2,
                        ensure_ascii=False,
                    ),
                    is_error=True,
                )
            if missing:
                header = f"% Warning: citekey(s) not found: {', '.join(missing)}\n\n"
                return _tool_text_result(header + bib_text)
            return _tool_text_result(bib_text)

        if name == "list_topics":
            topics = self.corpus.list_topics()
            return _tool_text_result(
                json.dumps({"count": len(topics), "topics": topics}, indent=2, ensure_ascii=False)
            )

        if name == "get_corpus_stats":
            stats = self.corpus.get_corpus_stats()
            return _tool_text_result(json.dumps(stats, indent=2, ensure_ascii=False))

        return _tool_text_result(f"Unknown tool: {name}", is_error=True)

    def _handle_resource_read(self, req_id: Any, params: dict[str, Any]) -> dict[str, Any]:
        uri = params.get("uri")
        if not isinstance(uri, str) or not uri:
            return _jsonrpc_error(req_id, -32602, "Invalid params: missing 'uri'")

        if uri == "citation://bib/raw":
            text = self.corpus.get_raw_bib()
            mime = "application/x-bibtex"
        elif uri == "citation://llms-full":
            text = self.corpus.get_llms_full()
            mime = "text/markdown"
        elif uri == "citation://papers/json":
            text = self.corpus.get_papers_json()
            mime = "application/json"
        else:
            return _jsonrpc_error(req_id, -32002, f"Resource not found: {uri}")

        return _jsonrpc_result(
            req_id,
            {
                "contents": [
                    {
                        "uri": uri,
                        "mimeType": mime,
                        "text": text,
                    }
                ]
            },
        )


def _read_message(stream: BinaryIO) -> tuple[Optional[str], Optional[str]]:
    """Read one JSON-RPC message using either newline-delimited or Content-Length framing.

    Returns ``(raw_json_str, framing_mode)`` or ``(None, None)`` on EOF.
    """
    while True:
        line = stream.readline()
        if not line:
            return None, None
        stripped = line.strip()
        if not stripped:
            continue

        lower = stripped.lower()
        if lower.startswith(b"content-length:"):
            try:
                content_length = int(stripped.split(b":", 1)[1].strip())
            except ValueError:
                return stripped.decode("utf-8", errors="replace"), "ndjson"
            # Consume remaining headers until the blank separator line
            while True:
                hdr = stream.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            body = stream.read(content_length)
            if not body:
                return None, None
            return body.decode("utf-8", errors="replace"), "content-length"

        return stripped.decode("utf-8", errors="replace"), "ndjson"


def _write_message(stream: BinaryIO, payload: dict[str, Any], framing: str) -> None:
    encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if framing == "content-length":
        header = f"Content-Length: {len(encoded)}\r\n\r\n".encode("ascii")
        stream.write(header + encoded)
    else:
        stream.write(encoded + b"\n")
    stream.flush()


def serve_stdio(
    corpus: CitationCorpus,
    stdin: Optional[BinaryIO] = None,
    stdout: Optional[BinaryIO] = None,
) -> None:
    """Run the MCP JSON-RPC 2.0 event loop over stdio."""
    in_stream = stdin if stdin is not None else sys.stdin.buffer
    out_stream = stdout if stdout is not None else sys.stdout.buffer
    server = CitationMCPServer(corpus)

    while True:
        raw_text, framing = _read_message(in_stream)
        if raw_text is None or framing is None:
            break
        try:
            message = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            err = _jsonrpc_error(None, -32700, f"Parse error: {exc}")
            _write_message(out_stream, err, framing)
            continue

        response = server.handle_message(message)
        if response is not None:
            try:
                _write_message(out_stream, response, framing)
            except BrokenPipeError:
                break


def main(argv: Optional[list[str]] = None) -> int:
    """Entry point for ``python3 -m mcp_server.server`` and ``yuxuan-cite-mcp``."""
    parser = argparse.ArgumentParser(
        prog="yuxuan-cite-mcp",
        description="MCP JSON-RPC 2.0 stdio server for Yuxuan Zhang's research citation corpus.",
    )
    parser.add_argument(
        "--data-path",
        default=None,
        help="Path to local papers.json, raw_metadata.json, or CITEME.bib.",
    )
    parser.add_argument(
        "--remote",
        action="store_true",
        help="Prefer fetching the latest corpus from reacher-z.github.io/citation.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{SERVER_NAME} {__version__}",
    )
    args = parser.parse_args(argv)

    try:
        corpus = load_corpus(data_path=args.data_path, remote=args.remote)
    except Exception as exc:
        print(f"[{SERVER_NAME}] Failed to load corpus: {exc}", file=sys.stderr)
        return 1

    try:
        serve_stdio(corpus)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
