#!/usr/bin/env node
/**
 * Zero-dependency MCP (Model Context Protocol) JSON-RPC 2.0 stdio server
 * for the Yuxuan Zhang Research Bibliography & Citation Hub (CITEME.bib).
 *
 * Usage:
 *   npx -y yuxuan-citation-hub
 *   node mcp.mjs
 */

import { createInterface } from "node:readline";
import {
  loadCatalog,
  loadBibtex,
  loadLlmsFull,
  searchPapers,
  getPaper,
  getBibtex,
} from "./index.mjs";

const PROTOCOL_VERSION = "2024-11-05";
const SERVER_INFO = { name: "yuxuan-citation-hub", version: "1.0.0" };

const TOOLS = [
  {
    name: "search_papers",
    description:
      "Search the 50-paper Agentic AI, Self-Evolving Harnesses, GUI/Web Benchmarks, and Multimodal Evaluation bibliography.",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search keywords (e.g., WebsiteBench, agent harness, reward calibration)" },
        topic: { type: "string", description: "Optional topic slug filter (e.g., agent-benchmarks, self-evolving-agents)" },
        year: { type: "integer", description: "Optional publication year filter (e.g., 2026)" },
        limit: { type: "integer", description: "Max results (default 10, max 50)" },
      },
      required: ["query"],
    },
  },
  {
    name: "get_paper",
    description: "Retrieve full verified metadata, abstract, URLs, and BibTeX for a paper by exact citekey.",
    inputSchema: {
      type: "object",
      properties: {
        citekey: { type: "string", description: "Exact BibTeX citekey (e.g., zhang2026websitebench)" },
      },
      required: ["citekey"],
    },
  },
  {
    name: "get_bibtex",
    description: "Return verified canonical (or enriched) BibTeX entries for one or more citekeys.",
    inputSchema: {
      type: "object",
      properties: {
        citekeys: { type: "array", items: { type: "string" }, description: "List of exact citekeys" },
        enriched: { type: "boolean", description: "Include full authors, DOI, URL, and eprint fields" },
      },
      required: ["citekeys"],
    },
  },
  {
    name: "list_topics",
    description: "List all curated research topics with paper counts.",
    inputSchema: { type: "object", properties: {} },
  },
  {
    name: "get_corpus_stats",
    description: "Return summary statistics and canonical URLs for the citation corpus.",
    inputSchema: { type: "object", properties: {} },
  },
];

const RESOURCES = [
  {
    uri: "citation://bib/raw",
    name: "CITEME.bib",
    description: "Canonical BibTeX source file (50 verified publications).",
    mimeType: "application/x-bibtex",
  },
  {
    uri: "citation://llms-full",
    name: "llms-full.txt",
    description: "Complete single-file Markdown digest with abstracts and BibTeX.",
    mimeType: "text/markdown",
  },
  {
    uri: "citation://papers/json",
    name: "papers.json",
    description: "Structured JSON catalog of all 50 papers.",
    mimeType: "application/json",
  },
];

function send(obj) {
  process.stdout.write(JSON.stringify(obj) + "\n");
}

function handleToolCall(name, args = {}) {
  if (name === "search_papers") {
    const hits = searchPapers(args.query || "", {
      topic: args.topic || "",
      year: args.year || 0,
      limit: args.limit || 10,
    });
    const payload = {
      query: args.query || "",
      count: hits.length,
      results: hits.map(({ score, paper }) => ({
        score,
        citekey: paper.citekey,
        title: paper.title,
        year: paper.year,
        venue: paper.venue,
        arxiv_id: paper.arxiv_id,
        topics: paper.topics,
        abs_url: paper.abs_url,
        tldr: paper.tldr,
      })),
    };
    return { content: [{ type: "text", text: JSON.stringify(payload, null, 2) }] };
  }
  if (name === "get_paper") {
    const p = getPaper(args.citekey);
    if (!p) {
      return { isError: true, content: [{ type: "text", text: `Unknown citekey: ${args.citekey}` }] };
    }
    return { content: [{ type: "text", text: JSON.stringify(p, null, 2) }] };
  }
  if (name === "get_bibtex") {
    const res = getBibtex(args.citekeys || [], { enriched: Boolean(args.enriched) });
    if (res.foundCount === 0) {
      return { isError: true, content: [{ type: "text", text: `No matching citekeys: ${res.missing.join(", ")}` }] };
    }
    const suffix = res.missing.length ? `\n\n% Missing citekeys: ${res.missing.join(", ")}` : "";
    return { content: [{ type: "text", text: res.bibtex + suffix }] };
  }
  if (name === "list_topics") {
    const catalog = loadCatalog();
    return { content: [{ type: "text", text: JSON.stringify(catalog.topics || [], null, 2) }] };
  }
  if (name === "get_corpus_stats") {
    const catalog = loadCatalog();
    const years = {};
    for (const p of catalog.papers || []) {
      const y = String(p.year || "unknown");
      years[y] = (years[y] || 0) + 1;
    }
    return {
      content: [
        {
          type: "text",
          text: JSON.stringify(
            {
              count: catalog.count,
              repository: catalog.repository,
              site_url: catalog.site_url,
              years,
              topics: (catalog.topics || []).length,
            },
            null,
            2
          ),
        },
      ],
    };
  }
  return { isError: true, content: [{ type: "text", text: `Unknown tool: ${name}` }] };
}

function handleMessage(msg) {
  if (!msg || typeof msg !== "object") return;
  const { id, method, params } = msg;
  if (id === undefined || id === null) return; // Notification — do not reply

  if (method === "initialize") {
    return send({
      jsonrpc: "2.0",
      id,
      result: {
        protocolVersion: PROTOCOL_VERSION,
        capabilities: { tools: {}, resources: {} },
        serverInfo: SERVER_INFO,
      },
    });
  }
  if (method === "ping") {
    return send({ jsonrpc: "2.0", id, result: {} });
  }
  if (method === "tools/list") {
    return send({ jsonrpc: "2.0", id, result: { tools: TOOLS } });
  }
  if (method === "tools/call") {
    const res = handleToolCall(params?.name, params?.arguments || {});
    return send({ jsonrpc: "2.0", id, result: res });
  }
  if (method === "resources/list") {
    return send({ jsonrpc: "2.0", id, result: { resources: RESOURCES } });
  }
  if (method === "resources/read") {
    const uri = params?.uri;
    if (uri === "citation://bib/raw") {
      return send({ jsonrpc: "2.0", id, result: { contents: [{ uri, mimeType: "application/x-bibtex", text: loadBibtex() }] } });
    }
    if (uri === "citation://llms-full") {
      return send({ jsonrpc: "2.0", id, result: { contents: [{ uri, mimeType: "text/markdown", text: loadLlmsFull() }] } });
    }
    if (uri === "citation://papers/json") {
      return send({ jsonrpc: "2.0", id, result: { contents: [{ uri, mimeType: "application/json", text: JSON.stringify(loadCatalog(), null, 2) }] } });
    }
    return send({ jsonrpc: "2.0", id, error: { code: -32602, message: `Unknown resource URI: ${uri}` } });
  }
  return send({ jsonrpc: "2.0", id, error: { code: -32601, message: `Method not found: ${method}` } });
}

const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  const trimmed = line.trim();
  if (!trimmed) return;
  try {
    handleMessage(JSON.parse(trimmed));
  } catch (err) {
    send({ jsonrpc: "2.0", id: null, error: { code: -32700, message: `Parse error: ${err.message}` } });
  }
});
