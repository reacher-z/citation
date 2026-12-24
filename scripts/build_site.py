#!/usr/bin/env python3
"""Build the citation catalog offline with Python 3.8+ and no dependencies.

Optional data/enriched_papers.json: {"person": {"name": "...", "url": "..."},
"themes": [{"slug": "...", "name": "...", "description": "..."}, ...],
"papers": {"BibTeXKey": {"abstract": "...", "abstract_verified": true,
"abstract_source": "https://...", "when_to_cite": ["..."], "topics": ["slug"],
"publication_date": "YYYY-MM-DD", "pdf_url": "https://...", "arxiv_id": "..."}}}.
Themes must have six distinct slugs. Papers also accept a list of records with
keys, or a top-level key-to-record map. Without enrichment, no unverified
abstracts or inferred topic assignments are published. SITE_URL overrides the
project's Pages URL; SITE_AUTHOR overrides the optional catalog owner name.
"""

import csv
import html
import io
import json
import os
import re
import sys
import tempfile
import unicodedata
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote, urlsplit


DEFAULT_URL = "https://reacher-z.github.io/citation/"
THEMES = {
    "agentic-ai": "Agentic AI",
    "reinforcement-learning": "Reinforcement Learning",
    "language-models": "Language Models",
    "evaluation-benchmarks": "Evaluation and Benchmarks",
    "machine-learning-foundations": "Machine Learning Foundations",
    "ai-applications": "AI Applications",
}
MONTHS = dict(zip("jan feb mar apr may jun jul aug sep oct nov dec".split(), range(1, 13)))
MARKER = '<meta name="generator" content="citation-build-site">'
EXPORTS = ("papers.json", "papers.jsonl", "papers.csl.json", "papers.csv", "papers.ris", "papers.yaml")


class BibTeX:
    def __init__(self, source):
        self.source = source
        self.pos = 0
        self.strings = {name: str(number) for name, number in MONTHS.items()}

    def error(self, message):
        line = self.source.count("\n", 0, self.pos) + 1
        raise ValueError(f"CITEME.bib:{line}: {message}")

    def peek(self):
        return self.source[self.pos:self.pos + 1]

    def skip(self):
        match = re.compile(r"(?:\s+|%[^\r\n]*)*").match(self.source, self.pos)
        self.pos = match.end()

    def take(self, token):
        self.skip()
        if self.peek() != token:
            return False
        self.pos += 1
        return True

    def expect(self, token):
        if not self.take(token):
            self.error(f"expected {token!r}")

    def word(self, pattern, description):
        self.skip()
        match = re.compile(pattern).match(self.source, self.pos)
        if not match:
            self.error(f"expected {description}")
        self.pos = match.end()
        return match.group()

    def group(self, opener):
        closer = {"{": "}", "(": ")", '"': '"'}[opener]
        start = self.pos + 1
        self.pos = start
        braces = parentheses = 0
        while self.peek():
            char = self.peek()
            self.pos += 1
            if char == "\\" and self.peek():
                self.pos += 1
            elif char == closer and not braces and not parentheses:
                return self.source[start:self.pos - 1]
            elif char == "{":
                braces += 1
            elif char == "}" and braces:
                braces -= 1
            elif opener == "(" and not braces and char == "(":
                parentheses += 1
            elif opener == "(" and not braces and char == ")":
                parentheses -= 1
        self.error(f"unterminated {opener!r} group")

    def value(self):
        parts = []
        while True:
            self.skip()
            opener = self.peek()
            if opener in ('{', '"'):
                parts.append(self.group(opener))
            else:
                token = self.word(r"[^\s#,%{}()\"=]+", "a field value")
                parts.append(self.strings.get(token.casefold(), token))
            if not self.take("#"):
                return "".join(parts)

    def entries(self):
        header = re.compile(r"%[^\r\n]*|@([a-z][\w-]*)\s*([{(])|^[ \t]*(@[a-z][\w-]*)", re.I | re.ASCII | re.M)
        seen = set()
        while True:
            match = header.search(self.source, self.pos)
            if not match:
                return
            self.pos = match.end()
            if match.group(3) and match.group(3).casefold() != "@comment":
                self.error(f"expected '{{' or '(' after {match.group(3)}")
            if match.group(1) is None:
                continue
            kind, opener = match.group(1).lower(), match.group(2)
            closer = "}" if opener == "{" else ")"
            if kind == "comment":
                self.pos -= 1
                self.group(opener)
                continue
            if kind in {"string", "preamble"}:
                if kind == "string":
                    name = self.word(r"[\w:.-]+", "a string name").casefold()
                    self.expect("=")
                    self.strings[name] = self.value()
                else:
                    self.value()
                self.take(",")
                self.expect(closer)
                continue
            key = self.word(r"[^\s,%{}()\"#=]+", "a citation key")
            if key in seen:
                self.error(f"duplicate citation key: {key}")
            seen.add(key)
            fields = {}
            if self.take(","):
                while not self.take(closer):
                    name = self.word(r"[\w:.-]+", "a field name").casefold()
                    self.expect("=")
                    if name in fields:
                        self.error(f"duplicate field {name!r} in {key}")
                    fields[name] = self.value()
                    if not self.take(","):
                        self.expect(closer)
                        break
            else:
                self.expect(closer)
            yield key, kind, fields, self.source[match.start():self.pos]


