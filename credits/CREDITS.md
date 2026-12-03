# Credits

This kit stands on other people's work. Skills from other authors are copied here under their licenses, each with its license text, and refreshed from the author's repo every week. Tools that are plugins or programs, or whose license does not allow copying, are linked so you can get them from their authors. If one of these helps you, star the original repo.

## Copied into this kit (with license)

| Skill in `skills/` | Upstream | Author | License |
|---|---|---|---|
| brainstorming, writing-plans, executing-plans, systematic-debugging, verification-before-completion, using-superpowers, writing-skills | [obra/superpowers](https://github.com/obra/superpowers) | Jesse Vincent | MIT ([copy](licenses/superpowers-MIT.txt)) |
| deslop | [markmcnair/deslop](https://github.com/markmcnair/deslop) | Mark McNair | MIT ([copy](licenses/deslop-MIT.txt)) |
| caveman | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Julius Brussee | Apache 2.0 ([copy](licenses/caveman-LICENSE.txt), [notice](licenses/caveman-NOTICE.txt)); parts also MIT ([copy](licenses/caveman-LICENSE-MIT.txt)) |
| frontend-design | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) (plugins/frontend-design) | Anthropic | Apache 2.0 ([copy](licenses/frontend-design-Apache-2.0.txt)) |
| webapp-testing | [anthropics/skills](https://github.com/anthropics/skills) | Anthropic | Apache 2.0 ([copy](licenses/webapp-testing-Apache-2.0.txt)) |
| watch | [bradautomates/claude-video](https://github.com/bradautomates/claude-video) | Bradley Bonanno | MIT ([copy](licenses/claude-video-MIT.txt)) |

Each copied folder also holds its own license file, so the license travels with the skill if you copy one folder on its own. Only the listed folders are copied; get the rest of each project from its repo.

### Kept current automatically

`scripts/upstream.json` lists every copied folder and where it comes from. A GitHub Action (`.github/workflows/sync-upstream.yml`) runs `scripts/sync-upstream.py` every Monday: it fetches each author's latest version, applies the kit's changes, rebuilds the bundles, runs the privacy scan, and commits. If anything fails, it changes nothing and opens an issue. `credits/upstream-lock.json` records the exact commit each copy came from and a fingerprint (sha256) of every copied file. License and notice files are checked inside the copied folders and in every folder above them. If an author changes or adds one, the sync stops until the kit owner reads it and approves it with `--approve-licenses NAME`, and every one must be copied with the skill (or be identical to one that is).

### What the kit changes

The kit changes other authors' files as little as possible, and only in prose (`.md` and `.txt` files). Scripts and data files are never rewritten or patched. Every changed file carries a note saying the kit changed it, and every folder the kit changed has a `KIT-CHANGES.txt` naming each changed file and the change.

- **Long dashes** in prose become commas (the kit's writing style). In deslop, which quotes bad writing on purpose, they are shown as `[em dash]` so the examples still make sense.
- **The `superpowers:` prefix** is removed from skill names, so the copies work as personal skills.
- **Kit fixes** to Superpowers live in `scripts/patches/superpowers.patch`: a version-specific claim in using-superpowers/references/codex-tools.md, an unsourced percentage in systematic-debugging, and the "1% chance" rule in using-superpowers (the kit loads a skill when it plainly matches, because whole skills cost thousands of tokens).
- **Left out:** skill-testing fixtures in systematic-debugging, and deslop's repo settings files. deslop's voice profile stays a blank template; your own profile and writing samples are kept out of git.

## Written for this kit

`working-protocol`, `model-routing`, `watching-videos`, `mind-styles`, and everything in `setup/`, `workflows/`, `discipleos/`, `website/`, `summit/`, and `best-practices/`. `summit/at-a-glance.md` quotes the Summit Church's public website, with the source linked. `mind-styles` follows Anthony Gregorc's mind styles model.

## Installed from the author (not copied)

| Tool | What it does | How to get it |
|---|---|---|
| Superpowers plugin | The same Superpowers skills, kept current by Claude Code itself | `claude plugin install superpowers@claude-plugins-official` ([repo](https://github.com/obra/superpowers)) |
| Anthropic document skills | Create and edit Word, PDF, PowerPoint, and Excel files | `claude plugin marketplace add anthropics/skills`, then `claude plugin install document-skills@anthropic-agent-skills` ([repo](https://github.com/anthropics/skills)) |
| Planning Center connector | Lets Claude read Planning Center | Claude directory, or `https://mcp.planningcenteronline.com/mcp` ([help](https://help.planningcenter.com/en/151880-connect-ai-tools-to-planning-center.html)) |

Check a repo's license before you copy anything from it.
