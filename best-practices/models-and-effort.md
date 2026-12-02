# Models and effort

For the AI: pick the model and effort for each job from this page, and say which you are using when it matters. For the person: this is how you get the best answers without burning through your plan's usage limit.

## The models (Claude, December 2026)

| Model | Use it for | Effort |
|---|---|---|
| **Opus 5.5** | Most ministry work: articles, plans, guides, anything that speaks for the church | High for anything others will read; medium for drafts |
| **Fable 5.2** | The hardest one-shot builds: a live dashboard, cleaning up data across systems, a complex automation | High or xhigh |
| **Sonnet 5.5** | Routine writing and summaries: social post variants, inbox triage, meeting recaps, weekly updates | Medium |
| **Haiku 5.5** | Quick lookups, formatting, renaming, reading many files | Low |

**Effort** is how hard the model thinks before answering: low, medium, high, xhigh, or max. The default is medium. More effort means better answers on hard problems, and more usage.

**Fable 5.2 and your plan.** Fable 5.2 is included on Max, Ultra, and Team Premium seats (up to half the weekly limit). On Pro and Team Standard seats, it runs only on pay-as-you-go usage credits, so use Opus 5.5 there unless you have chosen to pay for it. In Claude Code it needs version 2.1.321 or later. Source: https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan

**Where to switch.** In Claude Code, type `/model` to pick the model (and effort, where your version offers it). In the Claude app, use the model picker in the message box. Source: https://code.claude.com/docs/en/model-config

## Habits that keep usage low

1. **One task per session.** Start a new session for a new job. Long sessions get slower, cost more, and forget early details. Past about 50 back-and-forths, ask for a short summary and start fresh.
2. **Put lasting facts in your profile** (`CLAUDE.md` or Project instructions), not in chat. Never re-explain your ministry.
3. **Point, do not paste.** Give the AI a file or link to read instead of pasting long documents, and ask it to read only the part it needs.
4. **Cheaper helpers for reading.** In Claude Code, a big job can use helpers (subagents); give each a named, cheaper model (Haiku for reading, Sonnet for writing). See `skills/model-routing`.
5. **Ask for short answers.** Say "short answer" or use the `caveman` skill when you only need the gist.
6. **Plan before building.** For anything big, `brainstorming` and `writing-plans` first. A plan is cheap; rebuilding is not.
7. **Check before trusting.** `verification-before-completion`: the AI shows evidence before it says "done."

See also `quality-at-low-cost.md`.
