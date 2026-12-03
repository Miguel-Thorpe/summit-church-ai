# Skills

Working methods your AI follows. Each folder has a `SKILL.md` that says when to use it and how.

- **Claude Code:** START-HERE installs Superpowers as a plugin and runs `bash summit-church-ai/scripts/install-claude-code.sh --no-superpowers` (without the flag if the plugin install did not work), which copies these folders into `~/.claude/skills/` without overwriting skills you already have.
- **Claude chat:** if your plan offers Skills, you can zip a folder and upload it. Otherwise the AI reads them from the kit.
- **ChatGPT, Copilot, and others:** the AI reads them from the kit (the bundle file).

Skills copied from other authors are refreshed from their repos every week (see `../credits/CREDITS.md`).

## Everyday working methods

| Skill | Use it when |
|---|---|
| working-protocol | Every task: do the legwork, make requests simple, close with a clear next step |
| model-routing | Choosing a model and effort, splitting big jobs, watching usage limits |
| brainstorming | Before building anything new: find out what is really wanted |
| writing-plans | Turning an idea into a step-by-step plan |
| executing-plans | Working through a plan, one step at a time |
| verification-before-completion | Before saying "done": run the check, show the evidence |
| systematic-debugging | Anything broken or surprising: find the cause before fixing |
| deslop | Anything people will read: remove machine-sounding writing (Mark McNair's, kept in sync with his repo) |
| caveman | Very short replies, to save usage |
| mind-styles | Rewording an invitation, announcement, or article so it lands with different kinds of thinkers (step-by-step, logical, relational, hands-on) |
| writing-skills | Writing your own skill, for example a sermon-to-content skill in your church's voice |
| using-superpowers | How the Superpowers skills work together |

## Building and media

| Skill | Use it when |
|---|---|
| frontend-design | Building a page or dashboard that should look designed, not templated |
| webapp-testing | Testing a web page or dashboard you built, in a real browser (needs Python and Playwright) |
| watch, watching-videos | Having the AI watch a video your church published (needs yt-dlp and ffmpeg) |

## Installed as plugins (Claude Code)

- **Superpowers** (Jesse Vincent): the full set of planning and checking methods, kept current by Claude Code. The kit keeps copies of the everyday ones for other apps.
- **Document skills** (Anthropic): create and edit Word, PDF, PowerPoint, and Excel files. Installed from Anthropic's own marketplace in Phase 1; not copied into this kit.

## Notes

- Some skills use tools only Claude Code has (helpers, scripts). In other apps the AI follows the method by hand where that is safe and tells you which steps it cannot do.
- Skills that need a program say how to install it in their own `SKILL.md`. Install only from the author's official instructions.
- The kit's copy of using-superpowers changes the "1% chance" rule to "when a skill plainly matches", because loading whole skills for small questions wastes usage. If Superpowers is installed as a plugin, your saved instructions carry the same rule (see `../setup/04-personalize.md`).

Sources and licenses: `../credits/CREDITS.md`.
