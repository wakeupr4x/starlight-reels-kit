# Starlight AI Reels Kit (Shareable Local Agent Workspace)

Shareable folder for generating Instagram Reels locally inside **Antigravity**, **Claude Code**, **Cursor**, or **Gemini CLI**—with **zero server or studio app setup needed**.

---

## 1. Setup Inside Antigravity (Prompt-Driven)

Open this folder in Antigravity and ask:
- *"Help me set up this folder and verify everything needed for reels (here is my Gemini API key: `<YOUR_KEY>`)"*

What the kit uses (checked automatically):
- **Python 3.10+** (`Pillow`, `edge-tts` fallback) + **Node.js 20+** (`npx -y hyperframes`) + **FFmpeg**
- **`GEMINI_API_KEY`** (in env or local `.env`) — powers studio-grade Hinglish narration via **`gemini-2.5-flash-preview-tts` (`Charon`)** inside `scripts/studio_voice.py`

---

## 2. Live 2-Step Workflow (Research -> Produce Reel)

### Step 1 — Run Live Instagram Research + Pick an Idea
Ask:
- *"Run the viral research skill on Instagram and give me 3 reel ideas for our Real Estate / Retail / Hospital products"*
- *(Or)* *"Give me reel ideas about Starlight as a company"*
- *(Or)* *"Research today's top AI/tech news and give me general tech reel ideas"*

If Instagram shows a login wall, Antigravity opens `instagram.com` in the splitscreen browser pane, pauses cleanly so you can sign in manually, and then visibly browses live creator profiles & reels to return **3–5 numbered ideas (`Idea 1`, `Idea 2`, `Idea 3`...)**.

### Step 2 — Produce a Reel From Any Selected Idea
Just reply:
- *"Make a reel using idea 2"*

The agent automatically loads the matching category knowledge & skills (following the benchmark craft of `reels/2026-11-27-real-estate-viewing-vr/`), generates natural Hinglish Gemini TTS audio (`Charon`), mixes `-14 LUFS` SFX + BGM, applies `@starlighttech.in` centered branding (no `01/05` page numbers, `Star One` / `Ask Star` naming), runs `hyperframes check --safe-zone reels`, and renders `renders/<slug>.mp4`.

---

## 3. Folder Structure

- `AGENTS.md` / `CLAUDE.md` — Agent setup, live Instagram login workflow & 2-step reel rules
- `.agents/skills/` — Complete 41-skill library (`CATALOG.json`, `ROUTING.md`, research & visual/motion skills)
- `knowledge/categories.json` — Maps `products`, `starlight`, and `general-tech` to their knowledge + visual skills
- **`knowledge/used-ideas.md`** — Permanent log of selected & produced reel ideas (checked before every brainstorm so ideas never repeat)
- **`knowledge/general-tech/trends-playbook.md`** + **`.github/workflows/update-tech-trends.yml`** — Twice-weekly auto-updating tech radar (Monday & Thursday 9:00 AM IST, plus local fallback)
- `knowledge/products/` — All 4 live chatbots (`real-estate-bot.md` incl. 4-in-1 Virtual Viewing Showroom, `hospital-clinic-bot.md`, `retail-customer-bot.md`, `retail-staff-assistant.md`) + `bap-platform-core.md` + `_index.md`
- `knowledge/company/` — Company profile & reference reel blueprint (`starlight-reels-blueprint.md`)
- `assets/` — Bundled fonts (`Plus Jakarta Sans`, `Instrument Serif`, `JetBrains Mono`, `Bodoni Moda`), `gsap.min.js`, Starlight logos, and curated showroom assets
- `scripts/` — `studio_voice.py` (`gemini-2.5-flash-preview-tts` `Charon` + `edge-tts` fallback), `studio_audio.js` (`-14 LUFS` SFX + ducked BGM master), `update_tech_trends.py`
- `reels/` — Reference production reel (`2026-11-27-real-estate-viewing-vr`) and newly generated reels

---

## 4. Extending This Kit (Team Guide)

- **To add a new Starlight product**: Drop `<product-slug>.md` into `knowledge/products/` and add 1 row to `knowledge/products/_index.md`.
- **When your editor finishes a category-specific skill**: Drop `<skill>/SKILL.md` into `.agents/skills/`, update `.agents/skills/CATALOG.json`, and point `knowledge/categories.json` + `.agents/skills/ROUTING.md` to it.
