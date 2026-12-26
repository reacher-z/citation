#!/usr/bin/env node
/** Dependency-free MCP stdio server. One JSON-RPC message per line. */
import { readFileSync } from "node:fs";
import { createInterface } from "node:readline";
import { loadCatalog, loadBibtex, loadLlmsFull, searchPapers, getPaper, getBibtex } from "./index.mjs";

const { name, version } = JSON.parse(readFileSync(new URL("./package.json", import.meta.url), "utf8"));
const SERVER_INFO = { name, version };
const CAPABILITIES = { tools: {}, resources: {} };
const MODERN = "2026-07-28";
const LEGACY = ["2025-11-25", "2025-06-18", "2024-11-05"];
const VERSIONS = [MODERN, ...LEGACY];
const CACHE = { ttlMs: 3600000, cacheScope: "public" };

function schema(properties = {}, required = []) {
  return { type: "object", properties, required, additionalProperties: false };
}

const TOOLS = [
  {
    name: "search_papers",
    description: "Find papers by title, author, keyword, citekey, DOI, arXiv ID or URL. Use an empty query to browse.",
    inputSchema: schema({
      query: { type: "string" },
      topic: { type: "string", description: "Exact topic slug from list_topics" },
      year: { type: "integer", minimum: 0, description: "Publication year, or 0 for all years" },
      limit: { type: "integer", minimum: 1, maximum: 50, default: 10 },
    }, ["query"]),
  },
  {
    name: "get_paper",
    description: "Retrieve metadata, abstract, URLs and BibTeX for a paper by exact citekey.",
    inputSchema: schema({ citekey: { type: "string", minLength: 1 } }, ["citekey"]),
  },
  {
    name: "get_bibtex",
    description: "Return verbatim CITEME.bib entries in request order, or enriched entries if requested.",
    inputSchema: schema({
      citekeys: { type: "array", minItems: 1, items: { type: "string", minLength: 1, pattern: "^[^\\r\\n]+$" } },
      enriched: { type: "boolean", default: false, description: "Add enriched metadata where available" },
    }, ["citekeys"]),
  },
  {
    name: "list_topics",
    description: "List research topics with slugs, paper counts and citekeys.",
    inputSchema: schema(),
  },
  {
    name: "get_corpus_stats",
    description: "Return summary statistics and canonical URLs for the citation corpus.",
    inputSchema: schema(),
  },
];

const RESOURCES = [
  { uri: "citation://bib/raw", name: "CITEME.bib", mimeType: "application/x-bibtex", read: loadBibtex },
  { uri: "citation://llms-full", name: "llms-full.txt", mimeType: "text/markdown", read: loadLlmsFull },
  {
    uri: "citation://papers/json", name: "papers.json", mimeType: "application/json",
    read: () => readFileSync(new URL("./data/papers.json", import.meta.url), "utf8"),
  },
];