ACCENTS = dict(zip("'`^\"~=.uvHckrbd", "\u0301\u0300\u0302\u0308\u0303\u0304\u0307\u0306\u030c\u030b\u0327\u0328\u030a\u0331\u0323"))
TEX = {"ae": "æ", "AE": "Æ", "oe": "œ", "OE": "Œ", "aa": "å", "AA": "Å",
       "o": "ø", "O": "Ø", "l": "ł", "L": "Ł", "ss": "ß", "i": "ı", "j": "ȷ",
       "LaTeX": "LaTeX", "TeX": "TeX", "textendash": "–", "textemdash": "—",
       "textbackslash": "\\", "alpha": "α", "beta": "β", "gamma": "γ", "ell": "ℓ",
       "times": "×", "pm": "±", "leq": "≤", "geq": "≥"}


def plain(value):
    value = re.sub(r"\\(['`^\"~=.uvHckrbd])\s*\{(\\?[ij]|[^{}])\}",
                   lambda match: unicodedata.normalize("NFC", match[2].lstrip("\\") + ACCENTS[match[1]]), value)
    value = re.sub(r"\\(['`^\"~=.])\s*([A-Za-z])|\\([uvHckrbd])\s+([A-Za-z])",
                   lambda match: unicodedata.normalize("NFC", (match[2] or match[4]) +
                                                       ACCENTS[match[1] or match[3]]), value)
    value = re.sub(r"\\([a-zA-Z]+)(?:\{\}|\s)?|\\([^\n])|[{}$~]|---|--|``|''",
                   lambda match: TEX.get(match[1], "") if match[1] else
                   (match[2] or {"~": " ", "---": "—", "--": "–", "``": "“", "''": "”"}.get(match[0], "")),
                   value)
    return " ".join(value.split())


def split_top(value, separator):
    start = depth = 0
    for match in re.finditer(r"\\[\s\S]|[{}]|(" + separator + ")", value, re.I):
        if match[0] == "{":
            depth += 1
        elif match[0] == "}":
            depth -= 1
        elif match[1] and depth == 0:
            yield value[start:match.start()].strip()
            start = match.end()
    yield value[start:].strip()


def authors(value):
    names = []
    for item in split_top(value, r"\s+and\s+"):
        if not item or item == "others":
            continue
        parts = [plain(part) for part in split_top(item, r",")]
        if not parts[0]:
            continue
        if item.startswith("{") and item.endswith("}") and len(parts) == 1:
            names.append({"literal": parts[0]})
        elif len(parts) == 1:
            words = parts[0].split()
            split = next((index for index, word in enumerate(words[:-1]) if word[0].islower()), len(words) - 1)
            names.append({"family": " ".join(words[split:]), **({"given": " ".join(words[:split])} if split else {})})
        else:
            name = {"family": parts[0]}
            if parts[-1]:
                name["given"] = parts[-1]
            if len(parts) > 2 and parts[1]:
                name["suffix"] = parts[1]
            names.append(name)
    return names


def display_name(name):
    return name.get("literal") or " ".join(name[field] for field in ("given", "family", "suffix") if field in name)


def string(value):
    return value.strip() if isinstance(value, str) else ""


def strings(value, separator=None):
    if isinstance(value, str):
        value = re.split(separator, value) if separator else [value]
    return [string(item) for item in value if string(item)] if isinstance(value, list) else []


def public_url(value):
    value = string(value)
    if not value or re.search(r"[\s\x00-\x1f\x7f\\<>\"`]", value):
        return ""
    try:
        parts = urlsplit(value)
        if parts.scheme in {"https", "http"} and parts.hostname and parts.username is None:
            if parts.port is None or 0 < parts.port < 65536:
                return value
    except ValueError:
        pass
    return ""


