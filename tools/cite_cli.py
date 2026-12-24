#!/usr/bin/env python3
"""Query, validate, and export a local citation catalog."""

import argparse
import json
import re
import sys
from bisect import bisect_left
from collections import Counter
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from urllib.parse import unquote, urlsplit


DIRECTIVE = re.compile(r"(?<![\w\\])@[a-zA-Z][\w-]*|%[^\n]*")
TOKEN = re.compile(r'[^\s"{}(),=#%\\]+')
NAME = re.compile(r"[a-zA-Z_][a-zA-Z0-9_.:+/-]*")
SPACE = re.compile(r"(?:\s|%[^\n]*)*")
MONTHS = {name[:3].lower(): name for name in (
    "January February March April May June July August September October November December".split()
)}


class BibParser:
    """Scan balanced BibTeX values without losing source text or line numbers."""

    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.line_breaks = [match.start() for match in re.finditer("\n", text)]
        self.strings = MONTHS.copy()
        self.errors = []

    def line(self, pos):
        return bisect_left(self.line_breaks, pos) + 1

    def take(self, char):
        self.pos = SPACE.match(self.text, self.pos).end()
        if self.text.startswith(char, self.pos):
            self.pos += 1
            return True
        return False

    def require(self, char):
        if not self.take(char):
            raise ValueError(f"expected {char!r}")

    def token(self, pattern, label):
        self.pos = SPACE.match(self.text, self.pos).end()
        match = pattern.match(self.text, self.pos)
        if not match:
            raise ValueError(f"expected {label}")
        self.pos = match.end()
        return match.group()

    def group(self, opener):
        start = self.pos
        closing = {"{": "}", "(": ")", '"': '"'}
        stack = [closing[opener]]
        while self.pos < len(self.text):
            char = self.text[self.pos]
            self.pos += 1
            if char == "\\":
                self.pos += 1
            elif char == stack[-1]:
                stack.pop()
                if not stack:
                    return self.text[start:self.pos - 1]
            elif char == "{" or (char == "(" and stack[-1] == ")"):
                stack.append(closing[char])
            elif char == "}":
                raise ValueError("unmatched '}'")
        raise ValueError(f"unclosed {opener!r} group beginning on line {self.line(start)}")

    def value(self):
        parts = []
        while True:
            if self.take("{"):
                parts.append(self.group("{"))
            elif self.take('"'):
                parts.append(self.group('"'))
            else:
                token = self.token(TOKEN, "a field value")
                if not (NAME.fullmatch(token) or re.fullmatch(r"[0-9]+", token)):
                    raise ValueError(f"invalid bare field value {token!r}")
                parts.append(self.strings.get(token.casefold(), token))
            if not self.take("#"):
                return "".join(parts)

    def assignment(self):
        name = self.token(NAME, "a field name").casefold()
        self.require("=")
        return name, self.value()

    def entry(self, kind, start):
        opener = "{" if self.take("{") else "("
        if opener == "(":
            self.require("(")
        end = "}" if opener == "{" else ")"
        if kind == "comment":
            self.group(opener)
            return None
        if kind in {"string", "preamble"}:
            if kind == "string":
                name, value = self.assignment()
                self.strings[name] = value
            else:
                self.value()
            self.take(",")
            self.require(end)
            return None

        key = self.token(TOKEN, "a citation key")
        fields = {}
        if not self.take(end):
            self.require(",")
            while not self.take(end):
                name, value = self.assignment()
                if name in fields:
                    self.errors.append(f"{self.line(start)}: {key}: duplicate field {name!r}")
                fields[name] = value
                if self.take(end):
                    break
                self.require(",")
        return Paper(key, kind, fields, self.text[start:self.pos], self.line(start))

    def parse(self):
        papers = []
        while match := DIRECTIVE.search(self.text, self.pos):
            self.pos = match.end()
            if match.group().startswith("%"):
                continue
            try:
                paper = self.entry(match.group()[1:].casefold(), match.start())
            except ValueError as error:
                self.errors.append(f"{self.line(match.start())}: {error}")
                self.pos = match.end()
            else:
                if paper is not None:
                    papers.append(paper)
        return papers, self.errors


