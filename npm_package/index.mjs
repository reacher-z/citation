import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const __dirname = dirname(fileURLToPath(import.meta.url));
const DATA_DIR = join(__dirname, "data");

export function loadCatalog() {
  return JSON.parse(readFileSync(join(DATA_DIR, "papers.json"), "utf8"));
}

export function loadBibtex() {
  return readFileSync(join(DATA_DIR, "CITEME.bib"), "utf8");
}

export function loadLlmsFull() {
  return readFileSync(join(DATA_DIR, "llms-full.txt"), "utf8");
}

// Identifiers must never fall through to a keyword match on "arxiv" or "doi".
function identifierFilter(query) {
  const lower = query.toLowerCase();
  const doiUrl = lower.match(/^https?:\/\/(?:dx\.)?doi\.org\/([^?#]+)/);
  const id = doiUrl ? doiUrl[1] : lower.replace(/^doi:\s*/, "");
  const arxiv = id.match(
    /^(?:arxiv:\s*|https?:\/\/(?:www\.)?arxiv\.org\/(?:abs|pdf|html)\/|10\.48550\/arxiv\.)?(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?(?:[?#]\S*)?$/
  );
  if (arxiv) return (p) => p.arxiv_id === arxiv[1];
  if (/^10\.\d{4,9}\/\S+$/.test(id)) return (p) => p.doi?.toLowerCase() === id || p.related_doi?.toLowerCase() === id;
  if (/^https?:\/\//i.test(query)) {
    return (p) => [p.paper_url, p.abs_url, p.page_url, p.pdf_url, p.html_url, p.project_url, p.code_url].includes(query);
  }
  return null;
}

function normalizeName(name) {
  return name.trim().replace(/\s+/g, " ").toLowerCase();
}

export function searchPapers(query = "", { topic = "", year = 0, limit = 10 } = {}) {
  const catalog = loadCatalog();
  const text = String(query ?? "").trim();
  const lower = text.toLowerCase();
  const exact = (p) => [p.citekey, p.title, p.title_bib].some((v) => v?.toLowerCase() === lower);
  const name = normalizeName(text);
  const byAuthor = (p) => p.authors?.some((author) => normalizeName(author) === name);
  // Recognize a full name before filtering. A year or topic with no hits
  // should never turn "Julian Zhang" into a loose keyword search for Zhang.
  const match = identifierFilter(text) || (text && [exact, byAuthor].find((test) => catalog.papers.some(test)));
  const terms = new Set(lower.match(/[\p{L}\p{N}_]+(?:[.-][\p{L}\p{N}_]+)*/gu));
  if (text && !match && !terms.size) return [];

  const scored = [];
  for (const p of catalog.papers || []) {
    if (topic && !(p.topics || []).includes(topic)) continue;
    if (year && Number(p.year) !== Number(year)) continue;
    if (match) {
      if (match(p)) scored.push({ score: 100, paper: p });
      continue;
    }
    if (!text) {
      scored.push({ score: 1, paper: p });
      continue;
    }
    const hayTitle = String(p.title || "").toLowerCase();
    const hayKey = String(p.citekey || "").toLowerCase();
    const hayAbs = [p.abstract, p.tldr].join(" ").toLowerCase();
    const hayAuthors = (p.authors || []).join(" ").toLowerCase();
    const hayVenue = String(p.venue || "").toLowerCase();
    const hayTopics = (p.topics || []).join(" ").toLowerCase();
    const hayKeywords = (p.keywords || []).join(" ").toLowerCase();
    let score = 0;
    for (const t of terms) {
      if (hayKey.includes(t)) score += 10;
      if (hayTitle.includes(t)) score += 6;
      if (hayTopics.includes(t) || hayKeywords.includes(t)) score += 4;
      if (hayAuthors.includes(t) || hayVenue.includes(t)) score += 3;
      if (hayAbs.includes(t)) score += 1.5;
    }
    if (score > 0) scored.push({ score, paper: p });
  }
  scored.sort((a, b) => b.score - a.score || (b.paper.year || 0) - (a.paper.year || 0));
  return scored.slice(0, Math.max(1, Math.min(limit ?? 10, 50)));
}

export function getPaper(citekey) {
  const catalog = loadCatalog();
  return (catalog.papers || []).find((p) => p.citekey === citekey) || null;
}

export function getBibtex(citekeys = [], { enriched = false } = {}) {
  if (!Array.isArray(citekeys) || !citekeys.every((key) => typeof key === "string")) {
    throw new TypeError("citekeys must be an array of strings");
  }
  if (typeof enriched !== "boolean") throw new TypeError("enriched must be a boolean");
  const catalog = loadCatalog();
  const byKey = new Map((catalog.papers || []).map((p) => [p.citekey, p]));
  const found = [];
  const missing = [];
  for (const key of citekeys) {
    const p = byKey.get(key);
    if (!p) {
      missing.push(key);
    } else {
      found.push(enriched && p.bibtex_enriched ? p.bibtex_enriched : p.bibtex);
    }
  }
  return { bibtex: found.join("\n\n"), foundCount: found.length, missing };
}
