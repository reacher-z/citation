"""Command-line interface for Yuxuan Zhang's research citation corpus.

Usage:
  yuxuan-cite search <query> [--topic TOPIC] [--year YEAR] [--limit N] [--json]
  yuxuan-cite bib <citekey...> [--enriched]
  yuxuan-cite show <citekey> [--json]
  yuxuan-cite topics [--json]
  yuxuan-cite stats [--json]
  yuxuan-cite export --format bib|json|md [--enriched] [--output PATH]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    __package__ = "mcp_server"

from . import SERVER_NAME, __version__
from .data_loader import CitationCorpus, Paper, load_corpus


def _format_authors(paper: Paper, max_authors: int = 4) -> str:
    if not paper.authors:
        return paper.authors_bib or "Unknown"
    if len(paper.authors) <= max_authors:
        return ", ".join(paper.authors)
    return f"{', '.join(paper.authors[:max_authors])}, et al."


def _cmd_search(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    query = " ".join(args.query).strip()
    hits = corpus.search(
        query=query,
        topic=args.topic,
        year=args.year,
        limit=args.limit,
    )
    if args.json:
        payload = {
            "query": query,
            "topic": args.topic or None,
            "year": args.year or None,
            "count": len(hits),
            "results": [
                {
                    "score": score,
                    **paper.to_dict(include_bibtex=False, include_abstract=False),
                }
                for paper, score in hits
            ],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not hits:
        print("No matching papers found.")
        return 0

    for rank, (paper, score) in enumerate(hits, start=1):
        yr = str(paper.year) if paper.year is not None else "n.d."
        print(f"{rank:2d}. [{paper.citekey}] ({yr}) {paper.title}  [score={score:.2f}]")
        print(f"    Authors: {_format_authors(paper)}")
        venue_line = paper.venue or "Unknown venue"
        if paper.abs_url:
            venue_line += f" | {paper.abstract_label}: {paper.abs_url}"
        print(f"    Venue:   {venue_line}")
        if paper.project_urls:
            print(f"    Links:   {', '.join(paper.project_urls)}")
        if paper.topics:
            print(f"    Topics:  {', '.join(paper.topics)}")
        if paper.tldr:
            print(f"    TL;DR:   {paper.tldr}")
        print()
    return 0


def _cmd_bib(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    bib_text, missing = corpus.get_bibtex(args.citekeys, enriched=args.enriched)
    if bib_text:
        print(bib_text)
    if missing:
        for key in missing:
            sugg = corpus.suggest_citekeys(key, n=3)
            hint = f" (did you mean: {', '.join(sugg)}?)" if sugg else ""
            print(f"Error: citekey '{key}' not found.{hint}", file=sys.stderr)
        return 1
    return 0


def _cmd_show(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    paper = corpus.get_paper(args.citekey)
    if paper is None:
        sugg = corpus.suggest_citekeys(args.citekey, n=5)
        hint = f" Did you mean: {', '.join(sugg)}?" if sugg else ""
        print(f"Error: citekey '{args.citekey}' not found.{hint}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(paper.to_dict(include_bibtex=True, include_abstract=True), indent=2, ensure_ascii=False))
        return 0

    yr = str(paper.year) if paper.year is not None else "n.d."
    print(f"{paper.title}")
    print(f"Citekey:  {paper.citekey} ({yr}, {paper.entry_type})")
    print(f"Authors:  {', '.join(paper.authors)}")
    print(f"Venue:    {paper.venue}")
    if paper.abs_url:
        print(f"{paper.abstract_label}: {paper.abs_url}")
    if paper.pdf_url:
        print(f"PDF:      {paper.pdf_url}")
    if paper.project_urls:
        print(f"Links:    {', '.join(paper.project_urls)}")
    if paper.topics:
        print(f"Topics:   {', '.join(paper.topics)}")
    if paper.abstract:
        print(f"\nAbstract:\n{paper.abstract}")
    print(f"\nBibTeX:\n{paper.bibtex}")
    return 0


def _cmd_topics(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    topics = corpus.list_topics()
    if args.json:
        print(json.dumps({"count": len(topics), "topics": topics}, indent=2, ensure_ascii=False))
        return 0

    print(f"Topics ({len(topics)} total across {len(corpus.papers)} papers):\n")
    for item in topics:
        samples = ", ".join(item["sample_citekeys"][:5])
        print(f"  - {item['topic']} ({item['count']}): {samples}")
    return 0


def _cmd_stats(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    stats = corpus.get_corpus_stats()
    if args.json:
        print(json.dumps(stats, indent=2, ensure_ascii=False))
        return 0

    yr_min = stats["year_range"]["min"]
    yr_max = stats["year_range"]["max"]
    print(f"Yuxuan Zhang Citation Corpus ({SERVER_NAME} v{__version__})")
    print(f"  Source:             {stats['source']}")
    print(f"  Total papers:       {stats['total_papers']}")
    print(f"  Year range:         {yr_min}–{yr_max}")
    print(f"  First-author count: {stats['first_author_count']}")
    print(f"  arXiv matched:      {stats['arxiv_matched']}")
    print(f"  With project URLs:  {stats['with_project_or_code_urls']}")
    print("\nPapers by year:")
    for yr, cnt in stats["papers_by_year"].items():
        print(f"  {yr:>11s}: {cnt}")
    print("\nTop topics:")
    for topic, cnt in list(stats["papers_by_topic"].items())[:10]:
        print(f"  {cnt:3d}  {topic}")
    return 0


def _cmd_export(corpus: CitationCorpus, args: argparse.Namespace) -> int:
    fmt = args.format
    if fmt == "bib":
        content = corpus.export_bibtex(enriched=args.enriched)
    elif fmt == "json":
        content = corpus.get_papers_json() + "\n"
    elif fmt == "md":
        content = corpus.get_llms_full()
        if not content.endswith("\n"):
            content += "\n"
    else:
        print(f"Unsupported export format: {fmt}", file=sys.stderr)
        return 2

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(content.encode("utf-8"))
        print(f"Exported {len(corpus.papers)} papers ({fmt}) to {out_path}", file=sys.stderr)
    else:
        sys.stdout.write(content)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="yuxuan-cite",
        description="Search, verify, and export citations from Yuxuan Zhang's AI research corpus.",
    )
    parser.add_argument(
        "--data-path",
        default=None,
        help="Path to local papers.json, raw_metadata.json, or CITEME.bib.",
    )
    parser.add_argument(
        "--remote",
        action="store_true",
        help="Prefer fetching the latest corpus from yuxuan.world/citation.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"{SERVER_NAME} {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # search
    p_search = subparsers.add_parser("search", help="Search papers using BM25 token-weighted ranking.")
    p_search.add_argument("query", nargs="*", help="Search query terms (leave empty to browse by topic/year).")
    p_search.add_argument("--topic", default="", help="Filter by topic or category substring.")
    p_search.add_argument("--year", type=int, default=0, help="Filter by publication year.")
    p_search.add_argument("--limit", type=int, default=10, help="Maximum results to return (default: 10).")
    p_search.add_argument("--json", action="store_true", help="Output structured JSON.")
    p_search.set_defaults(func=_cmd_search)

    # bib
    p_bib = subparsers.add_parser("bib", help="Print BibTeX for one or more citekeys.")
    p_bib.add_argument("citekeys", nargs="+", help="One or more BibTeX citekeys.")
    p_bib.add_argument("--enriched", action="store_true", help="Include URL, eprint, primaryClass, and note fields.")
    p_bib.set_defaults(func=_cmd_bib)

    # show
    p_show = subparsers.add_parser("show", help="Display complete metadata and BibTeX for one citekey.")
    p_show.add_argument("citekey", help="Exact BibTeX citekey.")
    p_show.add_argument("--json", action="store_true", help="Output structured JSON.")
    p_show.set_defaults(func=_cmd_show)

    # topics
    p_topics = subparsers.add_parser("topics", help="List all corpus topics and paper counts.")
    p_topics.add_argument("--json", action="store_true", help="Output structured JSON.")
    p_topics.set_defaults(func=_cmd_topics)

    # stats
    p_stats = subparsers.add_parser("stats", help="Display corpus summary statistics.")
    p_stats.add_argument("--json", action="store_true", help="Output structured JSON.")
    p_stats.set_defaults(func=_cmd_stats)

    # export
    p_export = subparsers.add_parser("export", help="Export the full corpus as bib, json, or md.")
    p_export.add_argument(
        "--format",
        required=True,
        choices=("bib", "json", "md"),
        help="Output format: bib, json, or md.",
    )
    p_export.add_argument(
        "--enriched",
        action="store_true",
        help="For --format bib, include enriched URL/eprint/note fields.",
    )
    p_export.add_argument(
        "--output",
        default=None,
        help="Write export to a file instead of stdout.",
    )
    p_export.set_defaults(func=_cmd_export)

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    """Entry point for ``python3 -m mcp_server.cli`` and ``yuxuan-cite``."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        corpus = load_corpus(data_path=args.data_path, remote=args.remote)
    except Exception as exc:
        print(f"Error loading citation corpus: {exc}", file=sys.stderr)
        return 1
    return int(args.func(corpus, args))


if __name__ == "__main__":
    raise SystemExit(main())
