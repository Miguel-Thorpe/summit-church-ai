# Step 4: Personalize

For the AI: turn what you read and heard into two things they keep. Show each one, ask what is wrong, fix it, then help them save it.

## 1. Their ministry profile (long version)

Write it as one block titled `MY MINISTRY PROFILE`, under about 600 words:

```
MY MINISTRY PROFILE
Name and what to call me:
Church and role:
Who I lead and serve (roles and numbers, no private details):
How my work connects to the mission, strategy, and 2038 vision:
My 90-day win:
Current priorities (top 3):
Weekly rhythm (meetings, services, groups, deadlines):
Time drains to attack:
Discipleship approach (pathways, books, studies):
Tools I use, and which are connected:
Who sees my work, and who publishes where:
Care and privacy rules: (what the AI may and may not see or keep)
How I like answers:
Never do:
Always do: (for example: ask before sending, show sources, check Scripture references)
Voice notes: (3 to 5 traits; workflows/voice-profile has the full version)
Workflows to use often:
Open questions to revisit:
```

Only conclusions go in. No passwords, account numbers, private message text, counseling details, or anything about a minor.

## 2. Their instructions (short version)

Under 1,500 characters, written to the AI in the second person, for example: "I lead groups at one of the Summit churches. Keep answers short. Ask before drafting anything to members..." Include the 90-day win, top priorities, answer style, the care and privacy rules, the never-do list, "Use the Summit Church AI Kit workflows when they fit," and "Load a skill when it plainly matches the task, not on a small chance; whole skills cost a lot of usage."

## 3. Make the kit theirs

Rewrite the parts of the kit they will use most so they fit their church and role:
- In the profile, name the 3 to 5 workflows that matter most to them, with their own details (their series rhythm, their groups, their reporting).
- **Claude Code:** offer to turn their top one or two workflows into personal skills with the `writing-skills` method, saved in `~/.claude/skills/` (for example a `sermon-to-content` skill that already knows their church's voice and where articles get published). Show the skill text and get a yes before saving.

## 4. Save it where their app keeps it

**Claude Code**
1. Save the long profile as `CLAUDE.md` in their work folder (it loads in every session they open there). Show the exact text first and get a yes.
2. Optional: save the short version to `~/.claude/CLAUDE.md` so it applies in every folder. Ask first; that file may already hold other instructions, so add to it, never replace it.

**Claude chat**
1. In a Project (for example "Summit ministry"), paste the long profile into the Project instructions, or add it to Project knowledge as `my-ministry-profile.md`.
2. Optional, for chats outside the Project: Settings, then the preferences or instructions box. Paste the short version.

**ChatGPT (chat or Work)**
1. In a Project, paste the long profile into the Project instructions, or upload it as a file.
2. Optional: Settings, then Personalization or Custom instructions. Paste the short version.

**Copilot or any other app**
Use its custom instructions or saved memory setting for the short version, if it has one, and keep the long profile in OneNote or a Word file to paste at the start of chats.

## 5. Confirm

Ask them to open a second chat or session in the same place, type "What do you know about me?", then come back to this chat and tell you what it said. If the answer matches, this step is done. If not, check where it was saved and fix it. If a second session is not easy for them, skip the test; check it at their next visit instead.

Tell them: "Once a month, say 'update my profile' and I will ask what changed." Add that line under Open questions.

Then go to `setup/05-game-plan.md`.
