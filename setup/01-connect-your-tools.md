# Step 1: Connect your tools

For the AI: walk them through this one tool at a time. Before each one, say in one sentence what connecting it lets you do for them. Skip any tool they do not use or do not want connected. Sign-in always happens on the tool's official screen, never in the chat.

## How connecting works

- **Claude Code:** a connector they add in their Claude account (claude.ai, Customize or Settings, then Connectors) is also available in Claude Code when they are signed in with that account. Or add a tool directly with `claude mcp add --transport http <name> <url>`, then type `/mcp` to sign in. Check with `claude mcp list`.
- **Claude chat:** Customize (or Settings), then Connectors, or the tools menu in the chat box.
- **ChatGPT (chat or Work):** Settings, then Apps or Connectors. Custom connectors such as DiscipleOS are added at chatgpt.com in a browser: Plugins, then Add custom MCP server.
- **Copilot:** Microsoft 365 data is built in for work accounts; other tools depend on what their organization has turned on.

A tool showing in your list means it is available, not that it works. Do one harmless read and call it connected only if that read succeeds.

## Order (most useful first)

| # | Tool | What it lets the AI do | How to connect | Harmless test |
|---|---|---|---|---|
| 1 | Microsoft 365 (Outlook mail and calendar, OneDrive, SharePoint, Teams) | Read mail, calendar, files, and Teams to triage email, plan the week, prep meetings, and find documents. Whether it can also create or change anything depends on the connector and their admin; test before relying on it | Claude: Customize (or Settings), then Connectors, then Microsoft 365. Offered on every Claude plan | "What are my next 3 calendar events?" |
| 2 | Planning Center | Read people, groups, check-ins, registrations, services, calendar, and giving data their own permissions allow | Claude directory: search "Planning Center". Claude Code: `claude mcp add --transport http planning-center https://mcp.planningcenteronline.com/mcp` | "List 5 groups I can see in Planning Center" |
| 3 | DiscipleOS | Read your church community, groups, events, the library, the discipleship tree, and the assessment results people share with you. With the permissions you turn on, and your yes on each item: fill in the church page, create groups, events, and announcements, and add sermon series to the library | See `discipleos/setup.md`, Steps 1 to 3 (the AI does the setup itself as your first win, or whenever you ask) | "Show my DiscipleOS community" |
| 4 | Website and public pages | Read the church site, sermons, blog, events, and staff pages; Step 2 drafts your ministry facts from them | Nothing to connect: Claude Code and most chat apps can read public pages | "Read the latest sermon page title" |

### Notes on each

**Microsoft 365.** A church work account needs one-time approval from a Microsoft 365 Global Administrator (usually the central technology team). If the connect screen says an admin must approve, that is expected. On a Claude Team or Enterprise plan, an owner of the Claude account must also turn the connector on. Write down who to ask for the game plan and move on.

**Planning Center.** It only shows what their own Planning Center permissions allow. The first time anyone connects, the church's Planning Center administrators get a notice, and they can limit who may connect. Through the connector the AI can read, and the only things it can write are notes on people's profiles and form entries. Treat both as "ask first, every time." If the church still keeps member data in CCB, Planning Center may only hold part of the picture; ask.

## Tools without a connector (simple workarounds)

| Tool | What is true today | Workaround |
|---|---|---|
| CCB (Church Community Builder) | It has an API, but access is requested from Pushpay by a developer, and a CCB Master Administrator must approve it once. There is no connector | Export a report from CCB as a spreadsheet and save it in `work/data/` (or attach it in a chat). The AI reads it from there |
| Subsplash (app, media, and website) | It has an API; documentation and access are requested through the church's Subsplash account manager. There is no connector | The AI reads public sermon and event pages on the website. For anything else, paste or export it |
| Pushpay (giving) | It has APIs that need Pushpay-issued access. There is no connector | Leave giving data out unless their role needs it. If it does, use exported reports, and keep them out of shared folders |
| Logos | No official API or connector | Export notes, clippings, or passage lists (Logos: Print/Export) and save or attach the file |
| RightNow Media and other tools | No known connector | Paste titles, links, or exports when a workflow needs them |

Never use an unofficial tool that asks for their password, and never install a third-party connector without telling them who made it.

## If something does not connect

- Not offered on their plan: say so plainly, and say the interview will cover it.
- Offered but fails: disconnect and reconnect once. If it still fails, note it and move on.
- Blocked by an administrator: tell them the church controls this, write down who to ask and the exact one-line request, and move on.

## When done

Give them one short list: connected, skipped, and waiting on someone. Then go to `setup/02-read-what-you-can-reach.md`.
