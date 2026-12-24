#!/usr/bin/env python3
"""Multi-platform internet seeding, archival, and live discoverability verifier.

Safely defaults to DRY-RUN mode. Pass ``--execute`` to perform live network
archival / indexing submissions after the GitHub repository and GitHub Pages
are public.

Supported modules:
  --gist         Create or update a public GitHub Gist mirror of CITEME.bib + llms-full.txt
  --swh          Submit GitHub repo to Software Heritage Save Code Now (The Stack v2 pipeline)
  --wayback      Submit canonical repo & GitHub Pages URLs to Internet Archive Wayback Machine
  --indexnow     Submit all sitemap URLs to IndexNow (Bing -> ChatGPT Search / Copilot / Perplexity)
  --verify-live  Verify live HTTP 200 status across GitHub Pages, raw endpoints & Common Crawl CDX
  --all          Run all of the above in safe order

Usage:
  python3 ops/seed_internet.py --all                 # Dry-run preview
  python3 ops/seed_internet.py --all --execute       # Execute live seeding
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/reacher-z/citation"
SITE_URL = "https://yuxuan.world/citation"
INDEXNOW_HOST = "yuxuan.world"
INDEXNOW_KEY = "8f4c2e9a7b1d406e93a5c8f2b6d1e4a7"
USER_AGENT = "reacher-z-citation-seeder/1.0 (+https://yuxuan.world/citation/)"


def http_request(
    url: str,
    *,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 25,
) -> tuple[int, str]:
    req_headers = {"User-Agent": USER_AGENT}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(4096).decode("utf-8", errors="replace")
            return resp.status, body
    except urllib.error.HTTPError as exc:
        body = exc.read(2048).decode("utf-8", errors="replace")
        return exc.code, body
    except Exception as exc:
        return 0, str(exc)


def collect_sitemap_urls() -> list[str]:
    sitemap_path = REPO_ROOT / "docs" / "sitemap.xml"
    if not sitemap_path.exists():
        return [
            f"{SITE_URL}/",
            f"{SITE_URL}/llms.txt",
            f"{SITE_URL}/llms-full.txt",
            f"{SITE_URL}/CITEME.bib",
            f"{SITE_URL}/api/v1/papers.json",
            f"{SITE_URL}/feed.xml",
            f"{SITE_URL}/rss.xml",
        ]
    root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [el.text.strip() for el in root.findall("sm:url/sm:loc", ns) if el.text]
    return urls


def run_gist(execute: bool) -> dict[str, str]:
    print("\n=== [1] Public GitHub Gist Mirror ===")
    files = [
        REPO_ROOT / "CITEME.bib",
        REPO_ROOT / "llms.txt",
        REPO_ROOT / "llms-full.txt",
    ]
    existing = [str(p) for p in files if p.exists()]
    desc = (
        "Yuxuan Zhang (reacher-z) Research Bibliography & Agent-Ready Citation Hub "
        "— Canonical CITEME.bib + llms.txt + llms-full.txt (50 verified papers, 2021-2026) "
        "| https://yuxuan.world/citation/"
    )
    if not execute:
        print(f"[DRY-RUN] Would create/update public Gist with: {existing}")
        return {"status": "dry-run"}

    # Check if a citation mirror gist already exists to avoid duplicates
    chk = subprocess.run(
        ["gh", "gist", "list", "--public", "--limit", "50"],
        capture_output=True,
        text=True,
        check=False,
    )
    existing_gist_id = None
    for line in chk.stdout.splitlines():
        if "CITEME.bib" in line or "yuxuan.world/citation" in line or "reacher-z.github.io/citation" in line or "Research Bibliography & Agent-Ready Citation Hub" in line:
            existing_gist_id = line.split("\t")[0].strip()
            break

    if existing_gist_id:
        print(f"[INFO] Found existing public Gist {existing_gist_id}; updating files...")
        for fpath in existing:
            r = subprocess.run(
                ["gh", "gist", "edit", existing_gist_id, "-a", fpath],
                capture_output=True,
                text=True,
                check=False,
            )
            if r.returncode != 0:
                print(f"[WARN] Failed updating {fpath}: {r.stderr.strip()}")
        url = f"https://gist.github.com/reacher-z/{existing_gist_id}"
        print(f"[OK] Updated public Gist: {url}")
        return {"status": "updated", "url": url}

    cmd = ["gh", "gist", "create", "--public", "--desc", desc, *existing]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode == 0:
        url = res.stdout.strip().splitlines()[-1]
        print(f"[OK] Created public Gist: {url}")
        return {"status": "created", "url": url}
    print(f"[ERR] gh gist create failed: {res.stderr.strip()}")
    return {"status": "error", "detail": res.stderr.strip()}


def run_swh(execute: bool) -> dict[str, object]:
    print("\n=== [2] Software Heritage Save Code Now (The Stack v2 Pipeline) ===")
    targets = [
        REPO_URL,
        "https://github.com/reacher-z/Awesome-CUA",
        "https://github.com/reacher-z/HarnessBench",
        "https://github.com/reacher-z/vidground",
    ]
    results = {}
    for repo in targets:
        api_url = f"https://archive.softwareheritage.org/api/1/origin/save/git/url/{repo}/"
        if not execute:
            print(f"[DRY-RUN] POST {api_url}")
            results[repo] = "dry-run"
            continue
        status, body = http_request(
            api_url,
            method="POST",
            data=b"",
            headers={"Accept": "application/json"},
            timeout=25,
        )
        print(f"[SWH] {repo} -> HTTP {status} | {body[:180]}")
        results[repo] = {"http": status, "body": body[:240]}
        time.sleep(1.5)
    return results


def run_indexnow(execute: bool) -> dict[str, object]:
    print("\n=== [3] IndexNow Submission (Bing -> ChatGPT Search / Copilot / Perplexity) ===")
    urls = collect_sitemap_urls()
    payload = {
        "host": INDEXNOW_HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": f"{SITE_URL}/{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }
    if not execute:
        print(f"[DRY-RUN] Would POST {len(urls)} URLs to https://api.indexnow.org/indexnow")
        return {"status": "dry-run", "url_count": len(urls)}

    raw = json.dumps(payload).encode("utf-8")
    status, body = http_request(
        "https://api.indexnow.org/indexnow",
        method="POST",
        data=raw,
        headers={"Content-Type": "application/json; charset=utf-8"},
        timeout=25,
    )
    print(f"[IndexNow] Submitted {len(urls)} URLs -> HTTP {status} | {body[:200]}")
    return {"http": status, "url_count": len(urls), "body": body[:240]}


def run_wayback(execute: bool, max_urls: int = 12) -> dict[str, object]:
    print("\n=== [4] Internet Archive Wayback Machine Save Page Now ===")
    priority_urls = [
        f"{SITE_URL}/",
        f"{SITE_URL}/CITEME.bib",
        f"{SITE_URL}/llms.txt",
        f"{SITE_URL}/llms-full.txt",
        f"{SITE_URL}/api/v1/papers.json",
        f"{SITE_URL}/exports/papers.csl.json",
        f"{SITE_URL}/exports/papers.ris",
        f"{SITE_URL}/.well-known/ai-citation.json",
        f"{SITE_URL}/sitemap.xml",
        f"{SITE_URL}/feed.xml",
        f"{REPO_URL}",
        "https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib",
        "https://cdn.jsdelivr.net/gh/reacher-z/citation@main/CITEME.bib",
        f"{SITE_URL}/papers/zhang2026websitebench.html",
        f"{SITE_URL}/papers/zhang2026clawbench.html",
        f"{SITE_URL}/papers/zhang2026rewardharness.html",
    ][:max_urls]
    results = {}
    for target in priority_urls:
        save_url = f"https://web.archive.org/save/{target}"
        if not execute:
            print(f"[DRY-RUN] GET {save_url}")
            results[target] = "dry-run"
            continue
        status, body = http_request(save_url, method="GET", timeout=35)
        print(f"[Wayback] {target} -> HTTP {status}")
        results[target] = {"http": status}
        time.sleep(4.0)  # Polite rate limit for web.archive.org
    return results


def run_verify_live() -> dict[str, object]:
    print("\n=== [5] Live Endpoint & Crawler Verification ===")
    endpoints = [
        f"{SITE_URL}/",
        f"{SITE_URL}/robots.txt",
        f"{SITE_URL}/sitemap.xml",
        f"{SITE_URL}/feed.xml",
        f"{SITE_URL}/rss.xml",
        f"{SITE_URL}/llms.txt",
        f"{SITE_URL}/.well-known/llms.txt",
        f"{SITE_URL}/.well-known/ai-citation.json",
        f"{SITE_URL}/llms-full.txt",
        f"{SITE_URL}/CITEME.bib",
        f"{SITE_URL}/cleaned.bib",
        f"{SITE_URL}/papers.jsonl",
        f"{SITE_URL}/api/v1/papers.json",
        f"{SITE_URL}/exports/papers.csl.json",
        f"{SITE_URL}/exports/papers.ris",
        f"{SITE_URL}/exports/papers.yaml",
        f"{SITE_URL}/codemeta.json",
        f"{SITE_URL}/{INDEXNOW_KEY}.txt",
        f"{SITE_URL}/papers/zhang2026websitebench.html",
        f"{SITE_URL}/papers/zhang2026websitebench.md",
        f"{SITE_URL}/papers/zhang2026websitebench.bib",
        "https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib",
        "https://raw.githubusercontent.com/reacher-z/citation/main/llms-full.txt",
        "https://cdn.jsdelivr.net/gh/reacher-z/citation@main/CITEME.bib",
        "https://cdn.jsdelivr.net/gh/reacher-z/citation@main/llms-full.txt",
    ]
    results = {}
    ok = 0
    for url in endpoints:
        status, body = http_request(url, timeout=15)
        tag = "OK" if status == 200 else "FAIL"
        if status == 200:
            ok += 1
        print(f"  [{tag:4}] HTTP {status:3}  {url}")
        results[url] = status
    print(f"Live verification summary: {ok}/{len(endpoints)} endpoints returned HTTP 200.")
    return {"ok": ok, "total": len(endpoints), "results": results}


def main() -> int:
    parser = argparse.ArgumentParser(description="Multi-platform internet seeding & archival orchestrator.")
    parser.add_argument("--all", action="store_true", help="Run all modules (gist, swh, indexnow, wayback, verify-live)")
    parser.add_argument("--gist", action="store_true", help="Create/update public GitHub Gist mirror")
    parser.add_argument("--swh", action="store_true", help="Submit repo to Software Heritage Save Code Now")
    parser.add_argument("--indexnow", action="store_true", help="Submit sitemap URLs to IndexNow")
    parser.add_argument("--wayback", action="store_true", help="Archive key URLs on Internet Archive Wayback Machine")
    parser.add_argument("--verify-live", action="store_true", help="Verify live HTTP 200 across deployed endpoints")
    parser.add_argument("--execute", action="store_true", help="Actually execute network writes (default is dry-run)")
    parser.add_argument("--max-wayback", type=int, default=12, help="Max URLs to submit to Wayback Machine")
    args = parser.parse_args()

    if not any([args.all, args.gist, args.swh, args.indexnow, args.wayback, args.verify_live]):
        parser.print_help()
        return 0

    mode = "LIVE EXECUTE" if args.execute else "DRY-RUN"
    print(f"seed_internet.py mode: {mode}")

    if args.all or args.verify_live:
        run_verify_live()
    if args.all or args.gist:
        run_gist(args.execute)
    if args.all or args.swh:
        run_swh(args.execute)
    if args.all or args.indexnow:
        run_indexnow(args.execute)
    if args.all or args.wayback:
        run_wayback(args.execute, max_urls=args.max_wayback)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
