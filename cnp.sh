#!/usr/bin/env bash
set -euo pipefail

# Always operate on the repository containing this script.
cd "$(dirname "$0")"
git rev-parse --is-inside-work-tree >/dev/null

if git rev-parse -q --verify MERGE_HEAD >/dev/null 2>&1; then
  echo "ERROR: A merge is already in progress. Resolve it with git status before running cnp again." >&2
  exit 1
fi

# The GitHub Action is the sole writer of these generated images.
# Discard only local generated heatmap differences, never practice source.
git restore --source=HEAD --staged --worktree -- yearly_heatmaps/

git add -A -- . ':(exclude)yearly_heatmaps/'
if ! git diff --cached --quiet; then
  git config --local user.name "ScottChiuNYC"
  git config --local user.email "scott.chiu0805+scottchiunyc@gmail.com"
  git commit -m "auto save"
else
  echo "No source changes to commit."
fi

# Bring in GitHub Actions' heatmap commit before pushing our new work.
git pull --rebase
git push
