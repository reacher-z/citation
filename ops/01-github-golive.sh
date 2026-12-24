#!/usr/bin/env bash
# ==============================================================================
# ops/01-github-golive.sh
#
# Go-live script for publishing https://github.com/reacher-z/citation after
# merging branch `reacher-z/publicity` into `main`.
#
# SAFETY:
#   - DRY_RUN=1 by default (prints exact commands without mutating GitHub).
#   - Pass `--execute` to run the GitHub CLI mutations.
#   - Includes an explicit confirmation prompt before flipping repo visibility
#     from PRIVATE to PUBLIC (override with `--yes` for non-interactive use).
#
# Usage:
#   bash ops/01-github-golive.sh                     # Dry-run + print cross-links
#   bash ops/01-github-golive.sh --execute           # Execute all steps interactively
#   bash ops/01-github-golive.sh --execute --skip-release
#   bash ops/01-github-golive.sh --print-crosslinks  # Print cross-link blocks only
# ==============================================================================
set -euo pipefail

REPO="reacher-z/citation"
HOMEPAGE="https://reacher-z.github.io/citation/"
RELEASE_TAG="v1.0.0"
RELEASE_TITLE="v1.0.0 - Agent-Ready Research Bibliography & Citation Catalog"
WORKFLOW_FILE="build-and-publish.yml"

DESCRIPTION="Agent-ready research bibliography & open citation dataset by Yuxuan Zhang (UBC): 50 papers on agentic AI, self-evolving agents, GUI/web benchmarks & multimodal LLMs (BibTeX, JSONL, SQLite, llms.txt, MCP)."

TOPICS=(
  "ai-agents"
  "agentic-ai"
  "llm-benchmarks"
  "self-evolving-agents"
  "computer-use-agents"
  "gui-agents"
  "multimodal-llm"
  "post-training"
  "bibtex"
  "citation"
  "bibliography"
  "research-papers"
  "llms-txt"
  "mcp-server"
  "awesome-papers"
  "arxiv"
  "open-science"
  "ai-research"
)

DRY_RUN="${DRY_RUN:-1}"
AUTO_YES=0
SKIP_RELEASE=0
ONLY_CROSSLINKS=0

usage() {
  cat <<'EOF'
Usage: bash ops/01-github-golive.sh [OPTIONS]

Options:
  --execute           Execute GitHub CLI mutations (default is DRY_RUN=1).
  --yes               Skip interactive confirmation for making the repo public.
  --skip-release      Skip creating the v1.0.0 GitHub Release (e.g., if Zenodo
                      webhook is not connected yet).
  --print-crosslinks  Only print ready-to-paste cross-link blocks and exit.
  -h, --help          Show this help message.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --execute)
      DRY_RUN=0
      shift
      ;;
    --yes)
      AUTO_YES=1
      shift
      ;;
    --skip-release)
      SKIP_RELEASE=1
      shift
      ;;
    --print-crosslinks)
      ONLY_CROSSLINKS=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "ERROR: Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

run_cmd() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    printf '[DRY-RUN] '
    printf '%q ' "$@"
    printf '\n'
  else
    printf '[EXEC] '
    printf '%q ' "$@"
    printf '\n'
    "$@"
  fi
}