def plain(value):
    return " ".join(re.sub(r"(?<!\\)[{}]", "", value).split())


def arxiv_url(value):
    try:
        url = urlsplit(value)
        host = url.hostname or ""
    except ValueError:
        return None
    if url.scheme in {"http", "https"} and (host == "arxiv.org" or host.endswith(".arxiv.org")):
        match = re.fullmatch(r"/(?:abs|pdf|html|format)(?:/(.*?)(?:\.pdf)?/?)?", unquote(url.path))
        if match:
            return match[1] or ""
    return None


def arxiv_id(value):
    token = plain(value)
    token = arxiv_url(token) or re.sub(
        r"^(?:arxiv\s*:\s*|(?:https?://doi\.org/)?10\.48550/arxiv\.)", "", token, flags=re.I
    )
    base = re.sub(r"v[1-9][0-9]*$", "", token, flags=re.I)
    modern = re.fullmatch(r"([0-9]{2})(0[1-9]|1[0-2])\.([0-9]{4,5})", base)
    if modern:
        date = int(modern[1] + modern[2])
        expected_digits = 4 if date < 1501 else 5
        if date >= 704 and len(modern[3]) == expected_digits and int(modern[3]):
            return base
    legacy = re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)?/([0-9]{2})(0[1-9]|1[0-2])([0-9]{3})", base, re.I)
    if legacy:
        date = int(legacy[1] + legacy[2])
        if (9107 <= date <= 9912 or date <= 703) and int(legacy[3]):
            return base.casefold()
    return None


def arxiv_fields(fields):
    explicit = [(name, fields[name]) for name in ("arxiv_id", "arxivid", "arxiv") if name in fields]
    yield from explicit
    eprint = plain(fields.get("eprint", ""))
    prefix = plain(fields.get("archiveprefix") or fields.get("eprinttype", "")).casefold()
    if prefix == "arxiv" and (eprint or not explicit):
        yield "eprint", eprint
    elif not prefix and (arxiv_id(eprint) or arxiv_url(eprint) is not None or re.match(
        r"^(?:arxiv\s*:|[0-9]{4}\.|[a-z][a-z0-9.-]*/[0-9]{6,})", eprint, re.I
    )):
        yield "eprint", eprint
    url_id = arxiv_url(plain(fields.get("url", "")))
    if url_id is not None:
        yield "url", url_id
    doi = plain(fields.get("doi", ""))
    if re.match(r"^(?:https?://doi\.org/)?10\.48550/arxiv\.", doi, re.I):
        yield "doi", doi
    journal = re.search(r"\barxiv\s*:\s*([^\s,;{}]*)", plain(fields.get("journal", "")), re.I)
    if journal:
        yield "journal", journal[1].rstrip(".")


def slug(value):
    return re.sub(r"[\W_]+", "-", value.casefold()).strip("-")


def topics_from(mapping):
    topics = set()
    for name in ("topic", "topics", "keywords", "tags"):
        values = mapping.get(name, [])
        if isinstance(values, str):
            values = re.split(r"[,;]", plain(values))
        if isinstance(values, list):
            topics.update(slug(value) for value in values if isinstance(value, str))
    return topics - {""}


def bib_value(value):
    wrapped = "{" + value + "}"
    parser = BibParser(wrapped)
    parser.pos = 1
    try:
        parser.group("{")
        if parser.pos == len(wrapped):
            return wrapped
    except ValueError:
        pass
    return "{" + re.sub(r"\\[\s\S]|[{}\\]", lambda match: match[0] if len(match[0]) == 2 else "\\" + match[0], value) + "}"


