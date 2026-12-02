---
name: watching-videos
description: Use when the user pastes a video link (YouTube, Loom, Vimeo, TikTok, X, Twitch), points at a local video or screen recording (.mp4, .mov, .mkv, .webm), asks what is in a video, asks how something shown on screen was built, or when a browser, UI, or tooling task has failed twice and a demonstration video exists that shows the working flow.
---

# Watching videos

A trigger for a video-watching plugin skill. Many plugin descriptions are mechanism-heavy and do not auto-fire on the way people actually phrase these requests.

## What to do

If you have a watch plugin installed (for example a skill named `watch` that downloads a video, extracts frames, and pulls the transcript), invoke it with the video source and the user's question, then follow that skill exactly. If no such plugin is installed, say so and ask for a transcript or a few screenshots instead of guessing at the video's content.

## Rules that ride along

- Check the plugin's documented requirements (for example the supported ffmpeg version) before installing or upgrading anything it depends on.
- Failing-task reflex: when a UI or tooling task fails twice, search for a demonstration video, watch only the relevant window with start and end times, and retry from what was actually on screen. Label anything unverified.
- Videos over 10 minutes: ask which section matters, or pick the section from the transcript, before spending tokens on a sparse full scan.
