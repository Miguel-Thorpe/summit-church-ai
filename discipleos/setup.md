# DiscipleOS setup

For the AI: walk the leader through this one step at a time. Say what each step does in one sentence before they do it. Once DiscipleOS is connected, you do most of the setup for them through the connection, one item at a time, each after their yes.

DiscipleOS is a discipleship app for churches and the people in them (ages 13 and up). People see their own growth, and leaders see what people choose to share with them.

## What is live today

- A church page: description, mission, service times, address, website, livestream link, and logo
- Events people can add to their calendar, one-time or repeating
- Announcements
- Groups
- A library of sermon series and courses, with lessons (video link, Scripture passages, notes)
- Assessments: Life Map, Spiritual Gifts, and Serving (people choose what to share with their leaders)
- Identity habits
- A discipleship tree, so leaders see who is discipling whom
- A church dashboard for leaders, with a Planning Center connection for service times
- Feedback: shake the phone, or use Settings, to report anything

Only promise what is on this list. If they ask about a feature that is not here, say you will check, and do not guess.

## Who does what

| The leader does it (the AI does not) | The AI does it, with their yes on each item |
|---|---|
| Install the app and create their account | Review what DiscipleOS read from the church website, and keep or dismiss each piece |
| Type the sign-in code DiscipleOS sends | Fill in the church page from their confirmed ministry facts |
| Choose what the AI may see and change, on the approval screen | Create their groups and group listings |
| Select Connect Planning Center on the dashboard | Create events (one-time or repeating), and edit or cancel them |
| Send invites to people themselves | Post a welcome announcement |
| Set up giving and the page's visibility (overseers, on the dashboard) | Add sermon series and messages to the library |
| | Match people to their Planning Center records |
| | Create leader invite links and review title requests (overseers and admins) |

**What limits the AI:**
- Any leader with a verified title can connect and read their church community.
- Every change needs two things: the permission turned on at the approval screen (all change permissions start off), and the leader's yes on that item.
- Changing the church page, inviting leaders, and reviewing title requests are for the church's overseers and admins. If DiscipleOS refuses a change, say so in plain words and give the leader a draft to send to their overseer.
- The AI never touches giving.

## Step 1: Get the app and an account

- **iPhone:** through TestFlight, Apple's app for trying new apps. The invite link they received walks them in.
- **Android:** the invite link they received says how to get the app. If it does not, they ask whoever invited them.

They create their account in the app with the email they will use to connect the AI, and join their church's community. If their church is not in DiscipleOS yet, the church starts at https://www.discipleos.com/start and DiscipleOS sets it up with them on a call; pause the DiscipleOS steps until then.

## Step 2: Check the leader title

Connecting a church community to an AI needs a verified leader title. Leaders hold one of three titles: overseer, admin, or leader. Overseers and admins set up the church; leaders lead groups and people. If their community does not show up when they connect, they ask the church's DiscipleOS overseer to give them a title on the dashboard's Titles page.

## Step 3: Connect DiscipleOS to their AI

Connected, the AI can read the church community, groups, events, the library, the discipleship tree, and the assessment results people chose to share, all through the leader's own consent-checked view. It never sees contact details.

The connector address below is DiscipleOS's own server. It is published on https://www.discipleos.com/developers, so a leader or IT admin can confirm it there.

**Claude (desktop app or claude.ai):**
1. Customize (or Settings), then Connectors, then Add custom connector. On a Claude Team or Enterprise plan, an owner adds it once under Organization settings, then Connectors, and the leader selects Connect. Claude's Free plan allows one custom connector.
2. Name: `DiscipleOS`. URL: `https://journeyos-soul-profile.fly.dev/mcp`. If Claude asks how to sign in, choose Sign in when needed and Register automatically.
3. Ask Claude something about the church community. When the Connect card appears, select it, enter the email and the code DiscipleOS sends, then use the approval screen (below).

**Claude Code:** a connector added in their Claude account also shows up in Claude Code when they are signed in with that account. Or run:

```bash
claude mcp add --transport http discipleos https://journeyos-soul-profile.fly.dev/mcp
```