@dataclass
class Paper:
    key: str
    kind: str
    fields: dict[str, str]
    bibtex: str
    line: int = 0
    topics: set[str] = field(default_factory=set)

    def __post_init__(self):
        self.topics.update(topics_from(self.fields))

    @cached_property
    def arxiv(self):
        return next((identifier for _, value in arxiv_fields(self.fields) if (identifier := arxiv_id(value))), None)

    def record(self):
        return {**self.fields, "key": self.key, "type": self.kind, "arxiv_id": self.arxiv,
                "topics": sorted(self.topics)}

    def as_bibtex(self):
        if self.bibtex:
            return self.bibtex
        fields = {name: value for name, value in self.fields.items() if NAME.fullmatch(name)}
        if self.arxiv and not fields.get("eprint"):
            fields.update(eprint=self.arxiv, archiveprefix="arXiv")
        return "\n".join([f"@{self.kind}{{{self.key},", *(
            f"  {name} = {bib_value(value)}," for name, value in fields.items()
        ), "}"])


BIB_FIELDS = set("abstract address archiveprefix arxiv arxiv_id arxivid author booktitle doi edition editor "
                 "eprint eprinttype institution isbn issn journal keywords month note number pages publisher "
                 "school series title url volume year".split())


def read_paper_index(path):
    try:
        rows = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as error:
        raise ValueError(f"{path}: {error}") from error
    if isinstance(rows, dict):
        rows = rows.get("papers")
    if not isinstance(rows, list):
        raise ValueError(f"{path}: expected a paper array or an object with a 'papers' array")
    for number, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"{path}: paper {number} must be an object")
        key = row.get("key") or row.get("bibtex_key") or row.get("citation_key") or row.get("id")
        if not isinstance(key, str) or not TOKEN.fullmatch(key):
            raise ValueError(f"{path}: paper {number} has no valid citation key")
        kind = row.get("type", "misc")
        kind = kind.casefold() if isinstance(kind, str) and re.fullmatch(r"[a-zA-Z][\w-]*", kind) else "misc"
        nested = row.get("fields", {})
        fields = {**nested, **row} if isinstance(nested, dict) else row
        metadata = {name: str(value) for name, value in fields.items()
                    if name in BIB_FIELDS and type(value) in {str, int}}
        authors = fields.get("authors", fields.get("author"))
        if not metadata.get("author"):
            if isinstance(authors, list):
                metadata["author"] = " and ".join(name for name in authors if isinstance(name, str))
            elif isinstance(authors, str):
                metadata["author"] = authors
        raw = row.get("bibtex")
        yield Paper(key, kind, metadata, raw if isinstance(raw, str) else "", topics=topics_from(fields))


@dataclass
class Catalog:
    papers: list[Paper]
    source: str | None

    def search(self, query, limit=None):
        terms = query.casefold().split()
        identifier = arxiv_id(query)
        records = []
        for paper in self.papers:
            text = " ".join([paper.key, paper.kind, paper.arxiv or "", *sorted(paper.topics),
                             *(plain(value) for value in paper.fields.values())]).casefold()
            if (identifier and paper.arxiv == identifier) or all(term in text for term in terms):
                records.append(paper.record())
                if len(records) == limit:
                    break
        return records

    def get(self, query):
        exact = next((paper for paper in self.papers if paper.key == query), None)
        if exact is not None:
            return exact
        key = query.casefold()
        identifier = arxiv_id(query)
        return next((paper for paper in self.papers if paper.key.casefold() == key
                     or (identifier is not None and paper.arxiv == identifier)), None)

    def topic(self, query):
        topic = slug(query)
        return [paper.record() for paper in self.papers if topic in paper.topics]

    def list_topics(self):
        counts = Counter(topic for paper in self.papers for topic in paper.topics)
        return [{"slug": topic, "count": count} for topic, count in sorted(counts.items())]


def source_options(parser):
    parser.add_argument("--bib", type=Path, metavar="PATH", help="BibTeX source (default: CITEME.bib)")
    parser.add_argument("--papers", type=Path, metavar="PATH",
                        help="JSON index (default: exports/papers.json; alone selects JSON only)")


