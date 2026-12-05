# Starlight AI Reels Kit — Agent Workflow Instructions

This workspace is a self-contained **AI Reel Ideation & Production Kit** for **Starlight Tech Services Pvt Ltd** (`starlight-india.com`).
It is designed to run **100% inside the user's AI coding assistant** (Antigravity, Claude Code, Cursor, Codex, or Gemini CLI).

---

## Step 0 — Prompt-Driven Folder Setup (First Run Inside Antigravity)
When the user opens this shared kit inside Antigravity and asks *"Help me set up this folder"* / *"Check setup"*:
1. Run one verification check confirming `python`, `node`, `ffmpeg`, `Pillow`, `edge-tts`, `npx -y hyperframes --version`, `assets/fonts/` (`HelveticaNeue*.ttf` + bundled font suite), `assets/images/`, and `references/` are available. (If `Pillow` or `edge-tts` is missing, offer/run `pip install Pillow edge-tts`.)
2. **ALWAYS Ask the User to Choose Between BOTH Voiceover Options:**
   Present both supported voiceover engines clearly and let the user pick (or configure both):
   - **Option A — VoiceStudio (Local Voice Cloning at `http://localhost:3900`):** Best for custom cloned brand/creator voices (e.g., `"test-1"`, `"SAHU"`) with $0 cloud API cost. Verify if VoiceStudio is running (`voicestudio status` or `http://127.0.0.1:3900`) and check available voice profiles (`voicestudio --json voices list`). *(Tip: If a cloned profile lacks `ref_text` or exceeds `20s`, pass a clean `10–15s` reference sample + verbatim `ref_text` via `/generate` or `--ref-audio` / `--ref-text` in `scripts/studio_voice.py`.)*
   - **Option B — Google AI Studio API Key (`GEMINI_API_KEY`):** Best cross-platform cloud option across Windows, macOS, and Linux (`gemini-2.5-flash-preview-tts` / `Charon`) with zero local GPU/VoiceStudio installation required. Check env or local gitignored `.env` (`GEMINI_API_KEY=...`); if missing and chosen, ask the user to paste their Google AI Studio key and write it **only** to `.env` (never tracked files).
   *(Note: If the user configures neither yet, `scripts/studio_voice.py` automatically falls back to `edge-tts` `en-IN-PrabhatNeural`.)*
3. Confirm readiness in a brief checklist (`references/contact-sheets/` benchmarks visible, selected VO option verified) and tell the user they are ready for **Step 1 (Research & Ideas)**.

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
   - **`products`** — Showcasing Starlight's products (**OmniOne Smart Real Estate OS**, 4 live chatbots + Business Agent Platform + Virtual Viewing features).
   - **`starlight`** — About Starlight Tech Services (`Connected Ecosystem`, `5 Quick Tech Fixes`, `If Starlight Built Your System`, `15 Ready Systems / 6 Industries`), modeled after **`knowledge/company/starlight-reels-blueprint.md`**.
   - **`general-tech`** — Timely AI/tech news & automation trends framed for Indian SMEs via **`knowledge/general-tech/trends-playbook.md`** + live web/Instagram research. *(Auto-freshness rule: check the `Last Auto-Updated` date inside `trends-playbook.md`; if >3 days old, run `python scripts/update_tech_trends.py` or `search_web` to refresh Section 5 automatically before pitching ideas.)*
3. Read the `knowledgeFiles` listed for that category, **`references/README.md`**, and **`.agents/skills/07-strategy-and-ideation/starlight-viral-research/SKILL.md`** (plus `generate-fresh-ideas/SKILL.md` for `general-tech`).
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
1. **Voiceover Engine Confirmation Gate:** If not already confirmed in this session, **explicitly ask the user which Voiceover Option to generate with**:
   - **Option A: VoiceStudio** (local cloned voice such as `test-1` / `SAHU` at `http://localhost:3900`), OR
   - **Option B: Google AI Studio API Key (`GEMINI_API_KEY`)** (`gemini-2.5-flash-preview-tts`).