def load_enrichment(path):
    if not path.exists():
        return {}, {}, {slug: (name, "") for slug, name in THEMES.items()}
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, (dict, list)):
        raise ValueError("enrichment must be an object or a list")
    settings = data if isinstance(data, dict) else {}
    if "papers" in settings:
        records = settings["papers"]
    elif isinstance(data, list):
        records = data
    else:
        records = {key: record for key, record in data.items() if key not in {"person", "themes", "site_title"}}
    if isinstance(records, list):
        indexed = {}
        for record in records:
            if not isinstance(record, dict):
                raise ValueError("enriched paper records must be objects")
            key = string(record.get("key") or record.get("bibtex_key") or record.get("id"))
            if not key or key in indexed:
                raise ValueError(f"missing or duplicate enriched paper key: {key!r}")
            indexed[key] = record
        records = indexed
    if not isinstance(records, dict) or any(not isinstance(record, dict) for record in records.values()):
        raise ValueError("enrichment papers must be objects keyed by BibTeX citation key")
    themes = {slug: (name, "") for slug, name in THEMES.items()}
    if "themes" in settings:
        definitions = settings["themes"]
        if not isinstance(definitions, list) or len(definitions) != 6:
            raise ValueError("enrichment themes must contain exactly six definitions")
        themes = {}
        for definition in definitions:
            if not isinstance(definition, dict):
                raise ValueError("each theme needs a slug and name")
            slug, name = string(definition.get("slug")), string(definition.get("name"))
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 120 or slug in themes or not name:
                raise ValueError(f"invalid or duplicate theme: {slug!r}")
            themes[slug] = (name, string(definition.get("description")))
    return records, settings, themes


def publication_date(value):
    match = re.fullmatch(r"([0-9]{4})(?:[-/]([0-9]{1,2})(?:[-/]([0-9]{1,2}))?)?", string(value))
    if not match:
        return ""
    parts = [int(part) for part in match.groups() if part is not None]
    try:
        date(*(parts + [1] * (3 - len(parts))))
    except ValueError:
        return ""
    return "-".join(f"{part:0{4 if index == 0 else 2}d}" for index, part in enumerate(parts))


def arxiv_id(value):
    value = re.sub(r"^arxiv:\s*|\.pdf$", "", string(value), flags=re.I)
    return value if re.fullmatch(r"(?:[0-9]{4}\.[0-9]{4,5}|[a-zA-Z][a-zA-Z0-9.-]*/[0-9]{7})(?:v[1-9][0-9]*)?", value) else ""


def normalize(entry, extra, aliases, registry):
    key, kind, fields, raw = entry
    title = plain(fields.get("title", ""))
    if not title:
        raise ValueError(f"{key!r} has no title")
    stem = key if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.+-]{0,119}", key) else ""
    if (not stem or stem.casefold() in registry or
            re.fullmatch(r"(?i:con|prn|aux|nul|(?:com|lpt)[1-9])", stem.split(".", 1)[0])):
        stem = "~" + sha256(key.encode("utf-8")).hexdigest()
    registry.add(stem.casefold())
    year, month, day = (plain(fields.get(name, "")) for name in ("year", "month", "day"))
    month = str(MONTHS.get(month[:3].lower(), month))
    dated = "-".join(part for part in (year, month, day if month else "") if part)
    issued = (publication_date(plain(fields.get("date", ""))) or
              (publication_date(dated) if year and month else "") or
              publication_date(extra.get("publication_date") or extra.get("date")) or publication_date(year))
    url = public_url(fields.get("url")) or public_url(extra.get("url"))
    pdf = next((safe for value in (extra.get("pdf_url"), fields.get("pdf_url"), fields.get("pdf"),
                                   url if urlsplit(url).path.lower().endswith(".pdf") else "")
                if (safe := public_url(value))), "")
    archive = plain(fields.get("archiveprefix", fields.get("eprinttype", ""))).casefold()
    arxiv = (arxiv_id(extra.get("arxiv_id")) or arxiv_id(fields.get("arxiv_id")) or
             (arxiv_id(fields.get("eprint")) if archive in {"", "arxiv"} else ""))
    for link in (url, pdf):
        parts = urlsplit(link)
        if not arxiv and parts.hostname in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
            match = re.fullmatch(r"/(?:abs|pdf|html)/(.+?)/?", parts.path)
            if match:
                arxiv = arxiv_id(match[1])
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "",
                 string(fields.get("doi") or extra.get("doi")), flags=re.I)
    if not re.fullmatch(r"10\.[0-9]{4,9}/[^\s\x00-\x1f\x7f]+", doi):
        doi = ""
    url = url or (f"https://doi.org/{quote(doi, safe='/')}" if doi else "") or (f"https://arxiv.org/abs/{arxiv}" if arxiv else "")
    pdf = pdf or (f"https://arxiv.org/pdf/{arxiv}" if arxiv else "")
    abstract = extra.get("abstract")
    provenance = extra.get("abstract_source") or extra.get("abstract_url")
    verified = extra.get("abstract_verified") is True or extra.get("verified") is True
    if isinstance(abstract, dict):
        provenance = abstract.get("source") or abstract.get("url") or provenance
        verified = abstract.get("verified", verified) is True
        abstract = abstract.get("text")
    verified_abstract = string(extra.get("verified_abstract")) or (string(abstract) if verified else "")
    tags = (strings(extra.get("topics") or extra.get("themes"), r"[,;]") +
            strings(fields.get("topics") or fields.get("keywords"), r"[,;]"))
    topics = list(dict.fromkeys(aliases[tag.casefold()] for tag in tags if tag.casefold() in aliases))
    when = strings(extra.get("when_to_cite")) or [
        "Cite this paper when attributing a method or finding from the work.",
        "Cite the version you consulted when quoting or reproducing material from it.",
    ]
    details = {name: plain(fields.get(name, "")) for name in
               ("journal", "journaltitle", "booktitle", "publisher", "school", "institution", "volume", "number", "pages")}
    return {"id": key, "path": f"papers/{stem}.html", "bibtex_type": kind, "title": title,
            "authors": authors(fields.get("author", "")), "date": issued,
            "venue": details["journaltitle"] or details["journal"] or details["booktitle"] or plain(fields.get("howpublished", "")),
            "doi": doi, "arxiv_id": arxiv, "url": url, "pdf_url": pdf,
            "abstract": verified_abstract, "abstract_source": public_url(provenance) if verified_abstract else "",
            "topics": topics, "when_to_cite": when, "bibtex": raw, **details}