def default_root():
    cwd = Path.cwd()
    if (cwd / "CITEME.bib").is_file() or (cwd / "exports/papers.json").is_file():
        return cwd
    root = Path(__file__).resolve().parent.parent
    return root if (root / "CITEME.bib").is_file() or (root / "exports/papers.json").is_file() else cwd


def load_catalog(bib=None, index=None):
    if bib is not None or index is None:
        root = bib.parent if bib is not None else default_root()
        bib_path, index_path = bib or root / "CITEME.bib", index or root / "exports/papers.json"
    else:
        bib_path, index_path = None, index
    source = None
    papers = []
    if bib_path is not None and (bib is not None or bib_path.exists()):
        source = bib_path.read_text(encoding="utf-8-sig")
        papers, errors = BibParser(source).parse()
        if errors:
            raise ValueError(f"{bib_path}:{errors[0]} (run verify for all issues)")
    if index is not None or index_path.exists():
        indexed = list(read_paper_index(index_path))
        if source is None:
            papers = indexed
        else:
            lookup = {paper.key.casefold(): paper for paper in indexed}
            for paper in papers:
                if match := lookup.get(paper.key.casefold()):
                    paper.topics.update(match.topics)
                    for name, value in match.fields.items():
                        paper.fields.setdefault(name, value)
    elif source is None:
        raise ValueError(f"no citation data found (looked for {bib_path} and {index_path})")
    return Catalog(papers, source)


def verify(path):
    papers, errors = BibParser(path.read_text(encoding="utf-8-sig")).parse()
    if not papers and not errors:
        errors.append("no BibTeX entries found")
    seen = {}
    for paper in papers:
        label = f"{paper.line}: {paper.key}"
        key = paper.key.casefold()
        if previous := seen.get(key):
            errors.append(f"{label}: duplicate key (first defined on line {previous})")
        else:
            seen[key] = paper.line
        for name in ("year", "title"):
            if not plain(paper.fields.get(name, "")):
                errors.append(f"{label}: missing {name}")
        for name, value in arxiv_fields(paper.fields):
            if not arxiv_id(value):
                errors.append(f"{label}: invalid arXiv ID in {name}: {value!r}")
    return len(papers), errors


def split_outside_groups(value, separator):
    depth = start = 0
    for match in re.finditer(r"\\.|[{}]|" + separator, value, re.I):
        if match[0] == "{":
            depth += 1
        elif match[0] == "}":
            depth -= 1
        elif depth == 0 and not match[0].startswith("\\"):
            yield value[start:match.start()].strip()
            start = match.end()
    yield value[start:].strip()


def contributor(value):
    parts = list(split_outside_groups(value, ","))
    if len(parts) == 1:
        words = list(split_outside_groups(value, r"\s+"))
        if len(words) == 1 and value.startswith("{") and value.endswith("}"):
            return {"literal": plain(value)}
        family_start = next((idx for idx, word in enumerate(words[:-1]) if word and word[0].islower()), len(words) - 1)
        parts = [" ".join(words[family_start:]), " ".join(words[:family_start])]
    name = {"family": plain(parts[0])}
    if given := plain(parts[-1]):
        name["given"] = given
    if len(parts) > 2 and (suffix := plain(parts[1])):
        name["suffix"] = suffix
    return name


CSL_TYPES = {"article": "article-journal", "inproceedings": "paper-conference", "conference": "paper-conference",
             "proceedings": "book", "book": "book", "booklet": "pamphlet", "inbook": "chapter",
             "incollection": "chapter", "phdthesis": "thesis", "mastersthesis": "thesis", "thesis": "thesis",
             "techreport": "report", "report": "report", "unpublished": "manuscript", "online": "webpage"}