function isObject(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

// Only the input types used by our five local, read-only tools are accepted.
function validValue(value, spec) {
  switch (spec.type) {
    case "string":
      return typeof value === "string" && value.length >= (spec.minLength ?? 0)
        && (!spec.pattern || new RegExp(spec.pattern).test(value));
    case "integer":
      return Number.isSafeInteger(value) && value >= spec.minimum && value <= (spec.maximum ?? Infinity);
    case "array":
      return Array.isArray(value) && value.length >= spec.minItems && value.every((x) => validValue(x, spec.items));
    default:
      return typeof value === spec.type;
  }
}

function content(value, isError = false) {
  const text = typeof value === "string" ? value : JSON.stringify(value, null, 2);
  return { content: [{ type: "text", text }], isError };
}

function callTool(tool, args) {
  const { properties, required } = tool.inputSchema;
  for (const key of required) {
    if (!Object.hasOwn(args, key)) return content("Missing argument: " + key, true);
  }
  for (const [key, value] of Object.entries(args)) {
    if (!Object.hasOwn(properties, key) || !validValue(value, properties[key])) {
      return content("Invalid argument: " + key + ". Check tools/list for accepted values.", true);
    }
  }

  switch (tool.name) {
    case "search_papers": {
      const hits = searchPapers(args.query, args);
      return content({
        query: args.query,
        count: hits.length,
        results: hits.map(({ score, paper }) => ({
          score, citekey: paper.citekey, title: paper.title, year: paper.year, venue: paper.venue,
          arxiv_id: paper.arxiv_id, doi: paper.doi, topics: paper.topics,
          abs_url: paper.abs_url, paper_url: paper.paper_url, page_url: paper.page_url, tldr: paper.tldr,
        })),
      });
    }
    case "get_paper": {
      const paper = getPaper(args.citekey);
      return paper ? content(paper) : content("Unknown citekey: " + args.citekey, true);
    }
    case "get_bibtex": {
      const { bibtex, foundCount, missing } = getBibtex(args.citekeys, args);
      if (!foundCount) return content("No matching citekeys: " + missing.join(", "), true);
      return content(bibtex + (missing.length ? "\n\n% Missing citekeys: " + missing.join(", ") : ""));
    }
    case "list_topics":
      return content(loadCatalog().topics);
    case "get_corpus_stats": {
      const { count, repository, site_url, stats, topics } = loadCatalog();
      return content({ count, repository, site_url, years: stats.years, topics: topics.length });
    }
  }
}

function send(message) {
  process.stdout.write(JSON.stringify({ jsonrpc: "2.0", ...message }) + "\n");
}

function fail(id, code, message, data) {
  send({ id, error: { code, message, data } });
}

function handleMessage(msg) {
  if (!isObject(msg) || msg.jsonrpc !== "2.0" || typeof msg.method !== "string") {
    return fail(null, -32600, "Invalid request");
  }
  const { id, method, params = {} } = msg;
  if (id === undefined) return; // Notifications never receive replies.
  if (typeof id !== "string" && !Number.isSafeInteger(id)) return fail(null, -32600, "Invalid id");
  if (!isObject(params)) return fail(id, -32602, "Invalid params");

  // Modern clients supply version and capabilities on each request. Older
  // clients negotiate a protocol version with initialize instead.
  const requested = params._meta?.["io.modelcontextprotocol/protocolVersion"];
  const capabilities = params._meta?.["io.modelcontextprotocol/clientCapabilities"];
  const modern = method === "server/discover" || requested !== undefined || capabilities !== undefined;
  if (modern && (typeof requested !== "string" || !isObject(capabilities))) {
    return fail(id, -32602, "Expected protocolVersion and clientCapabilities in _meta");
  }
  if (modern && requested !== MODERN) {
    return fail(id, -32022, "Unsupported protocol version", { requested, supported: VERSIONS });
  }
  function reply(result, cacheable = false) {
    if (modern) {
      result.resultType = "complete";
      result._meta = { "io.modelcontextprotocol/serverInfo": SERVER_INFO };
      if (cacheable) Object.assign(result, CACHE);
    }
    send({ id, result });
  }

  switch (method) {
    case "server/discover":
      return reply({ supportedVersions: VERSIONS, capabilities: CAPABILITIES }, true);
    case "initialize": {
      const protocolVersion = LEGACY.includes(params.protocolVersion) ? params.protocolVersion : LEGACY[0];
      return reply({ protocolVersion, capabilities: CAPABILITIES, serverInfo: SERVER_INFO });
    }
    case "ping":
      return reply({});
    case "tools/list":
      return reply({ tools: TOOLS }, true);
    case "tools/call": {
      const tool = TOOLS.find((t) => t.name === params.name);
      if (!tool) return fail(id, -32602, "Unknown tool");
      const { arguments: args = {} } = params;
      if (!isObject(args)) return fail(id, -32602, "Expected an arguments object");
      return reply(callTool(tool, args));
    }
    case "resources/list":
      return reply({ resources: RESOURCES.map(({ read, ...resource }) => resource) }, true);
    case "resources/templates/list":
      return reply({ resourceTemplates: [] }, true);
    case "resources/read": {
      const resource = RESOURCES.find((r) => r.uri === params.uri);
      if (!resource) return fail(id, modern ? -32602 : -32002, "Resource not found");
      return reply({ contents: [{ uri: resource.uri, mimeType: resource.mimeType, text: resource.read() }] }, true);
    }
    default:
      return fail(id, -32601, "Method not found");
  }
}

const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    return fail(null, -32700, "Parse error");
  }
  try {
    handleMessage(msg);
  } catch {
    fail(msg?.id ?? null, -32603, "Unable to read the bundled citation catalog");
  }
});