CSL_TYPES = {"article": "article-journal", "inproceedings": "paper-conference", "conference": "paper-conference",
             "proceedings": "book", "book": "book", "booklet": "pamphlet", "inbook": "chapter",
             "incollection": "chapter", "phdthesis": "thesis", "mastersthesis": "thesis", "thesis": "thesis",
             "techreport": "report", "report": "report", "unpublished": "manuscript", "online": "webpage",
             "software": "software", "dataset": "dataset"}
RIS_TYPES = {"article-journal": "JOUR", "paper-conference": "CPAPER", "book": "BOOK", "chapter": "CHAP",
             "thesis": "THES", "report": "RPRT", "manuscript": "UNPB", "webpage": "ELEC",
             "software": "COMP", "dataset": "DATA", "pamphlet": "PAMP"}


def csl(paper):
    kind = CSL_TYPES.get(paper["bibtex_type"], "article")
    if kind == "article-journal" and (not paper["venue"] or paper["venue"].casefold().startswith("arxiv")):
        kind = "article"
    result = {"id": paper["id"], "type": kind, "title": paper["title"]}
    if paper["authors"]:
        result["author"] = paper["authors"]
    if paper["date"]:
        result["issued"] = {"date-parts": [[int(part) for part in paper["date"].split("-")]]}
    for name, value in {"container-title": paper["venue"], "publisher": paper["publisher"] or paper["school"] or paper["institution"],
                        "volume": paper["volume"], "issue": paper["number"], "page": paper["pages"],
                        "DOI": paper["doi"], "URL": paper["url"], "abstract": paper["abstract"]}.items():
        if value:
            result[name] = value
    if paper["arxiv_id"] and kind == "article":
        result.update(archive="arXiv", archive_location=paper["arxiv_id"])
    return result


def page_range(value):
    return re.split(r"\s*(?:—|–|--?|−)\s*", value, maxsplit=1) if value else []


def ris(paper, record):
    pages = page_range(paper["pages"])
    date_parts = paper["date"].split("-")
    tags = [("TY", RIS_TYPES.get(record["type"], "GEN")), ("ID", paper["id"]), ("TI", paper["title"])]
    tags.extend(("AU", name.get("literal") or ", ".join(name[field] for field in ("family", "given", "suffix") if field in name))
                for name in paper["authors"])
    tags.extend([("PY", date_parts[0]), ("DA", "/".join(date_parts)) if len(date_parts) == 3 else ("DA", ""),
                 ("JO" if record["type"] == "article-journal" else "T2", paper["venue"]),
                 ("PB", record.get("publisher", "")), ("VL", paper["volume"]), ("IS", paper["number"]),
                 ("SP", pages[0] if pages else ""), ("EP", pages[1] if len(pages) > 1 else ""),
                 ("DO", paper["doi"]), ("UR", paper["url"]), ("L1", paper["pdf_url"]), ("AB", paper["abstract"])])
    tags.extend(("KW", topic) for topic in paper["topics"])
    return "".join(f"{tag}  - {' '.join(value.split())}\n" for tag, value in tags if value) + "ER  - \n"


def json_text(value, indent=None):
    text = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=indent)
    return text.replace("\u0085", r"\u0085").replace("\u2028", r"\u2028").replace("\u2029", r"\u2029")


def exports(papers):
    records = [csl(paper) for paper in papers]
    columns = ("id", "bibtex_type", "title", "authors", "date", "venue", "doi", "arxiv_id", "url", "pdf_url",
               "abstract", "abstract_source", "topics", "when_to_cite")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\r\n")
    writer.writerow(columns)
    for paper in papers:
        row = {**paper, "authors": "; ".join(map(display_name, paper["authors"])),
               "topics": "; ".join(paper["topics"]), "when_to_cite": json_text(paper["when_to_cite"])}
        writer.writerow("'" + row[key] if re.match(r"\s*[=+@-]|[\t\r\n]", row[key]) else row[key] for key in columns)
    yaml = "---\n" + "".join(
        f"{'- ' if index == 0 else '  '}{json_text(key)}: {json_text(value)}\n"
        for paper in papers for index, (key, value) in enumerate(paper.items()))
    return dict(zip(EXPORTS, (json_text(papers, 2) + "\n", "".join(json_text(paper) + "\n" for paper in papers),
                              json_text(records, 2) + "\n", output.getvalue(),
                              "\n".join(ris(paper, record) for paper, record in zip(papers, records)), yaml)))


