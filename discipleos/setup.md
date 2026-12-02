# DiscipleOS setup

For the AI: walk the leader through this one step at a time. Say what each step does in one sentence before they do it.

DiscipleOS is a discipleship app for churches and the people in them (ages 13 and up). People see their own growth, and leaders see what people choose to share with them.

## What is live today

- A church page, with events people can add to their calendar
- Announcements
- Groups
- Assessments: Life Map, Spiritual Gifts, and Serving (people choose what to share with their leaders)
- Identity habits
- A discipleship tree, so leaders see who is discipling whom
- A church dashboard for leaders
- Feedback: shake the phone, or use Settings, to report anything

Only promise what is on this list. If they ask about a feature that is not here, say you will check, and do not guess.

## Step 1: Get the app

- **iPhone:** through TestFlight, Apple's app for trying new apps. The invite link they received walks them in.
- **Android:** on Google Play.

## Step 2: Set up the church (leaders)

1. Open https://discipleos.com/dashboard/start and sign in with the email or mobile number on their DiscipleOS account. DiscipleOS sends a code; there is no password to remember.
2. Leaders hold one of three titles: overseer, admin, or leader. Overseers and admins set up the church; leaders lead groups and people.
3. Fill in the church page: description, mission, service times, and the first events.
4. Create the first groups. Start with the groups this leader already leads.
5. Optional: on the dashboard's Integrations page, select Connect Planning Center. It reads the church's service times from Planning Center.

## Step 3: Invite the first people

Start small: the leader's own group, or the leaders they disciple. Each person joins, takes the Life Map assessment, and chooses what to share. The discipleship tree grows as leaders add the people they disciple.

## Step 4: Connect DiscipleOS to Claude

This lets the AI read the church community, groups, events, the discipleship tree, and the shared assessment results the leader allows, all through the leader's own consent-checked view. It never sees contact details. Connecting a church community is for its leaders: if their community does not appear when they sign in, ask the church's DiscipleOS overseer or admin to check their leader title.

The connector address below is DiscipleOS's own server. It is published on https://www.discipleos.com/developers, so a leader or IT admin can confirm it there.

**Claude app or claude.ai:**
1. Customize (or Settings), then Connectors, then Add custom connector. On a Claude Team or Enterprise plan, an owner adds it once under Organization settings, then Connectors, and the leader selects Connect.
2. Name: `DiscipleOS`. URL: `https://journeyos-soul-profile.fly.dev/mcp`. If Claude asks how to sign in, choose Sign in when needed and Register automatically.
3. Ask Claude something about the church community. When the Connect card appears, select it, enter the email and the code DiscipleOS sends, choose the community and what Claude may see, then select Allow.
4. Ability to create or change things (write access) starts turned off. Leave it off until they are comfortable; turn on only what they want.

**Claude Code:** a connector added in their Claude account also shows up in Claude Code when they are signed in with that account. Or run:

```bash
claude mcp add --transport http discipleos https://journeyos-soul-profile.fly.dev/mcp
```

Then type `/mcp` and sign in with the emailed code. If that does not work, use the Claude app steps above.

**Test it:** "Show my DiscipleOS community and list my groups." Call it connected only if that works.

## Step 5: Put it to work

- `../workflows/discipleship-plans.md`: personal plans from shared assessments and identity habits.
- `../workflows/events-and-campaigns.md`: events and announcements, drafted for approval.
- `../workflows/ministry-dashboard.md`: discipleship numbers next to the rest of the ministry.

For developers: the DiscipleOS API, community keys, and webhooks are documented at https://www.discipleos.com/developers

## Never

Create, change, or cancel anything in DiscipleOS without the leader's clear yes, one item at a time. Never read what a person did not choose to share.
