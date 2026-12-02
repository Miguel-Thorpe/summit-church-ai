# Maintaining this kit

For whoever edits the kit. Leaders using it never need this file. This repo is public: anyone with the link can read every file.

## Every change

1. Edit the markdown files. Never add a real person's private details: no names of people a leader serves, no counseling or care details, no phone numbers, personal emails, keys, prices, or local file paths. Public facts about the church go in `summit/at-a-glance.md` with their source.
2. Rebuild the bundles: `bash scripts/build-bundle.sh` (writes `summit-church-ai-bundle.md` and the optional `summit-church-ai-library.md`).
3. Stage everything (`git add -A`), then run the privacy scan with the private names list kept outside the repo: `python3 scripts/privacy-scan.py`. It reads `~/.ai-kits-private/summit-church-ai/private-names.txt` by default and fails if that file is missing.
4. If you ran the sync or touched `credits/upstream-lock.json`, run `python3 scripts/sync-upstream.py --verify`.
5. Commit only when the scan prints `0 hits`. A real exception in the kit's own files goes in `scripts/privacy-scan.allow` as an exact `path<TAB>line`.

## Copied skills

`scripts/upstream.json` lists each copied folder, its repo, and its license file. Do not edit copied folders by hand; the weekly sync replaces them.

- **Refresh now:** `python3 scripts/sync-upstream.py` (or `--only NAME`), then build and scan as above.
- **Change a copied skill:** edit the kit's copy, run `python3 scripts/sync-upstream.py --make-patch NAME`, confirm with `--only NAME`, and add a line to "What the kit changes" in `credits/CREDITS.md`.
- **Add a source:** confirm its license allows copying, add it to `scripts/upstream.json`, run `--approve-licenses NAME`, then `--only NAME`. Add its row to `credits/CREDITS.md`.
- **A license changed:** the sync stops. Read the new text; if copying is still allowed, rerun with `--approve-licenses NAME`.
- **Name coincidences** in another author's file go in `~/.ai-kits-private/summit-church-ai/private-names-allow.txt` as `path<TAB>name<TAB>sha256 of that line`, never in the repo.

## The weekly sync

`.github/workflows/sync-upstream.yml` runs every Monday (and by hand from the Actions tab, on `main` only). It checks the current copies, refreshes them, rebuilds the bundles, refuses any change outside the copied folders, runs `privacy-scan.py --ci`, and commits. If anything fails, it changes nothing and opens an issue.

## Making a kit for another church or organization

Copy this repo, replace `summit/` with that organization's public facts, adjust `setup/01-connect-your-tools.md` to their tools, keep `workflows/` that fit, rename the bundles in `scripts/build-bundle.sh`, `scripts/privacy-scan.py`, and the workflow, and give it its own private names list.
