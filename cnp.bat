@echo off
setlocal EnableExtensions

REM Always operate on the repository containing this script.
cd /d "%~dp0"
if errorlevel 1 goto :failed
git rev-parse --is-inside-work-tree >nul 2>&1
if errorlevel 1 goto :failed

REM Do not change anything while a merge is unresolved.
git rev-parse -q --verify MERGE_HEAD >nul 2>&1
if not errorlevel 1 (
  echo ERROR: A merge is in progress. Resolve it using git status before running cnp again.
  exit /b 1
)

REM The GitHub Action owns generated heatmaps. Preserve all C++ source changes.
git restore --source=HEAD --staged --worktree -- yearly_heatmaps/
if errorlevel 1 goto :failed

git add -A -- . ":(exclude)yearly_heatmaps/"
if errorlevel 1 goto :failed

git diff --cached --quiet
if errorlevel 2 goto :failed
if errorlevel 1 (
  git config --local user.name "ScottChiuNYC"
  if errorlevel 1 goto :failed
  git config --local user.email "scott.chiu0805+scottchiunyc@gmail.com"
  if errorlevel 1 goto :failed
  git commit -m "auto save"
  if errorlevel 1 goto :failed
) else (
  echo No source changes to commit.
)

REM Rebase on remote changes while preserving each practice commit's author date.
REM The heatmap generator reads committer dates, so ordinary rebase would move dots.
for /f "delims=" %%U in ('git rev-parse --abbrev-ref --symbolic-full-name "@{upstream}"') do set "UPSTREAM=%%U"
if not defined UPSTREAM goto :failed
git fetch
if errorlevel 1 goto :failed
git rebase --committer-date-is-author-date "%UPSTREAM%"
if errorlevel 1 goto :failed
git push
if errorlevel 1 goto :failed
exit /b 0

:failed
echo ERROR: cnp stopped without pushing. Run git status to see what needs attention.
exit /b 1
