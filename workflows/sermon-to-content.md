# Sermon to content

**Good for:** turning each Sunday's message into content the church can publish all week: a website article, social posts, a small group guide, and a newsletter blurb.

**Needs:** the sermon in text: a manuscript, the speaker's notes, or a transcript. Best sources, in order:
1. The manuscript or notes from the speaker.
2. The caption file from the church's own video channel (whoever manages the channel can download it from YouTube Studio).
3. The `watch` skill (Claude Code, needs yt-dlp and ffmpeg), on a message the church published itself.

Also: the sermon page link on the church website, the series name, and the voice profile for whoever the content speaks for.

## Steps (for the AI)

1. **Get the text.** Ask which source they have. Save it as `work/sermons/YYYY-MM-DD-title.md` (Claude Code) or keep it in the chat.
2. **Pull the core.** In under 150 words: the main text (book, chapter, verses), the big idea in one sentence, the three to five key points, one story or illustration, and the response the speaker asked for. Check every Scripture reference against the passage. Show it and ask if it is right.
3. **Write the website article** (600 to 1,000 words):
   - One clear question or topic a real person would search for, answered by the sermon (for example "What does the Bible say about anxiety?").
   - A title that says plainly what the article answers. A two-sentence summary at the top.
   - Short sections with plain headings. The main passage quoted with its reference and translation.
   - The speaker's words only where they appear in the text; never invent a quote.
   - A link to the full message, and one next step (join a group, plan a visit, a class).
   - Written for people, not for search engines. Google's guidance on helpful, people-first content is the standard: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
4. **Write 5 social posts:** one key quote (exact), one question for comments, one Scripture graphic text, one short story moment, and one invitation to the next service or group. Each under the platform's limit, with a suggested image or clip moment.
5. **Write the small group guide:** a 60-second recap, the passage, 5 to 7 discussion questions (observe, interpret, apply), one practice for the week, and a prayer prompt. See `study-guides.md` for the format.
6. **Write the newsletter blurb:** 80 to 120 words and one link.
7. **Deslop and voice check.** Run everything through the `deslop` skill in the church's or speaker's voice.
8. **DiscipleOS library (optional).** If DiscipleOS is connected with permission to change the library, draft this message as a lesson in its series (draft the series first if it is new): title, date, speaker, passages, the video link from the church's own channel, and a two-sentence summary from step 2. Show it, and add it only on a yes. Read it back to confirm it landed.
9. **Hand off.** Put everything in one place (`work/sermons/YYYY-MM-DD-title-content.md`), list who publishes each piece (from their profile), and stop. Apart from a library entry they approved in step 8, nothing is posted by the AI.

## Model and effort

Opus 5.5 at high effort for the core and the article, because it speaks for the church. Sonnet 5.5 at medium effort for the social variants and the blurb.

## Make it weekly (Claude Code)

A desktop scheduled task, Mondays or Tuesdays: "If a new sermon file is in work/sermons/inbox/, run workflows/sermon-to-content.md on it and leave the drafts. Publish nothing, and leave the DiscipleOS library step for my yes." Someone drops the manuscript or caption file into that folder each week.

## Publishing

The AI drafts; a person publishes to the website, the church app, and social media. The one exception is the DiscipleOS library entry in step 8, which the AI adds only after a yes. If the church's website has a blog or articles section, post one article a week, every week.

The full search plan (keyword research, a weekly publishing system built for search, and Google Business Profile growth for every church) is part of Emprise Digital's SEO service. See `../seo/README.md`.

## Never

Invent a quote, change the meaning of a passage, publish without the speaker's or communications team's OK, or use someone's story from the sermon without the church's permission.
