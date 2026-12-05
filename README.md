# Starlight AI Reels Kit (Shareable Local Agent Workspace)

Shareable folder for generating Instagram Reels locally inside **Antigravity**, **Claude Code**, **Cursor**, or **Gemini CLI**—with built-in visual references, contact sheets, and dual Voiceover engine support (**Local VoiceStudio** OR **Google AI Studio `GEMINI_API_KEY`**).

---

## 1. Setup Inside Antigravity (Prompt-Driven + Dual Voiceover Choice)

Open this folder in Antigravity and ask:
- *"Help me set up this folder and verify everything needed for reels"*

During setup (and before generating voiceovers), Antigravity will check dependencies and **ask you to choose between both Voiceover options**:
1. **Option A — Local VoiceStudio (`http://localhost:3900`):** Cloned custom brand voices (`test-1`, `SAHU`) running locally via OmniVoice with Whisper verification (`0` cloud API cost).
2. **Option B — Google AI Studio API Key (`GEMINI_API_KEY`):** Cloud studio Hinglish/English narration via `gemini-2.5-flash-preview-tts` (`Charon`) saved cleanly in your local gitignored `.env` (`works cross-platform on Windows, macOS, and Linux with no local GPU needed`).
*(If neither is configured yet, `scripts/studio_voice.py` provides an automatic `edge-tts` fallback.)*

What the kit uses (checked automatically):
- **Python 3.10+** (`Pillow`, `edge-tts` fallback) + **Node.js 20+** (`npx -y hyperframes`) + **FFmpeg**
- **Bundled Fonts (`assets/fonts/`):** `HelveticaNeue*.ttf` (used by **White Studio UI-Morph** & Starlight client skills), `Plus Jakarta Sans`, `Instrument Serif`, `JetBrains Mono`, `Bodoni Moda`

---

## 2. Live 2-Step Workflow (Research -> Produce Reel)

### Step 1 — Run Live Instagram Research + Pick an Idea
Ask:
- *"Run the viral research skill on Instagram and give me 3 reel ideas for our OmniOne / Real Estate / Retail / Hospital products"*
- *(Or)* *"Give me reel ideas about Starlight as a company"*
- *(Or)* *"Research today's top AI/tech news and give me general tech reel ideas"*

If Instagram shows a login wall, Antigravity opens `instagram.com` in the splitscreen browser pane, pauses cleanly so you can sign in manually, and then visibly browses live creator profiles & reels to return **3–5 numbered ideas (`Idea 1`, `Idea 2`, `Idea 3`...)**.

### Step 2 — Produce a Reel From Any Selected Idea
Just reply:
- *"Make a reel using idea 2"*

Antigravity confirms your **Voiceover choice (`VoiceStudio` or `Google AI Studio API Key`)**, loads the matching category knowledge + **`.agents/skills/08-clients-and-brands/starlight-white-ui-morph/SKILL.md`** theme direction (`Helvetica Neue`, Starlight logo palette, card-free top captions, IG safe-zone framing) + creative graphic skills across `.agents/skills/` (`three-js`, `gsap-animation`, `motion-graphics`, `ui-morph-reel`, `image-fetcher`, etc.) to design **100% fresh, script-specific visuals** (never cloning past contact sheets), synthesizes calm clear narration + `-14 LUFS` SFX/BGM mix, runs `hyperframes check --safe-zone reels`, renders `renders/<slug>.mp4`, and inspects the storyboard/contact sheet before delivery.

---

## 3. Folder Structure

- `AGENTS.md` / `CLAUDE.md` — Agent setup, Dual VO Selection Gate (`VoiceStudio` vs `Google AI Studio API Key`), live Instagram workflow & 2-step reel rules
- **`references/`** — Visual benchmark gallery for Antigravity & editors: **`ig-reels-9x16-safe-zone-guide.png`**, **`starlight-hud-lockup-reference.jpg`**, storyboard plan, and rendered **contact sheets** across all production styles (`omnione-white-ui-morph-final-sheet.jpg`, `omnione-hybrid-visual-sheet.jpg`, `real-estate-vr-showroom-sheet.jpg`, `visicalc-documentary-v3-sheet.jpg`)
- `.agents/skills/` — Complete **43-skill library** (`CATALOG.json`, `ROUTING.md`, including current **`08-clients-and-brands/starlight-white-ui-morph`**, `starlight-hybrid-visual`, `starlight-tech-services`, `starlight-doc-style`, `ui-morph-reel`, and `starlight-viral-research`)
- `knowledge/categories.json` — Maps `products`, `starlight`, and `general-tech` to their knowledge + visual skills + reference benchmarks
- **`knowledge/used-ideas.md`** — Permanent log of selected & produced reel ideas (checked before every brainstorm so ideas never repeat)
- **`knowledge/general-tech/trends-playbook.md`** + **`.github/workflows/update-tech-trends.yml`** — Twice-weekly auto-updating tech radar (Monday & Thursday 9:00 AM IST, plus local fallback)
- `knowledge/products/` — `omnione-smart-real-estate-os.md` + 4 live chatbots (`real-estate-bot.md`, `hospital-clinic-bot.md`, `retail-customer-bot.md`, `retail-staff-assistant.md`) + `bap-platform-core.md` + `_index.md`
- `knowledge/company/` — Company profile & reference reel blueprint (`starlight-reels-blueprint.md`)
- `assets/` — Bundled `HelveticaNeue*.ttf`, `Plus Jakarta Sans`, `Instrument Serif`, `JetBrains Mono`, `Bodoni Moda`, `gsap.min.js`, Starlight logos, and curated showroom assets
- `scripts/` — `studio_voice.py` (supports **VoiceStudio**, **Google AI Studio `GEMINI_API_KEY`**, and **`edge-tts`**), `studio_audio.js` (`-14 LUFS` SFX + ducked BGM master), `update_tech_trends.py`
- **`reels/`** — Full working reference productions:
  - **`reels/2026-11-29-omnione-white-ui-morph/`** — Latest White Studio UI-Morph flagship reel (`starlight-omnione-white-reel.mp4` + `contact_sheet.jpg` + two-act transparent HyperFrames compositions + scripts)
  - **`reels/2026-11-27-real-estate-viewing-vr/`** — Interactive 4-in-1 Virtual Viewing Showroom reel

---

## 4. Extending This Kit (Team Guide)

- **To add a new Starlight product**: Drop `<product-slug>.md` into `knowledge/products/` and add 1 row to `knowledge/products/_index.md`.
- **When you finish a new visual style or benchmark reel**: Save `SKILL.md` under `.agents/skills/`, add its contact sheet under `references/contact-sheets/`, update `.agents/skills/CATALOG.json` + `.agents/skills/ROUTING.md` + `knowledge/categories.json`.
