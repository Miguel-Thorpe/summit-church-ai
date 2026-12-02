# Ministry dashboard

**Good for:** leaders who report on fruit: one view of the numbers that show the mission, strategy, and 2038 vision at work, with a filter for each church in the family.

**Needs:** at least one data source. Planning Center (connected, or a personal access token), DiscipleOS (connected, or a community key for its API), or exports from CCB or other tools.

## Start with what to measure (brainstorm first)

Use the `brainstorming` skill before building. Map each number to the strategy in `../summit/at-a-glance.md`:

| Strategy | Example measures (pick what is true for you) |
|---|---|
| Experiencing the presence of Christ | Weekly attendance, prayer gatherings, baptisms |
| Equipping people for life and ministry | People in groups, classes completed, leaders trained, people discipling someone |
| Engaging a world in need | People serving, outreach events, churches planted, partners |

Keep it to 6 to 10 numbers. A number nobody acts on does not belong.

## Three levels (start at level 1)

**Level 1: a weekly snapshot, no code.** Each Monday the AI reads the connected tools, fills in the numbers, compares them with last week and the same week last year, and writes three lines on what changed. It saves the snapshot (Claude Code: `work/dashboard/YYYY-MM-DD.md`). Model: Sonnet 5.5, medium effort.

**Level 2: a dashboard page from exports.** The AI builds one page (charts, a filter for each church, the week-over-week change) from the snapshots and exported spreadsheets. In Claude chat this can be an artifact; in Claude Code a single HTML file in `work/dashboard/`. Model: Opus 5.5, high effort.

**Level 3: live data (Claude Code).** A small dashboard that pulls from the Planning Center API and the DiscipleOS API on its own.
- Planning Center: a personal access token or OAuth, as its developer docs describe: https://developer.planning.center
- DiscipleOS: a community key, which a leader creates on the DiscipleOS dashboard's Integrations page with only the permissions the dashboard needs. It reads the consented roster, groups, events (the API calls them gatherings), and the discipleship tree. It holds no contact details and no attendance. Docs: https://www.discipleos.com/developers
- The token goes in a `.env` file in `work/dashboard/` that the AI never prints, and that file never gets shared or committed.
- The church filter works only if each record carries its church or campus; check that first and say what is missing.
- Model: Fable 5.2 at high effort if their plan includes it (see `../best-practices/models-and-effort.md`); otherwise Opus 5.5 at high effort. Use `writing-plans` before building and `verification-before-completion` before calling it done.

## If the church is moving from CCB to Planning Center

Build level 1 and 2 from exports first. The live dashboard waits until people data lives in Planning Center, so it is built once.

## Never

Show individual names on a dashboard others will see, or connect giving data unless their role requires it and the church approves.
