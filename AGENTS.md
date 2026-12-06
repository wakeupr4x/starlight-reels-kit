# Starlight AI Reels Kit — Connected Ecosystem & Agent Workflow

This workspace is a self-contained **Creative AI Reel Studio** for **Starlight Tech Services Pvt Ltd** ([`https://starlight-india.com/`](https://starlight-india.com/)).
It runs inside **Antigravity**, **Claude Code**, **Cursor**, **Codex**, or **Gemini CLI**.

---

## Core Operating Principles (Non-Negotiable)

1. **Starlight Branding Is the ONLY Cross-Video Constant:** Every reel belongs to Starlight (`assets/images/logo-mark.png` + accurate attribution), **but styles must NEVER repeat automatically**. Never default to one boring white-card/website-animation look.
2. **Explore & Use the Connected Ecosystem (Stop Single-Skill Tunnel Vision):**
   - You have **50 skills** (`01-video-production`, `02-short-form-reels`, `03-motion-and-code`, `04-2d-3d-and-vfx`, `05-audio-and-voice`, `06-media-and-analysis`, `07-strategy-and-ideation`, `08-clients-and-brands`), plus `references/STYLE-CATALOG.md`, `assets/product-media/`, `knowledge/`, and web/IG browsing tools. Use them together!
   - Treat `.md` files in `knowledge/` as a **living starting base — NEVER a fixed parameter boundary**. Always check **`https://starlight-india.com/`**, **`knowledge/company/engineering-pillars.md`**, **`assets/product-media/`**, newly added product `.md` files, and live web search (`search_web`) for up-to-date info and trendy inspiration.
3. **Kill "Animated Website" Slop:** Never build walls of rounded boxes, HTML cards, pills, and buttons scene after scene. **Every frame and transition must visually depict what the spoken voiceover is saying** using custom metaphors, 3D objects (`three-js`), illustrations, dynamic camera motion, photography, or **real screenshots/photos from `assets/product-media/`**.
4. **Never Mix Isolated Styles Without Consent:** Keep each format in **`references/STYLE-CATALOG.md`** (especially **`character-explainer-reel`**) cleanly isolated so styles never clash.

---

## Step 0 — Prompt-Driven Folder Setup (First Run)
When a user asks *"Help me set up this folder"* / *"Check setup"*:
1. Verify `python`, `node`, `ffmpeg`, `Pillow`, `edge-tts`, `npx -y hyperframes --version`, `assets/fonts/`, `assets/images/`, `assets/product-media/`, `references/STYLE-CATALOG.md`, and `.agents/skills/CATALOG.json`.
2. **Ask the user to choose between BOTH Voiceover Engines:**
   - **Option A — VoiceStudio (`http://localhost:3900`):** Cloned brand voices (`test-1`, `SAHU`, custom voices, $0 cloud cost).
   - **Option B — Google AI Studio API Key (`GEMINI_API_KEY`):** Cloud Hinglish/English narration via `gemini-2.5-flash-preview-tts` stored in gitignored `.env`.
   *(Fallback: `edge-tts` via `scripts/studio_voice.py`.)*

---

## Step 1 — Live Research & Ideation Prompt
When the user asks for reel ideas (products, company, pillars, or general tech):
1. Read **`knowledge/used-ideas.md`** first (never repeat used hooks/angles).
2. Check **`knowledge/categories.json`**, **`knowledge/company/starlight-profile.md`**, **`knowledge/company/engineering-pillars.md`**, **`knowledge/products/_index.md`**, **`assets/product-media/`**, AND live **`https://starlight-india.com/`** / **`search_web`** (for fresh company updates & tech news).
3. Run live Instagram research via **`.agents/skills/07-strategy-and-ideation/starlight-viral-research/SKILL.md`** (`browser` subagent so user logs in visibly if needed; look up fresh trendy formats, hooks, and outlier aesthetics!).
4. Pitch **3–5 numbered fresh ideas (`Idea 1`, `Idea 2`, ...)** with hook, narrative angle, Starlight pillars/products featured, and recommended style options from `references/STYLE-CATALOG.md`.

---

## Step 2 — Mandatory Creative Intake Gate + Production (`"Make a reel using idea X"` or direct brief)

### 2A. Mandatory Clarifying Questions BEFORE Scripting or Building (Never Skip!)
Before generating scripts, visuals, or code, ask the user a crisp, structured set of clarifying questions (via `ask_question` or numbered choices) to eliminate ambiguity and lock creative direction:
1. **Visual Style Template (`references/STYLE-CATALOG.md`):** Let the user explicitly pick (never auto-pick one default!):
   - `White Studio Kinetic Metaphor` (`starlight-white-ui-morph` — pure metaphors/3D/illustrations, zero card slop)
   - `Single-Host Comic Explainer` (`editorial-comic-host` — bottom-right reactive host + cream/black/red halftone comic)
   - `Two-Character Dialogue Stage` (`dialogue-duo-stage` — 2 conversing actors + upper storyboard + gold Hinglish highlights)
   - `Warm Paper & Figma Handles` (`paper-figma-editorial` — warm cream paper, serif+Figma selection box, starbursts & dashed arrows)
   - `Pixel-Flip Dual-Polarity Tech` (`pixel-flip-tech-breakdown` — light/dark pixel-mosaic wipes, cobalt keywords & 3D hardware)
   - `Warm Stone Stepper + Retro Arcade` (`voxel-step-switcher` — [1..5] horizontal step track, blue selection-cursor captions & pixel game cutaways)
   - `3D Voxel Diorama Split-Stage` (`voxel-diorama-split` — upper condensed headline + proof over lower rounded 3D block-world character stages)
   - `Editorial Magazine & Ink` (`editorial-motion-reels`)
   - `Tactile Archival Documentary` (`starlight-doc-style` / `starlight-hybrid-visual`)
   - `3D Spatial & Volumetric` (`three-js` + `motion-studio`)
   - `Real Product Media Showcase` (`video-shotcraft` + real media in `assets/product-media/`)
   - `Learn a Fresh Web/IG Trend` (browse live references + `video-watch` / `reanimate`)
2. **Language & Delivery Tone:** Hinglish / Indian English / Hindi; calm storyteller vs. punchy energetic.
3. **Audio & Voiceover Direction:** VoiceStudio (`test-1` / `SAHU` / other) vs. Google AI Studio (`GEMINI_API_KEY`), plus BGM mood & SFX style.
4. **Graphics, Visual Metaphors & Demonstration Mode:** Pure conceptual/story metaphors, 3D objects, character presenter, or **real product screenshots/photos from `assets/product-media/`** (ask if user wants to drop screenshots now).
5. **Hook, Narrative Flow & Pillars:** Problem/pain hook vs. transformation hook vs. live demo vs. Starlight pillar spotlight (`Data Security`, `Data Integrity`, `Default Dashboards`, etc.).
6. **Target Duration & Pacing:** Crisp 30–40s / balanced 50–65s / deep-dive 75–90s.

### 2B. Pre-Render Creative Direction & Verification
1. **Record Idea:** Append chosen idea to `knowledge/used-ideas.md`.
2. **Explore Ecosystem Skills:** Load ONLY the user-chosen isolated style skill from `references/STYLE-CATALOG.md`, PLUS matching multi-skill helpers across `01-video-production`, `03-motion-and-code` (`gsap-animation`, `motion-graphics`, `huashu-motion`, `hyperframes`), `04-2d-3d-and-vfx` (`three-js`, `pixelfx`), and `06-media-and-analysis` (`image-fetcher`, `openverse-media`), plus real assets from `assets/product-media/`.
3. **Voiceover-Visual Literal Lock + Storyboard Approval:** Write a beat sheet showing exact spoken words side-by-side with the **visual metaphor/action** on screen (zero generic card walls). Generate a fresh storyboard contact sheet and verify every frame depicts its spoken line + stays inside `references/ig-reels-9x16-safe-zone-guide.png` BEFORE final render.
4. **Render & Audit (`1080×1920`, `30 fps`, `-14 LUFS`):** Validate `npx -y hyperframes check . --safe-zone reels`, mix audio with `scripts/studio_audio.js` / FFmpeg to `-14 LUFS`, render `reels/<YYYY-MM-DD>-<slug>/renders/<slug>.mp4`, and inspect extracted frames & audio before delivering.

---

## Expanding With New Reference Videos (Creating Non-Clashing Style Skills)
When the user shares new reference videos:
- Analyze each with `06-media-and-analysis/video-watch` + `03-motion-and-code/reanimate` -> create an isolated `SKILL.md` -> register in `references/STYLE-CATALOG.md`, `.agents/skills/CATALOG.json`, `.agents/skills/ROUTING.md`, and `knowledge/categories.json`.
