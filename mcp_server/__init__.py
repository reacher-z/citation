"""Zero-dependency MCP server and CLI for Yuxuan Zhang's research citation corpus."""

from __future__ import annotations

__version__ = "1.0.0"
SERVER_NAME = "yuxuan-citation-hub"

from .data_loader import CitationCorpus, Paper, load_corpus

__all__ = [
    "__version__",
    "SERVER_NAME",
    "CitationCorpus",
    "Paper",
    "load_corpus",
]