STYLE = """*{box-sizing:border-box}[hidden]{display:none!important}
:root{color-scheme:light dark;--ink:#16233a;--bg:#f6f8fc;--card:#fff;--edge:#78859c;--link:#164c9d}
@media(prefers-color-scheme:dark){:root{--ink:#edf2fc;--bg:#101727;--card:#192337;--edge:#8295b5;--link:#a8caff}}
body{margin:0;font:1rem/1.6 system-ui,sans-serif;background:var(--bg);color:var(--ink)}
main,footer{max-width:74rem;margin:auto;padding:clamp(.85rem,3vw,2rem)}
h1,h2{line-height:1.2;overflow-wrap:anywhere}h1{font-size:clamp(1.8rem,5vw,3rem)}
a{color:var(--link);text-underline-offset:.18em}a:focus-visible,button:focus-visible,summary:focus-visible,input:focus-visible{outline:3px solid var(--link);outline-offset:3px}
nav a,.links a{display:inline-block;margin:.15em .8em .15em 0}.cards{display:grid;gap:1rem;padding:0;list-style:none}
.card{padding:1rem;border:1px solid var(--edge);border-radius:.6rem;background:var(--card);min-width:0}
.card h2{margin-top:0}p,li{overflow-wrap:anywhere}.abstract{white-space:pre-line}
summary,button{cursor:pointer}input,button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--edge);border-radius:.3rem;padding:.35em .55em}
input{width:min(100%,35rem)}pre{white-space:pre-wrap;overflow-wrap:anywhere;border:1px solid var(--edge);padding:.75rem}
"""

SCRIPT = """const search = document.querySelector('#search');
if (search) {
  const normalize = value => value.normalize('NFKD').toLowerCase().replace(/\\p{M}/gu, '');
  const rows = Array.from(document.querySelectorAll('[data-paper]'), row =>
    [row, normalize(row.querySelector('.summary').textContent + ' ' + row.dataset.paper)]);
  search.closest('section').hidden = false;
  const filter = () => {
    const words = normalize(search.value).trim().split(/\\s+/).filter(Boolean);
    let total = 0;
    for (const [row, text] of rows) {
      row.hidden = !words.every(word => text.includes(word));
      if (!row.hidden) total++;
    }
    document.querySelector('#count').textContent = `${total} of ${rows.length} papers`;
  };
  search.addEventListener('input', filter);
  filter();
}
document.querySelectorAll('[data-copy]').forEach(button => {
  button.hidden = false;
  button.addEventListener('click', async () => {
    const code = document.getElementById(button.dataset.copy);
    const status = button.nextElementSibling;
    try {
      await navigator.clipboard.writeText(code.textContent);
      status.textContent = 'BibTeX copied.';
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = document.execCommand('copy') ? 'BibTeX copied.' : 'BibTeX selected. Use your copy shortcut.';
    }
  });
});"""


def esc(value):
    return html.escape(str(value), quote=True)


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def meta(name, value):
    return f'<meta name="{esc(name)}" content="{esc(value)}">\n' if value else ""


def html_page(title, canonical, body, graph, prefix="", metadata=""):
    safe_json = json.dumps(graph, ensure_ascii=True, allow_nan=False).replace("<", r"\u003c")
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n{MARKER}\n'
            f'{meta("viewport", "width=device-width,initial-scale=1")}<title>{esc(title)}</title>\n'
            f'<link rel="canonical" href="{esc(canonical)}">\n'
            f'<link rel="alternate" type="application/atom+xml" href="{prefix}feed.xml" title="Publication feed">\n'
            f'{metadata}<style>{STYLE}</style>\n<script type="application/ld+json">{safe_json}</script>\n'
            f'</head>\n<body>\n<main>{body}</main>\n<footer>{link(prefix or "./", "Publication index")} · '
            f'{link(prefix + "CITEME.bib", "BibTeX bibliography")} · {link(prefix + "feed.xml", "Atom feed")}</footer>\n'
            f'<script>{SCRIPT}</script>\n</body>\n</html>\n')


def bibtex_block(paper, identifier):
    raw = esc(paper["bibtex"]).replace("\r", "&#13;")
    return (f'<button type="button" data-copy="{identifier}" hidden>Copy BibTeX</button> '
            f'<span role="status"></span><pre><code id="{identifier}">{raw}</code></pre>')


def topic_links(paper, themes, prefix):
    return " ".join(link(f"{prefix}topics/{slug}.html", themes[slug][0]) for slug in paper["topics"])


