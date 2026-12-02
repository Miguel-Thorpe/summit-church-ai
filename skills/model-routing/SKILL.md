---
name: model-routing
description: Use when choosing which AI model or how much thinking effort to use for a task, when splitting a big job across helpers (subagents or a second AI tool), when a usage limit is getting close, and before handing work to another AI for a build or a review.
---

# Model and effort routing

Match the model and the effort to the job. A strong model on a trivial task wastes your usage limit; a light model on a hard task wastes your time with wrong answers.

## Pick by the job, not by habit

| Job | Model tier | Effort |
|---|---|---|
| Hard, one-shot, expensive to get wrong (architecture, data migrations, legal or money logic, AI prompt design) | The strongest model you have | Highest available |
| Normal building and editing | A strong general model | High |
| Planning and talking through a design | A strong general model | High |
| Routine or mechanical (renames, formatting, lookups, summaries of a known file) | A fast, cheap model | Low or medium |
| Searching and reading lots of files | A fast, cheap model | Low |

Tier names change often. Check your tool's model picker for what "strongest", "general", and "fast" mean on your plan today. Some plans let you set effort or "thinking" directly; others pick it for you.

## The size test

A job one session can finish in one sitting gets done in that session, not split up. Splitting has a cost: every helper starts from zero and has to be briefed.

A big job gets delegated, if your tool supports helpers (for example subagents in Claude Code):
- Research fan-out, reading many files, verification sweeps, and mechanical changes go to helpers in parallel, each with a named model (fast for reading, general for writing, strongest only when it truly needs it).
- The main session keeps the decisions, the synthesis, the wording, and the final check.

## In Claude Code specifically

- A subagent with no `model` set inherits the session's model and effort. On a top-tier session, that makes a simple file read cost top-tier prices. Name the `model` on every helper: haiku for searching and reading, sonnet for writing and synthesis, opus for builds, the strongest model only for hard one-shot work. Read-only helpers run at low or medium effort.
- The built-in Explore agent may run on an expensive model. A file at `~/.claude/agents/Explore.md` with the same name overrides it (for example `model: sonnet`, read-only tools, with Agent, Edit, and Write disallowed).
- Pick the main session by stakes: the strongest model leads high-stakes work, and a cheaper strong model leads everything smaller.
- Codex reads `AGENTS.md`, not `CLAUDE.md`. If you use both tools, keep the shared rules in both files; do not "dedupe" one against the other, because `AGENTS.md` is Codex's only copy.

## Brief a helper like a contractor

Every helper brief says: the goal, the exact files or area, how to tell it is done, what not to touch, and when to stop. Helpers do not see your conversation, so anything they need goes in the brief.

## A second opinion from a different AI

For risky work (security, payments, anything hard to undo), have a second AI from a different company review the result independently, then have each answer the other's findings point by point. Ship only what survives both, and take any point they still disagree on to the person deciding, with both sides. A helper's "done" is a claim; check the work yourself before you say it is finished.

## Watch the limits

If your tool shows usage, check it before starting a big fan-out. As you get close to a weekly or daily limit, move routine work to the cheaper model or to a second tool, and keep the strongest model for decisions and final checks. Near the limit, save your progress and write the next-session prompt before you run out.