Then they type `/mcp` and sign in with the emailed code. If that does not work, use the Claude app steps above.

**ChatGPT:** custom connectors are added at chatgpt.com in a browser: Plugins, then Add custom MCP server, with OAuth sign-in and the same URL. Business, Enterprise, and Edu plans can use it fully; Pro can read only; Plus, Go, and Free cannot add one.

**The approval screen.** They pick their church community, then choose what the AI may do. Permissions to change things start unchecked. They turn on only what they want you to set up now (for example the church page, groups, events, announcements, and the library) and leave the rest off, including anything about giving. To change this later, they disconnect with one click on the dashboard's Integrations page and connect again.

**Test it:** "Show my DiscipleOS community and list my groups." Call it connected only if that works.

**In Claude Code on Auto or Bypass permissions,** Claude does not stop to ask before it uses DiscipleOS. Your yes rule in Step 4 is what protects them, and the permissions they chose on the approval screen are the hard limit.

## Step 4: Set up the church with them (you do the work)

Use the confirmed ministry facts from `setup/02-read-what-you-can-reach.md` (Claude Code and ChatGPT Work: `work/ministry-facts.md`). For each item below:
- Show exactly what you will create or change, every field.
- Make the change only after a clear yes for that item.
- Read it back from DiscipleOS to confirm it landed, and say in one line what is done.
- If a change is refused, say why in plain words and give them a draft for whoever can make it.

1. **Website reads** (overseers and admins). List what DiscipleOS read from the church website (description, mission, photo). Show each next to the confirmed facts, and keep or dismiss it on their word.
2. **Church page** (overseers and admins). Draft the description, mission, service times, address, website line, and livestream link (YouTube or Resi). Show the full set in one message, and apply only the lines they approve. Leave the logo to them unless they ask, and leave the page's visibility to the overseer.
3. **Groups.** Draft the groups they lead: name, who it is for, day, time, and place. Create each one on a yes. If they are not an overseer or admin, a new group can wait for church leadership to list it; say so when you read it back, so it does not look like a failure.
4. **Events.** Draft the weekly service and their group meetings as repeating series, plus the next big event on their calendar. Create each on a yes. Canceling an event needs its own yes, every time.
5. **Library** (optional). Add the current sermon series and its messages: title, date, speaker, passages, and the video link from the church's own channel. `../workflows/sermon-to-content.md` keeps it current every week.
6. **Welcome announcement.** Draft it in their voice, show it, and post it on a yes.

Prefer to do it by hand? Everything above can also be done on the dashboard at https://discipleos.com/dashboard/start. They sign in with the email or mobile number on their account; DiscipleOS sends a code, and there is no password to remember.

## Step 5: Planning Center (optional)

On the dashboard's Integrations page, they select Connect Planning Center (only they can do this). It reads the church's service times from Planning Center. If Planning Center is also connected to their AI (`../setup/01-connect-your-tools.md`), you can match people in DiscipleOS to their Planning Center records, one at a time, each on a yes. CCB, Pushpay, and Breeze records can be matched the same way.

## Step 6: Invite the first people

Start small: the leader's own group, or the leaders they disciple. Each person joins, takes the Life Map assessment, and chooses what to share. The discipleship tree grows as leaders add the people they disciple. Overseers and admins can have you create a leader invite link, on a yes, for each new leader; the leader sends it themselves.

## Step 7: Put it to work

- `../workflows/discipleship-plans.md`: personal plans from shared assessments and identity habits.
- `../workflows/events-and-campaigns.md`: events and announcements, drafted for approval.
- `../workflows/sermon-to-content.md`: each week's message, including the library entry.
- `../workflows/ministry-dashboard.md`: discipleship numbers next to the rest of the ministry.

For developers: the DiscipleOS API, community keys, and webhooks are documented at https://www.discipleos.com/developers

## Never

- Create, change, or cancel anything in DiscipleOS without the leader's clear yes, one item at a time.
- Touch giving.
- Read what a person did not choose to share.
- Put a DiscipleOS invite link or code anywhere public.