def summary(paper, themes, prefix):
    byline = " · ".join(filter(None, (", ".join(map(display_name, paper["authors"])), paper["date"], paper["venue"])))
    links = " ".join(link(paper[name], label) for name, label in (("url", "Paper"), ("pdf_url", "PDF")) if paper[name])
    return f'<p>{esc(byline)}</p><p class="links">{links} {topic_links(paper, themes, prefix)}</p>'


def abstract_block(paper):
    if not paper["abstract"]:
        return '<p>No verified abstract is available in the supplied metadata.</p>'
    source = link(paper["abstract_source"], "Abstract source") if paper["abstract_source"] else ""
    return f'<p class="abstract">{esc(paper["abstract"])}</p>' + (f"<p>{source}</p>" if source else "")


def cite_list(paper):
    return "<ul>" + "".join(f"<li>{esc(item)}</li>" for item in paper["when_to_cite"]) + "</ul>"


def cards(papers, themes, prefix=""):
    items = []
    for index, paper in enumerate(papers):
        title = link(prefix + paper["path"], paper["title"])
        abstract = abstract_block(paper) if paper["abstract"] else ""
        items.append(f'<li class="card" data-paper="{esc(paper["id"])}"><article><div class="summary">'
                     f'<h2>{title}</h2>{summary(paper, themes, prefix)}{abstract}</div>'
                     f'<details><summary>Citation details and BibTeX</summary>{cite_list(paper)}'
                     f'{bibtex_block(paper, f"bibtex-{index}")}</details></article></li>')
    return '<ul class="cards">' + "\n".join(items) + "</ul>" if items else "<p>No papers are tagged with this theme yet.</p>"


def item_list(papers, base, identifier):
    return {"@type": "ItemList", "@id": identifier, "numberOfItems": len(papers), "itemListElement": [
        {"@type": "ListItem", "position": position, "url": base + paper["path"], "name": paper["title"]}
        for position, paper in enumerate(papers, 1)]}


def catalog_people(papers, settings, base):
    profile = settings.get("person", {})
    if isinstance(profile, str):
        profile = {"name": profile}
    if not isinstance(profile, dict):
        raise ValueError("person must be a name or an object with name and optional url")
    by_paper = [{display_name(name).casefold(): display_name(name) for name in paper["authors"] if "literal" not in name}
                for paper in papers]
    common = set.intersection(*(set(names) for names in by_paper))
    owner = string(os.environ.get("SITE_AUTHOR")) or string(profile.get("name")) or (
        by_paper[0][next(iter(common))] if len(common) == 1 else "")
    if owner:
        person = {"@type": "Person", "@id": base + "#person", "name": owner}
        if public_url(profile.get("url")):
            person["url"] = public_url(profile["url"])
        return owner, [person]
    names = {key: value for group in by_paper for key, value in group.items()}
    return "", [{"@type": "Person", "name": names[key]} for key in sorted(names)]


def index_page(papers, themes, base, title, owner, people):
    downloads = " ".join(link("exports/" + filename, label) for filename, label in zip(
        EXPORTS, ("JSON", "JSON Lines", "CSL-JSON", "CSV", "RIS", "YAML")))
    topic_nav = " ".join(link(f"topics/{slug}.html", name) for slug, (name, _) in themes.items())
    dataset = {"@type": "Dataset", "@id": base + "#dataset", "url": base, "name": title,
               "description": "A bibliography with publication metadata and citation downloads.",
               "mainEntity": {"@id": base + "#papers"}, "distribution": [
                   {"@type": "DataDownload", "name": filename, "contentUrl": base + filename}
                   for filename in ["CITEME.bib", "llms-full.txt"] + ["exports/" + item for item in EXPORTS]]}
    if owner:
        dataset["about"] = {"@id": base + "#person"}
    graph = {"@context": "https://schema.org", "@graph": people + [dataset, item_list(papers, base, base + "#papers")]}
    body = (f'<h1>{esc(title)}</h1><p>{len(papers)} publications</p>'
            f'<nav aria-label="Research themes"><h2>Research themes</h2>{topic_nav}</nav>'
            f'<nav aria-label="Downloads"><h2>Downloads</h2>{downloads} {link("CITEME.bib", "BibTeX")} '
            f'{link("llms-full.txt", "Full text catalog")}</nav>'
            '<section aria-label="Paper filter" hidden><label for="search">Filter papers</label><br>'
            '<input type="search" id="search" autocomplete="off" placeholder="Title, author, topic, or year">'
            '<p id="count" role="status"></p></section>' + cards(papers, themes))
    return html_page(title, base, body, graph)


