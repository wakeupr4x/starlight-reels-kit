# Starlight AI Reels Kit — Agent Workflow Instructions

This workspace is a self-contained **AI Reel Ideation & Production Kit** for **Starlight Tech Services Pvt Ltd** (`starlight-india.com`).
It is designed to run **100% inside the user's AI coding assistant** (Antigravity, Claude Code, Cursor, Codex, or Gemini CLI)—with no external web dashboard or server required.

---

## Step 0 — Prompt-Driven Folder Setup (First Run Inside Antigravity)
When the user opens this shared kit inside Antigravity and asks *"Help me set up this folder"* / *"Check setup"*:
1. Run one verification check confirming `python`, `node`, `ffmpeg`, `Pillow`, `edge-tts`, `npx -y hyperframes --version`, and bundled `assets/fonts/` + `assets/images/` are available. (If `Pillow` or `edge-tts` is missing, offer/run `pip install Pillow edge-tts`.)
2. Check if `GEMINI_API_KEY` is set in environment variables or a local root `.env` file (`GEMINI_API_KEY=...`, already `.gitignore`d). If missing, ask the user once if they want to paste a Gemini API key so `scripts/studio_voice.py` uses natural **`gemini-2.5-flash-preview-tts` (`Charon`)** Hinglish speech automatically instead of `edge-tts`. (If they pass a key in chat, save it only to local gitignored `.env`, never inside tracked scripts/docs.)
3. Confirm readiness in a brief checklist and tell the user they are ready for **Step 1 (Research & Ideas)**.

---

## Core Two-Step User Workflow

### Step 1 — Live Splitscreen Research & Ideation Prompt
When the user asks something like:
- *"Give me reel ideas related to our products (run research skill)"*
- *"Give me reel ideas about Starlight as a company"*
- *"Research viral reels and give me general tech reel ideas"*

Follow this sequence:
1. **Check `knowledge/used-ideas.md` FIRST (No-Repeat Rule):** Read every logged reel angle and hook already used. Never suggest the same idea, hook+product angle, or core feature story twice.
2. Check **`knowledge/categories.json`** to match the request to one of the **3 Categories**:
   - **`products`** — Showcasing one of Starlight's products (4 live chatbots + Business Agent Platform + OmniOne Virtual Viewing features).
   - **`starlight`** — About Starlight Tech Services (`Connected Ecosystem`, `5 Quick Tech Fixes`, `If Starlight Built Your System`, `15 Ready Systems / 6 Industries`), modeled after **`knowledge/company/starlight-reels-blueprint.md`**.
   - **`general-tech`** — Timely AI/tech news & automation trends framed for Indian SMEs via **`knowledge/general-tech/trends-playbook.md`** + live web/Instagram research. *(Auto-freshness rule: check the `Last Auto-Updated` date inside `trends-playbook.md`; if >3 days old, run `python scripts/update_tech_trends.py` or `search_web` to refresh Section 5 automatically before pitching ideas.)*
3. Read the `knowledgeFiles` listed for that category and **`.agents/skills/07-strategy-and-ideation/starlight-viral-research/SKILL.md`** (plus `generate-fresh-ideas/SKILL.md` for `general-tech`).
4. **Run Live Splitscreen Instagram Research (`browser` subagent, `Model: "flash"`):**
   - Launch `browser` to `https://www.instagram.com/` visibly in Antigravity's splitscreen browser pane so the user sees the research live.
   - **Login Prompt Rule:** If Instagram displays a login screen or guest wall, pause immediately, **ask the user clearly in chat to log in to Instagram inside the visible Antigravity browser pane and reply once logged in**, and then call `send_message` on that **same open browser subagent (`conversationId`)** to resume browsing target creator pages/tags/reels (`>= 3.0x` outlier math).
5. Present **3–5 numbered NEW reel ideas (`Idea 1`, `Idea 2`, `Idea 3`...)** verified against `knowledge/used-ideas.md` with:
   - Category & specific product/feature or verified outlier reference
   - Hook Formula + 0–3s Spoken & On-Screen Hook
   - Concise beat-by-beat narrative + why it works
   - Suggested CTA / Comment keyword