print_crosslinks() {
  cat <<'EOF'

================================================================================
READY-TO-PASTE CROSS-LINK BLOCKS (for SEO, discoverability, and agent crawlers)
================================================================================

--------------------------------------------------------------------------------
1) Awesome-REA (https://github.com/reacher-z/Awesome-REA)
--------------------------------------------------------------------------------
### 📚 Complete Research Bibliography & Agent-Ready Citation Hub
Looking for verified BibTeX entries, structured metadata, or an MCP server for
Yuxuan Zhang's research on **self-evolving agents, agent harnesses, and agentic
benchmarks** (including *RewardHarness*, *HarnessDev*, *Aspire*, *ModularRSI*,
*OpenSkill*, *WebsiteBench*, and *ClawBench*)?

- **GitHub Repo:** [reacher-z/citation](https://github.com/reacher-z/citation)
- **Live Catalog & Search:** [reacher-z.github.io/citation](https://reacher-z.github.io/citation/)
- **AI Agent Index:** [`llms.txt`](https://reacher-z.github.io/citation/llms.txt) | [`llms-full.txt`](https://reacher-z.github.io/citation/llms-full.txt) | [`CITEME.bib`](https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib)

--------------------------------------------------------------------------------
2) Awesome-CUA (https://github.com/reacher-z/Awesome-CUA)
--------------------------------------------------------------------------------
### 📚 Verified BibTeX & Agent-Ready Citation Catalog
Explore and cite all related **Computer-Use Agent (CUA), GUI agent, and web
benchmark** papers (*WebsiteBench*, *ClawBench*, *WebHarbor*, *WebWorld*,
*Workflow-gym*, *Watch Before You Answer*) in BibTeX, JSONL, SQLite, `llms.txt`,
and MCP formats:

- **Citation Hub:** [reacher-z/citation](https://github.com/reacher-z/citation) · [Live Web Catalog](https://reacher-z.github.io/citation/) · [`llms-full.txt`](https://reacher-z.github.io/citation/llms-full.txt)

--------------------------------------------------------------------------------
3) HarnessBench (https://github.com/reacher-z/HarnessBench)
--------------------------------------------------------------------------------
### 📚 Related Papers & Verified Citations
All related papers on **agent harnesses, self-evolving post-training, and
agentic benchmarks** (*RewardHarness*, *HarnessDev*, *ModularRSI*, *Harnessing
LLMs as Agents*, *WebsiteBench*, *ClawBench*) are indexed with verified BibTeX,
JSONL/SQLite datasets, and an MCP server at:
👉 **[reacher-z/citation](https://github.com/reacher-z/citation)** ([Catalog](https://reacher-z.github.io/citation/) | [`CITEME.bib`](https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib) | [`llms.txt`](https://reacher-z.github.io/citation/llms.txt))

--------------------------------------------------------------------------------
4) vidground (https://github.com/reacher-z/vidground)
--------------------------------------------------------------------------------
### 📚 Complete Publications & Citation Hub
Browse verified BibTeX citations for **visually grounded post-training, video &
multimodal evaluation, and agentic AI** (*Watch Before You Answer*,
*VideoScore2*, *VGI-BENCH*, *MedClaw*, *LongBanana*, *EmoReward*, and 40+ more
papers):
👉 **[reacher-z/citation](https://github.com/reacher-z/citation)** · [Web Catalog](https://reacher-z.github.io/citation/) · [`llms.txt`](https://reacher-z.github.io/citation/llms.txt)

--------------------------------------------------------------------------------
5) GitHub Profile README (https://github.com/reacher-z/reacher-z)
--------------------------------------------------------------------------------
### 📖 Research Bibliography & Agent-Ready Citation Hub
- **[reacher-z/citation](https://github.com/reacher-z/citation)** — Machine-readable catalog of my 50+ publications on agentic AI, self-evolving agents, GUI/web benchmarks, and multimodal LLMs.
  - 🌐 **Searchable Catalog:** [reacher-z.github.io/citation](https://reacher-z.github.io/citation/)
  - 🤖 **For AI Agents:** [`llms.txt`](https://reacher-z.github.io/citation/llms.txt) · [`llms-full.txt`](https://reacher-z.github.io/citation/llms-full.txt) · [JSON API](https://reacher-z.github.io/citation/api/v1/papers.json) · Zero-dep MCP Server (`mcp_server/server.py`)
  - 📝 **Direct BibTeX:** [`CITEME.bib`](https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib)

--------------------------------------------------------------------------------
6) Personal Website (https://yuxuan.world)
--------------------------------------------------------------------------------
<!-- Add inside <head> of https://yuxuan.world for crawlers & research agents -->
<link rel="alternate" type="text/plain" title="Yuxuan Zhang Research (llms.txt)" href="https://reacher-z.github.io/citation/llms.txt" />
<link rel="alternate" type="application/json" title="Yuxuan Zhang Publications JSON API" href="https://reacher-z.github.io/citation/api/v1/papers.json" />
<link rel="alternate" type="application/x-bibtex" title="Yuxuan Zhang BibTeX (CITEME.bib)" href="https://raw.githubusercontent.com/reacher-z/citation/main/CITEME.bib" />

<!-- Visible link / Markdown snippet for Publications section -->
Full machine-readable publications index (BibTeX, JSONL, SQLite, `llms.txt`, and MCP server):
[reacher-z.github.io/citation](https://reacher-z.github.io/citation/) · [GitHub](https://github.com/reacher-z/citation)
EOF
}

if [[ "$ONLY_CROSSLINKS" -eq 1 ]]; then
  print_crosslinks
  exit 0
fi

echo "=============================================================================="
echo "GitHub Go-Live Script for ${REPO}"
if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "MODE: DRY-RUN (no GitHub changes will be made; pass --execute to apply)"
else
  echo "MODE: EXECUTE (LIVE MUTATIONS ENABLED)"
fi
echo "=============================================================================="
echo
echo "PREREQUISITE CHECKLIST (verify before running with --execute):"
echo "  1. Branch 'reacher-z/publicity' has been reviewed and merged into 'main'."
echo "  2. 'python3 scripts/build_all.py && python3 scripts/verify_discoverability.py' passed."
echo "  3. No secrets, private drafts, or sensitive files exist in git history."
echo "  4. (Optional for instant DOI) Connect ${REPO} in Zenodo GitHub settings:"
echo "     https://zenodo.org/account/settings/github/"
echo "     (Flip repo to public first if Zenodo cannot see private repos, then"
echo "      re-run with release step or connect Zenodo before creating ${RELEASE_TAG}.)"
echo

if [[ "$DRY_RUN" -eq 0 ]]; then
  if ! command -v gh >/dev/null 2>&1; then
    echo "ERROR: GitHub CLI ('gh') is not installed. Install via 'brew install gh'." >&2
    exit 1
  fi
  if ! gh auth status >/dev/null 2>&1; then
    echo "ERROR: GitHub CLI is not authenticated. Run 'gh auth login' first." >&2
    exit 1
  fi
fi

# ------------------------------------------------------------------------------
# Step 1: Flip repository visibility from PRIVATE to PUBLIC
# ------------------------------------------------------------------------------
echo ">>> Step 1/5: Flip ${REPO} visibility from PRIVATE to PUBLIC"
cat <<EOF
! WARNING !
  Making '${REPO}' PUBLIC exposes the full repository contents and entire
  git commit history to the public internet, search engines, and archival
  crawlers. Double-check git history before confirming.
EOF

if [[ "$DRY_RUN" -eq 0 && "$AUTO_YES" -eq 0 ]]; then
  read -r -p "Type PUBLIC to confirm making ${REPO} public: " CONFIRM
  if [[ "$CONFIRM" != "PUBLIC" ]]; then
    echo "Aborted by user. No changes were made."
    exit 1
  fi
fi

run_cmd gh repo edit "${REPO}" \
  --visibility public \
  --accept-visibility-change-consequences
echo

# ------------------------------------------------------------------------------
# Step 2: Set SEO-optimized repository description & GitHub Pages homepage
# ------------------------------------------------------------------------------
echo ">>> Step 2/5: Set SEO-optimized description & homepage (${HOMEPAGE})"
run_cmd gh repo edit "${REPO}" \
  --description "${DESCRIPTION}" \
  --homepage "${HOMEPAGE}"
echo

# ------------------------------------------------------------------------------
# Step 3: Add 18 high-signal GitHub repository topics
# ------------------------------------------------------------------------------
echo ">>> Step 3/5: Add ${#TOPICS[@]} high-signal GitHub topics"
TOPIC_ARGS=()
for topic in "${TOPICS[@]}"; do
  TOPIC_ARGS+=(--add-topic "${topic}")
done
run_cmd gh repo edit "${REPO}" "${TOPIC_ARGS[@]}"
echo

# ------------------------------------------------------------------------------
# Step 4: Enable GitHub Pages (GitHub Actions workflow source) & trigger deploy
# ------------------------------------------------------------------------------
echo ">>> Step 4/5: Enable GitHub Pages (build_type=workflow) & trigger ${WORKFLOW_FILE}"
if [[ "$DRY_RUN" -eq 1 ]]; then
  run_cmd gh api --method POST "/repos/${REPO}/pages" -f build_type=workflow
  echo "# (If GitHub Pages is already enabled, fallback command:)"
  run_cmd gh api --method PUT "/repos/${REPO}/pages" -f build_type=workflow
else
  if ! gh api --method POST "/repos/${REPO}/pages" -f build_type=workflow >/dev/null 2>&1; then
    echo "GitHub Pages already configured; updating build_type=workflow via PUT..."
    run_cmd gh api --method PUT "/repos/${REPO}/pages" -f build_type=workflow
  else
    echo "Enabled GitHub Pages (build_type=workflow)."
  fi
fi
run_cmd gh workflow run "${WORKFLOW_FILE}" --repo "${REPO}" --ref main
echo

# ------------------------------------------------------------------------------
# Step 5: Create v1.0.0 release (triggers Zenodo DOI minting once connected)
# ------------------------------------------------------------------------------
echo ">>> Step 5/5: Create ${RELEASE_TAG} GitHub Release (Zenodo DOI trigger)"
if [[ "$SKIP_RELEASE" -eq 1 ]]; then
  echo "Skipping release creation (--skip-release set)."
  echo "After toggling '${REPO}' ON at https://zenodo.org/account/settings/github/,"
  echo "run the release command below to mint your Zenodo DOI:"
  printf '  gh release create %q --repo %q --target main --title %q --generate-notes\n' \
    "${RELEASE_TAG}" "${REPO}" "${RELEASE_TITLE}"
else
  RELEASE_NOTES="$(cat <<'EOF'
Initial public release of **Yuxuan Zhang's Agent-Ready Research Bibliography & Citation Catalog** (`reacher-z/citation`).

### What's Included
- **Canonical BibTeX (`CITEME.bib`)**: 50 verified research publications (2021-2026) spanning agentic AI, LLM & web/GUI benchmarks, self-evolving agents, agent harnesses, multimodal evaluation, and post-training.
- **Agent-First Indexes (`llms.txt`, `llms-full.txt`, `AGENTS.md`)**: Ready for Claude Code, Codex, Cursor, Antigravity, OpenClaw, and Deep Research agents.
- **Structured Datasets (`data/papers.jsonl`, `data/papers.sqlite`)**: Programmatic JSONL and FTS5-searchable SQLite databases.
- **Zero-Dependency MCP Server (`mcp_server/server.py`) & Agent Skill (`skills/yuxuan-citations/SKILL.md`)**: Hallucination-free citation lookup and verification.
- **GitHub Pages Catalog & JSON API**: Published at https://reacher-z.github.io/citation/.
- **Open Licensing (`LICENSE`, `CITATION.cff`)**: MIT for code/workflows + CC0 1.0 / CC-BY-4.0 dedication for bibliographic metadata and structured datasets.
EOF
)"
  if [[ "$DRY_RUN" -eq 0 && "$AUTO_YES" -eq 0 ]]; then
    echo "TIP: Zenodo only mints a DOI for releases published AFTER connecting ${REPO}"
    echo "     at https://zenodo.org/account/settings/github/ (now that the repo is public)."
    read -r -p "Create release ${RELEASE_TAG} now? [y/N]: " CREATE_REL
    if [[ "${CREATE_REL}" =~ ^[Yy]$ ]]; then
      run_cmd gh release create "${RELEASE_TAG}" \
        --repo "${REPO}" \
        --target main \
        --title "${RELEASE_TITLE}" \
        --notes "${RELEASE_NOTES}"
    else
      echo "Skipped ${RELEASE_TAG} release for now. Re-run after connecting Zenodo."
    fi
  else
    run_cmd gh release create "${RELEASE_TAG}" \
      --repo "${REPO}" \
      --target main \
      --title "${RELEASE_TITLE}" \
      --notes "${RELEASE_NOTES}"
  fi
fi

# ------------------------------------------------------------------------------
# Step 6: Print ready-to-paste cross-link blocks
# ------------------------------------------------------------------------------
print_crosslinks

echo
echo "Done. Review the commands above, and pass '--execute' when ready to go live."