def article_page(paper, themes, base, owner):
    canonical = base + paper["path"]
    article = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "@id": canonical,
               "url": canonical, "headline": paper["title"], "name": paper["title"]}
    if paper["authors"]:
        article["author"] = [{"@type": "Organization" if "literal" in name else "Person", "name": display_name(name)}
                             for name in paper["authors"]]
        for person in article["author"]:
            if owner and person["@type"] == "Person" and person["name"].casefold() == owner.casefold():
                person["@id"] = base + "#person"
    for field, value in (("datePublished", paper["date"]), ("abstract", paper["abstract"]), ("sameAs", paper["url"])):
        if value:
            article[field] = value
    if paper["topics"]:
        article["keywords"] = [themes[slug][0] for slug in paper["topics"]]
    if paper["venue"]:
        article["isPartOf"] = {"@type": "Periodical" if paper["journal"] or paper["journaltitle"] else "CreativeWork",
                               "name": paper["venue"]}
    identifiers = [{"@type": "PropertyValue", "propertyID": label, "value": value}
                   for label, value in (("DOI", paper["doi"]), ("arXiv", paper["arxiv_id"])) if value]
    if identifiers:
        article["identifier"] = identifiers
    if paper["pdf_url"]:
        article["encoding"] = {"@type": "MediaObject", "contentUrl": paper["pdf_url"], "encodingFormat": "application/pdf"}
    tags = [("title", paper["title"])] + [("author", display_name(name)) for name in paper["authors"]]
    tags.extend((field, value) for field, value in [
        ("publication_date", paper["date"].replace("-", "/")), ("arxiv_id", paper["arxiv_id"]),
        ("pdf_url", paper["pdf_url"]), ("doi", paper["doi"]), ("abstract_html_url", canonical),
        ("journal_title", paper["journaltitle"] or paper["journal"]), ("conference_title", paper["booktitle"]),
        ("volume", paper["volume"]), ("issue", paper["number"]),
    ] if value)
    tags.extend(zip(("firstpage", "lastpage"), page_range(paper["pages"])))
    body = (f'<nav aria-label="Breadcrumb">{link("../", "All papers")}</nav><article>'
            f'<h1>{esc(paper["title"])}</h1>{summary(paper, themes, "../")}'
            f'<h2>Abstract</h2>{abstract_block(paper)}<h2>When to cite</h2>{cite_list(paper)}'
            f'<h2>BibTeX</h2>{bibtex_block(paper, "bibtex")}</article>')
    return html_page(paper["title"], canonical, body, article, "../",
                     "".join(meta("citation_" + field, value) for field, value in tags))


def topic_page(slug, name, description, papers, themes, base):
    canonical = f"{base}topics/{slug}.html"
    graph = {"@context": "https://schema.org", **item_list(papers, base, canonical + "#papers"), "name": name}
    body = (f'<nav aria-label="Breadcrumb">{link("../", "All papers")}</nav><h1>{esc(name)}</h1>'
            f'{f"<p>{esc(description)}</p>" if description else ""}{cards(papers, themes, "../")}')
    return html_page(name, canonical, body, graph, "../")


def add_xml(parent, tag, value):
    ET.SubElement(parent, tag).text = re.sub(r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", "\ufffd", value)


def xml_bytes(root):
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def sitemap(papers, themes, base):
    root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for path in [""] + [paper["path"] for paper in papers] + [f"topics/{slug}.html" for slug in themes]:
        add_xml(ET.SubElement(root, "url"), "loc", base + path)
    return xml_bytes(root)


def feed(papers, base, title, owner):
    dates = {paper["id"]: (paper["date"] + {4: "-01-01", 7: "-01", 10: ""}[len(paper["date"])] + "T00:00:00Z")
             for paper in papers if paper["date"]}
    updated = max(dates.values(), default="1970-01-01T00:00:00Z")
    if "SOURCE_DATE_EPOCH" in os.environ:
        stamp = datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]), timezone.utc)
        updated = max(updated, stamp.isoformat(timespec="seconds").replace("+00:00", "Z"))
    root = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    add_xml(root, "id", base)
    add_xml(root, "title", title)
    add_xml(root, "updated", updated)
    ET.SubElement(root, "link", href=base, rel="alternate")
    ET.SubElement(root, "link", href=base + "feed.xml", rel="self")
    add_xml(ET.SubElement(root, "author"), "name", owner or title)
    for paper in papers:
        entry = ET.SubElement(root, "entry")
        canonical = base + paper["path"]
        add_xml(entry, "id", canonical)
        add_xml(entry, "title", paper["title"])
        add_xml(entry, "updated", dates.get(paper["id"], updated))
        if len(paper["date"]) == 10:
            add_xml(entry, "published", dates[paper["id"]])
        ET.SubElement(entry, "link", href=canonical, rel="alternate")
        for name in paper["authors"]:
            add_xml(ET.SubElement(entry, "author"), "name", display_name(name))
        if paper["abstract"]:
            add_xml(entry, "summary", paper["abstract"])
    return xml_bytes(root)


def markdown(value):
    return re.sub(r"([\\`*_\[\]<>#|])", r"\\\1", " ".join(value.split()))


