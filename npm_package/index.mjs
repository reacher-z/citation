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

export function searchPapers(query = "", { topic = "", year = 0, limit = 10 } = {}) {
  const catalog = loadCatalog();
  const terms = String(query || "")
    .toLowerCase()
    .split(/[^a-z0-9._-]+/)
    .filter(Boolean);

  const scored = [];
  for (const p of catalog.papers || []) {
    if (topic && !(p.topics || []).includes(topic)) continue;
    if (year && Number(p.year) !== Number(year)) continue;
    if (terms.length === 0) {
      scored.push({ score: 1, paper: p });
      continue;
    }
    const hayTitle = String(p.title || "").toLowerCase();
    const hayKey = String(p.citekey || "").toLowerCase();
    const hayAbs = String(p.abstract || "").toLowerCase();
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
  return scored.slice(0, Math.max(1, Math.min(limit || 10, 50)));
}

export function getPaper(citekey) {
  const catalog = loadCatalog();
  return (catalog.papers || []).find((p) => p.citekey === citekey) || null;
}

export function getBibtex(citekeys = [], { enriched = false } = {}) {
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
