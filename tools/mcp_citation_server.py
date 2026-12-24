#!/usr/bin/env python3
"""Serve a local citation catalog over the MCP stdio transport."""

import argparse
import json
import sys
from functools import cache
from importlib.metadata import PackageNotFoundError, version

if __package__:
    from .cite_cli import load_catalog, source_options
else:
    from cite_cli import load_catalog, source_options


PROTOCOLS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")

try:
    VERSION = version("reacher-citation")
except PackageNotFoundError:
    VERSION = "0.1.0"


def tool(name, description, properties, required=()):
    return {"name": name, "description": description, "inputSchema": {
        "type": "object", "properties": properties, "required": list(required), "additionalProperties": False,
    }}


TOOLS = [
    tool("search_papers", "Search local titles, authors, keys, arXiv IDs, and topics. Returns a JSON array.", {
        "query": {"type": "string"}, "limit": {"type": "integer", "minimum": 1, "maximum": 100, "default": 20},
    }, ("query",)),
    tool("get_bibtex", "Return one BibTeX entry by citation key or arXiv ID (an arXiv URL works too).", {
        "key_or_arxiv": {"type": "string", "minLength": 1},
    }, ("key_or_arxiv",)),
    tool("list_topics", "Return a JSON array of topic slugs and their paper counts.", {}),
]
SCHEMAS = {entry["name"]: entry["inputSchema"] for entry in TOOLS}


def rpc_error(request_id, code, message):
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}}


def text_result(text, failed=False):
    return {"content": [{"type": "text", "text": text}], "isError": failed}


def valid_arguments(arguments, schema):
    if not set(schema["required"]).issubset(arguments):
        return False
    for name, value in arguments.items():
        spec = schema["properties"].get(name)
        if spec is None:
            return False
        if spec["type"] == "string":
            if not isinstance(value, str) or len(value) < spec.get("minLength", 0):
                return False
        elif type(value) is not int or not spec["minimum"] <= value <= spec["maximum"]:
            return False
    return True


class Server:
    def __init__(self, bib, papers):
        self.catalog = cache(lambda: load_catalog(bib, papers))
        self.protocol = None

    def call_tool(self, name, arguments):
        try:
            catalog = self.catalog()
            if name == "get_bibtex":
                key = arguments["key_or_arxiv"]
                paper = catalog.get(key)
                return text_result(paper.as_bibtex()) if paper else text_result(f"not found: {key}", True)
            if name == "search_papers":
                records = catalog.search(arguments["query"], arguments.get("limit", 20))
            else:
                records = catalog.list_topics()
            return text_result(json.dumps(records, ensure_ascii=False))
        except (OSError, ValueError) as error:
            return text_result(str(error), True)

    def dispatch(self, request):
        if isinstance(request, list) and self.protocol == "2025-03-26" and request:
            return [response for item in request if (response := self.dispatch_one(item)) is not None] or None
        return self.dispatch_one(request)

    def dispatch_one(self, request):
        if not isinstance(request, dict) or request.get("jsonrpc") != "2.0":
            return rpc_error(None, -32600, "Invalid Request")
        request_id = request.get("id")
        notification = "id" not in request
        method = request.get("method")
        if not isinstance(method, str) or (not notification and type(request_id) not in {int, str}):
            return rpc_error(None, -32600, "Invalid Request")
        if notification:
            return None

        params = request.get("params", {})
        if not isinstance(params, dict):
            return rpc_error(request_id, -32602, "Expected an object for params")
        if method == "initialize":
            requested = params.get("protocolVersion")
            if not isinstance(requested, str):
                return rpc_error(request_id, -32602, "protocolVersion must be a string")
            self.protocol = requested if requested in PROTOCOLS else PROTOCOLS[0]
            result = {"protocolVersion": self.protocol, "capabilities": {"tools": {}},
                      "serverInfo": {"name": "reacher-citation", "version": VERSION}}
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            name = params.get("name")
            arguments = params.get("arguments", {})
            if not isinstance(name, str) or name not in SCHEMAS:
                return rpc_error(request_id, -32602, "Unknown tool")
            if not isinstance(arguments, dict):
                return rpc_error(request_id, -32602, "Expected an object for arguments")
            if valid_arguments(arguments, SCHEMAS[name]):
                result = self.call_tool(name, arguments)
            else:
                result = text_result(f"Invalid arguments for {name}; see the schema from tools/list.", True)
        else:
            return rpc_error(request_id, -32601, "Method not found")
        return {"jsonrpc": "2.0", "id": request_id, "result": result}


def reject_constant(token):
    raise ValueError(f"Invalid JSON constant: {token}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source_options(parser)
    args = parser.parse_args(argv)
    server = Server(args.bib, args.papers)
    for line in sys.stdin.buffer:
        try:
            request = json.loads(line.decode("utf-8"), parse_constant=reject_constant)
        except (ValueError, RecursionError):
            response = rpc_error(None, -32700, "Parse error")
        else:
            response = server.dispatch(request)
        if response is not None:
            sys.stdout.buffer.write(json.dumps(response, separators=(",", ":")).encode("utf-8") + b"\n")
            sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