2. **Record Selected Idea Immediately (`knowledge/used-ideas.md`):** Append the chosen idea (`Date`, `Category`, `Idea Title`, `Spoken Hook`, `Core Angle & Features Highlighted`, `CTA Keyword`, `Reel Output Folder`) as a new row in **`knowledge/used-ideas.md`** so it can never be recommended again.
3. Look up the chosen idea's category (`products`, `starlight`, or `general-tech`) in **`knowledge/categories.json`**, inspect **`references/ig-reels-9x16-safe-zone-guide.png`** and **`references/starlight-hud-lockup-reference.jpg`** for layout bounds only, and read **`references/README.md`**.
4. Read the assigned **`visualSkills`** + **`engineSkills`** (`.agents/skills/03-motion-and-code/hyperframes/SKILL.md`), keeping theme coherent per `.agents/skills/ROUTING.md`:
   - **Theme & Creative Direction (`starlight-white-ui-morph`):** `.agents/skills/08-clients-and-brands/starlight-white-ui-morph/SKILL.md` sets ONLY the **theme, palette, font (`Helvetica Neue`), safe zones, card-free top captions, and audio direction**.
   - **MANDATORY ORIGINALITY RULE (NEVER CLONE PRIOR REELS OR CONTACT SHEETS):** Never copy, trace, or reskin scenes, step charts, mobile chats, cards, or image assets from `references/contact-sheets/` or `reels/`. Start every new reel from a **blank visual canvas**, invent fresh script-specific visual metaphors and bespoke assets/photography/SVGs/3D props, and combine techniques from across `.agents/skills/` (`three-js`, `gsap-animation`, `motion-graphics`, `editorial-motion-reels`, `saas-explainer-motion`, `image-fetcher` / image generation) so every video looks completely original.
5. Produce the reel locally inside **`reels/<YYYY-MM-DD>-<slug>/`**:
   - **Voice & Synced Captions:** Author `voice_spec.json` (`text` for display captions + calm Hinglish/Devanagari `ttsText` per segment, `~0.94–0.98x` clear pacing). Run **`python scripts/studio_voice.py --engine <voicestudio|gemini|auto> --voice <voice> --spec voice_spec.json --out-dir assets/audio`**. Verify every spoken clip clearly before final mix!
   - **Audio Mix (`-14 LUFS`):** Mix voice + UI/Foley SFX + chill sidechain-ducked BGM (`-14 LUFS`, `TP <= -1.5 dBFS`) via **`node scripts/studio_audio.js --timing assets/audio/timing.json --voice assets/audio/voice_clean.wav --out assets/audio/master.wav`** (or layered `ffmpeg` mix matching `reels/2026-11-29-omnione-white-ui-morph/scripts/build_omnione_white_audio.py`).
   - **Visual & Brand Rules (`1080×1920`, `30 fps`):** Follow **`references/ig-reels-9x16-safe-zone-guide.png`** (`>= 220px` top, `>= 35px` sides, `100px` bottom-right exclusion, `>= 450px` bottom clear), bundled fonts from `assets/fonts/` (`HelveticaNeue*.ttf` for White UI-Morph & Starlight styles), `>= 28px` UI copy/buttons, crisp inline SVGs, **NO `01 / 10` slide/page numbering**, **NO `@starlight.slts` IG handle**, **NO unverified `™` marks** (`OmniOne`), and **`Star One` / `Ask Star`** client-safe naming.
   - **Originality Storyboard, Validate & Render:** First build a fresh pre-render storyboard matching the script's unique beats (verify **ZERO recycled layouts or copied visuals** from prior reels/contact sheets), then run `npx -y hyperframes check . --safe-zone reels` (`0` errors) -> `npx -y hyperframes render . -o renders/<slug>.mp4 --fps 30` -> extract `contact_sheet.jpg` + key transition frames via `ffmpeg` and inspect images + audio via `read_file` before delivering the final MP4.

---

## Knowledge & Reference Scaling Rules

- **Adding a New Product:** Create `knowledge/products/<product-slug>.md` (following the template in `knowledge/products/_index.md`) and add 1 row in `knowledge/products/_index.md`.
- **Adding New Category Visual Skills / References:** Place `<category>/<skill-name>/SKILL.md` under `.agents/skills/`, register in `.agents/skills/CATALOG.json`, `.agents/skills/ROUTING.md`, and `knowledge/categories.json`, and save a verified `6×5` contact sheet in `references/contact-sheets/`.

## Truthfulness Rules

- Only state verified product features, demo URLs, and platform capabilities documented in `knowledge/products/`.
- Never fabricate customer names, fake case-study revenue, or unverified metrics; frame example scenarios clearly as illustrative demos.