### Step 2 — Production Prompt (`"Make a reel using idea (1, 2, 3...)"`)
When the user replies:
- *"Make a reel using idea 2"* (or *"Make a reel on idea 1"*, *"Build idea 3"*)

Follow this sequence:
1. **Record Selected Idea Immediately (`knowledge/used-ideas.md`):** Append the chosen idea (`Date`, `Category`, `Idea Title`, `Spoken Hook`, `Core Angle & Features Highlighted`, `CTA Keyword`, `Reel Output Folder`) as a new row in **`knowledge/used-ideas.md`** so it can never be recommended again.
2. Look up the chosen idea's category (`products`, `starlight`, or `general-tech`) in **`knowledge/categories.json`**.
2. Read **ONLY that category's assigned `visualSkills`** + **`engineSkills`** (`.agents/skills/03-motion-and-code/hyperframes/SKILL.md`), keeping context lean per `.agents/skills/ROUTING.md`:
   - For **`products`**: load `starlight-hybrid-visual` (reference baseline: **`reels/2026-11-27-real-estate-viewing-vr/index.html`**) OR `starlight-doc-style` / `starlight-tech-services` — never mix unrelated themes.
   - For **`starlight`**: load `saas-explainer-motion` (light-mode connected ecosystem UI matching `starlight-reels-blueprint.md`).
   - For **`general-tech`**: load `editorial-motion-reels` (clean editorial diagram/news breakdown).
3. Produce the reel locally inside **`reels/<YYYY-MM-DD>-<slug>/`**, matching the reference craft bar in **`reels/2026-11-27-real-estate-viewing-vr/`**:
   - **Voice & Synced Captions:** Author `voice_spec.json` with tight Hinglish `text` (for captions) AND crisp Devanagari-Hindi + English `ttsText` per segment (e.g. `"AI खुद answer करता है और suggestions भी देता है."`). Run **`python scripts/studio_voice.py --spec voice_spec.json --out-dir assets/audio`** (automatically uses **`gemini-2.5-flash-preview-tts` `Charon`** whenever `GEMINI_API_KEY` is in `.env` or environment, else `edge-tts`).
   - **Audio Mix (`-14 LUFS`):** Mix voice + procedural UI SFX + sidechain-ducked BGM via **`node scripts/studio_audio.js --timing assets/audio/timing.json --voice assets/audio/voice_clean.wav --out assets/audio/master.wav`** (verify `I ~ -14 LUFS`, `TP <= -1.5 dBFS`).
   - **Visual & Brand Rules:** Build `1080×1920` (`30 fps`) HyperFrames composition using bundled fonts (`Plus Jakarta Sans` + `Instrument Serif` + `JetBrains Mono` from `assets/fonts/`), `>= 28px` text everywhere, crisp inline SVGs (no missing unicode glyphs), centered **`@starlighttech.in`** pill below captions, **NO `01 / 05` page numberings**, and **`Star One` / `Ask Star`** client-safe naming (never `Avinash`, `Avinash Chitwan`, or `Ask Avi`).
   - **Validate, Render & Inspect:** Run `npx -y hyperframes check . --safe-zone reels` -> `npx -y hyperframes render . -o renders/<slug>.mp4 --fps 30 --workers 2` -> extract `contact_sheet.jpg` + key frames via `ffmpeg` and inspect images + audio via `read_file` before delivering the final MP4.

---

## Knowledge Scaling Rules

- **Adding a New Product**: Create `knowledge/products/<product-slug>.md` (following the template in `knowledge/products/_index.md`) and add 1 row in `knowledge/products/_index.md`.
- **Adding New Category Visual Skills**: Place `<category>/<skill-name>/SKILL.md` under `.agents/skills/`, update `.agents/skills/CATALOG.json`, and register it in `knowledge/categories.json` + `.agents/skills/ROUTING.md`.

## Truthfulness Rules

- Only state verified product features, demo URLs, and platform capabilities documented in `knowledge/products/`.
- Never fabricate customer names, fake case-study revenue, or unverified metrics; frame example scenarios clearly as illustrative demos.