def corpus(papers, themes, base, title):
    chunks = [f"# {markdown(title)}\n\n{len(papers)} papers. [Catalog]({base}).\n"]
    for paper in papers:
        raw = paper["bibtex"]
        fence = "`" * max(3, 1 + max(map(len, re.findall(r"`+", raw)), default=0))
        lines = [f'## {markdown(paper["title"])}', "", f'- Key: {markdown(paper["id"])}',
                 f'- Catalog entry: <{base}{paper["path"]}>']
        names = "; ".join(map(display_name, paper["authors"]))
        labels = "; ".join(themes[slug][0] for slug in paper["topics"])
        for label, value in (("Authors", names), ("Date", paper["date"]), ("Venue", paper["venue"]),
                             ("DOI", paper["doi"]), ("arXiv ID", paper["arxiv_id"]), ("Themes", labels)):
            if value:
                lines.append(f"- {label}: {markdown(value)}")
        for label, field in (("Paper", "url"), ("PDF", "pdf_url"), ("Abstract source", "abstract_source")):
            if paper[field]:
                lines.append(f"- {label}: <{paper[field]}>")
        if paper["abstract"]:
            lines.extend(["", "### Abstract", "", markdown(paper["abstract"])])
        lines.extend(["", "### When to cite", "", *(f"- {markdown(item)}" for item in paper["when_to_cite"]),
                      "", f"{fence}bibtex", raw, fence, ""])
        chunks.append("\n".join(lines))
    return "\n".join(chunks)


def write_outputs(root, files):
    folders = {path.parent for path in files}
    for folder in sorted(folders | {path.parent for path in folders}, key=lambda item: (len(item.parts), str(item))):
        target = root / folder
        if target.is_symlink():
            raise ValueError(f"refusing to write through symlink: {folder}")
        target.mkdir(exist_ok=True)
    for path, payload in files.items():
        target = root / path
        content = payload.encode("utf-8") if isinstance(payload, str) else payload
        if not target.is_symlink() and target.is_file() and target.read_bytes() == content:
            continue
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix=".citation-", delete=False) as temporary:
            scratch_file = Path(temporary.name)
            try:
                temporary.write(content)
                temporary.close()
                scratch_file.chmod(0o644)
                os.replace(scratch_file, target)
            finally:
                if scratch_file.exists():
                    scratch_file.unlink()
    for folder in (Path("docs/papers"), Path("docs/topics")):
        for path in (root / folder).glob("*.html"):
            if path.relative_to(root) not in files and not path.is_symlink() and path.is_file():
                with path.open("rb") as source:
                    generated = MARKER.encode("utf-8") in source.read(256)
                if generated:
                    path.unlink()


def build(root):
    raw_bib = (root / "CITEME.bib").read_bytes()
    records, settings, themes = load_enrichment(root / "data/enriched_papers.json")
    aliases = {value.casefold(): slug for slug, (name, _) in themes.items() for value in (slug, name)}
    if any(aliases[slug] != slug or aliases[name.casefold()] != slug for slug, (name, _) in themes.items()):
        raise ValueError("theme names and slugs must be unambiguous")
    registry = set()
    entries = sorted(BibTeX(raw_bib.decode("utf-8-sig")).entries(), key=lambda entry: entry[0])
    papers = [normalize(entry, records.get(entry[0], {}), aliases, registry) for entry in entries]
    if not papers:
        raise ValueError("CITEME.bib contains no entries")
    papers.sort(key=lambda paper: (paper["title"].casefold(), paper["id"]))
    papers.sort(key=lambda paper: paper["date"], reverse=True)
    base = public_url(os.environ.get("SITE_URL") or DEFAULT_URL)
    if not base or "?" in base or "#" in base:
        raise ValueError("SITE_URL must be an absolute HTTP(S) website URL without a query or fragment")
    base = base.rstrip("/") + "/"
    owner, people = catalog_people(papers, settings, base)
    title = string(settings.get("site_title")) or (f"{owner} — Publications" if owner else "Publication bibliography")
    outputs = {Path("docs/index.html"): index_page(papers, themes, base, title, owner, people),
               Path("docs/sitemap.xml"): sitemap(papers, themes, base),
               Path("docs/feed.xml"): feed(papers, base, title, owner),
               Path("docs/CITEME.bib"): raw_bib,
               Path("docs/llms-full.txt"): corpus(papers, themes, base, title)}
    for filename, content in exports(papers).items():
        outputs[Path("exports") / filename] = content
        outputs[Path("docs/exports") / filename] = content
    for paper in papers:
        outputs[Path("docs") / paper["path"]] = article_page(paper, themes, base, owner)
    for slug, (name, description) in themes.items():
        members = [paper for paper in papers if slug in paper["topics"]]
        outputs[Path(f"docs/topics/{slug}.html")] = topic_page(slug, name, description, members, themes, base)
    write_outputs(root, outputs)
    return len(papers), len(themes)


def main():
    try:
        papers, themes = build(Path(__file__).resolve().parents[1])
    except (OSError, ValueError, OverflowError) as error:
        print(f"build_site: {error}", file=sys.stderr)
        return 1
    print(f"Built {papers} paper pages, {themes} topic pages, and {len(EXPORTS)} exports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