def csl(paper):
    fields = paper.fields
    entry = {"id": paper.key, "type": CSL_TYPES.get(paper.kind, "document")}
    for source, target in (("title", "title"), ("journal", "container-title"), ("booktitle", "container-title"),
                           ("doi", "DOI"), ("url", "URL"), ("pages", "page"), ("publisher", "publisher"),
                           ("volume", "volume"), ("number", "issue"), ("isbn", "ISBN"), ("issn", "ISSN")):
        if value := plain(fields.get(source, "")):
            entry[target] = value
    for role in ("author", "editor"):
        names = [contributor(name) for name in split_outside_groups(fields.get(role, ""), r"\s+and\s+") if plain(name)]
        if names:
            entry[role] = names
    if re.fullmatch(r"[0-9]{4}", year := plain(fields.get("year", ""))):
        entry["issued"] = {"date-parts": [[int(year)]]}
    if paper.arxiv:
        entry.setdefault("URL", "https://arxiv.org/abs/" + paper.arxiv)
    return entry


RIS_TYPES = {"article-journal": "JOUR", "paper-conference": "CPAPER", "book": "BOOK", "chapter": "CHAP",
             "thesis": "THES", "report": "RPRT", "manuscript": "UNPB", "webpage": "ELEC"}


def ris(paper):
    entry = csl(paper)
    lines = [f"TY  - {RIS_TYPES.get(entry['type'], 'GEN')}", f"ID  - {entry['id']}"]
    for name, tag in (("title", "TI"), ("container-title", "T2"), ("volume", "VL"), ("issue", "IS"),
                      ("publisher", "PB"), ("DOI", "DO"), ("URL", "UR"), ("ISBN", "SN"), ("ISSN", "SN")):
        if value := entry.get(name):
            lines.append(f"{tag}  - {value}")
    for role, tag in (("author", "AU"), ("editor", "ED")):
        for name in entry.get(role, []):
            value = name.get("literal") or ", ".join(name[part] for part in ("family", "given", "suffix") if part in name)
            lines.append(f"{tag}  - {value}")
    if issued := entry.get("issued"):
        lines.append(f"PY  - {issued['date-parts'][0][0]}")
    if pages := entry.get("page"):
        lines.extend(f"{tag}  - {value}" for tag, value in zip(("SP", "EP"), re.split(r"\s*[-–]+\s*", pages, maxsplit=1)))
    return "\n".join([*lines, "ER  - ", ""])


def export(catalog, output_format):
    if output_format == "bib":
        if catalog.source is not None:
            sys.stdout.write(catalog.source)
        else:
            for paper in catalog.papers:
                print(paper.as_bibtex(), end="\n\n")
    elif output_format in {"json", "csl"}:
        format_paper = csl if output_format == "csl" else Paper.record
        print(json.dumps([format_paper(paper) for paper in catalog.papers], ensure_ascii=False, indent=2))
    else:
        for paper in catalog.papers:
            if output_format == "jsonl":
                print(json.dumps(paper.record(), ensure_ascii=False))
            else:
                print(ris(paper))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source_options(parser)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("search", help="search titles, authors, identifiers, and other fields").add_argument("query")
    commands.add_parser("get", help="print one BibTeX entry").add_argument("key_or_arxiv")
    commands.add_parser("topic", help="list papers for one topic slug").add_argument("slug")
    commands.add_parser("verify", help="check local BibTeX syntax and metadata (no network access)")
    commands.add_parser("export", help="export the catalog").add_argument(
        "--format", choices=("bib", "json", "jsonl", "csl", "ris"), required=True
    )
    args = parser.parse_args(argv)
    try:
        if args.command == "verify":
            if args.bib is None and args.papers is not None:
                parser.error("verify requires a BibTeX source; specify --bib")
            path = args.bib or default_root() / "CITEME.bib"
            count, errors = verify(path)
            if errors:
                for error in errors:
                    print(f"{path}:{error}", file=sys.stderr)
                return 1
            print(f"Verified {count} entries in {path}.")
            return 0
        catalog = load_catalog(args.bib, args.papers)
        if args.command == "get":
            if paper := catalog.get(args.key_or_arxiv):
                print(paper.as_bibtex())
            else:
                print(f"not found: {args.key_or_arxiv}", file=sys.stderr)
                return 1
        elif args.command == "export":
            export(catalog, args.format)
        else:
            records = catalog.search(args.query) if args.command == "search" else catalog.topic(args.slug)
            print(json.dumps(records, ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())
