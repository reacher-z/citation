#!/usr/bin/env bash
set -euo pipefail

# Idempotent archival submission for reacher-z/citation:
#   1. Software Heritage Save Code Now (upstream archive for BigCode The Stack v2)
#   2. Internet Archive Wayback Machine Save Page Now
REPO_URL="https://github.com/reacher-z/citation"
PAGES_BASE="https://reacher-z.github.io/citation"

echo "==> 1. Submitting Git origin to Software Heritage Save Code Now..."
curl -sS -X POST "https://archive.softwareheritage.org/api/1/origin/save/git/url/${REPO_URL}/" | head -c 500
echo ""

echo "==> 2. Submitting key URLs to Internet Archive Wayback Machine..."
for url in   "${REPO_URL}"   "${PAGES_BASE}/"   "${PAGES_BASE}/llms.txt"   "${PAGES_BASE}/llms-full.txt"   "${PAGES_BASE}/CITEME.bib"   "${PAGES_BASE}/sitemap.xml"   "${PAGES_BASE}/robots.txt"
do
  code=$(curl -sS -o /dev/null -w "%{http_code}" --max-time 25 "https://web.archive.org/save/${url}" || echo "timeout")
  echo "  Wayback ${url} -> HTTP ${code}"
  sleep 2
done
echo "==> Done."
