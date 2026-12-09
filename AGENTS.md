# Instructions for Agents — Daily C++ Challenge

This repository is a personal C++ practice project. The owner occasionally practices away from the computer (on paper or in another environment) and wants those **actual practice sessions** reflected in the yearly green-square heatmap.

## When the owner asks for a green dot

Interpret requests such as "I practiced C++ today; add a green dot to DCC" as a request to **record a real practice session**, not to modify unrelated source code.

1. Use the date the owner specifies; if they say "today", use the **America/New_York** calendar date. Do not use UTC by default.
2. Read `practice-log.md` on the latest `master` first. Add one concise entry under `## Entries`, newest first, in the format `- YYYY-MM-DD — C++ practice: <details>`.
   - Use only practice details the owner supplied. If no topic was given, write `C++ practice outside DCC (details not specified)`.
   - If that date is already recorded, do not add a redundant entry solely to generate another dot. One calendar day has one heatmap square.
3. Commit the log change **directly to `master`** for this narrow recording task; no pull request is required. Preserve all other files.
4. The local `daily_challenge` pre-commit hook is **disabled** so GitHub Actions is the only writer of heatmap PNGs. The separate `.github/workflows/update-heatmap.yml` runs on pushes to `master` and regenerates and commits `yearly_heatmaps/` automatically. Do **not** manually edit the PNG or alter `daily_challenge` merely to record a session.
5. Check the updated log and, where tooling permits, the heatmap workflow result before reporting success. Distinguish "entry committed" from "heatmap image updated" when the workflow is still pending or fails.

## Safeguards and other workflows

- **Do not fabricate practice sessions**, create meaningless whitespace commits, or mark days as practiced without the owner's assertion.
- This permission to commit directly to `master` applies **only to recording an owner's practice session**. For other code, infrastructure, or documentation changes, follow the applicable repository contribution policy and the owner's specific directions.
- For local practice changes, `cnp.bat` / `cnp.sh` commit source changes, discard only local generated heatmap PNG differences, then fetch and rebase with `--committer-date-is-author-date` before pushing so historical practice dates survive. Do not restore or discard unrelated source edits.
- The Windows/Linux C++ build-and-test workflow intentionally skips direct pushes to `master`; do not enable or manually invoke it just to record practice.
- For context and links, see `README.md`, `practice-log.md`, and `.github/workflows/update-heatmap.yml`.
