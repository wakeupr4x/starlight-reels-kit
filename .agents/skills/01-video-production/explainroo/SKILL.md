---
name: explainroo
description: Make an explainer video (MP4) with a voice-over using explainroo. The voice is made on this computer and no API key is needed. Use when the user asks for an explainer, how-to, walkthrough, launch or tutorial video, an animated diagram with a voice-over, or a short for YouTube, Reels or TikTok.
---
# explainroo for coding agents

Run explainroo with `npx --yes explainroo`. Requires Node.js 20.11+, ffmpeg, and Chrome/Chromium.

1. `npx --yes explainroo init videos/<name> --theme studio --size 16:9 --title "..."`
2. Write `script.md`, then run `npx --yes explainroo voice videos/<name>` and `words videos/<name>`.
3. Author `scenes.js`, then run `check`, `still`, `sheet`, `render`, and `verify`.
