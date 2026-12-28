"""Apply checked link availability to live views without editing archived records."""

from __future__ import annotations

from typing import Any


# On 2026-12-28 both the current and versioned HTML endpoints returned 404,
# and neither abstract page offered a rendered version. Keep the DOI, abstract
# and PDF intact. Check these again when a new version of either paper appears.
UNAVAILABLE_ARXIV_HTML = {
    ("2611.03634", "v1"),  # https://arxiv.org/abs/2611.03634
    ("2610.02488", "v2"),  # https://arxiv.org/abs/2610.02488
}


def live_record(paper: dict[str, Any]) -> dict[str, Any]:
    """Retain the snapshot's fields unless the rendered link is known to be unavailable."""
    identifier = paper.get("arxiv_id")
    version = paper.get("arxiv_version") or ""
    if (identifier, version) not in UNAVAILABLE_ARXIV_HTML:
        return paper
    missing = {f"https://arxiv.org/html/{identifier}", f"https://arxiv.org/html/{identifier}{version}"}
    if paper.get("html_url") not in missing:
        return paper
    result = {**paper, "html_url": ""}
    if "same_as" in paper:
        result["same_as"] = [link for link in paper["same_as"] if link not in missing]
    return result
