# AI Agent Skill Routing & Composition Guide

> **Read this file, `knowledge/categories.json`, and `CATALOG.json` before loading individual `SKILL.md` files.**
> Keeping context lean prevents conflicting instructions and maximizes output quality.

## 1. Standard 3-Category Routing (Products · Starlight · General Tech)

Before brainstorming or creating ANY reel, check **`knowledge/categories.json`** and route cleanly:

| Category | When Used | Knowledge to Load | Default Visual & Motion Skills *(Plug Editor's Custom Skills Here)* |
| :--- | :--- | :--- | :--- |
| **`products`** | Showcasing a Starlight chatbot (`Real Estate`, `Hospital`, `Retail Customer`, `Retail Staff`) or a BAP feature (`Workflow Studio`, `Bill OCR`, `Curveball Guardian`, `Website RAG`, `WhatsApp Sandbox`) | `knowledge/products/_index.md` + matching `knowledge/products/*.md` | `08-clients-and-brands/starlight-hybrid-visual` *(POV + Frosted Daylight/Obsidian automation demos)* OR `08-clients-and-brands/starlight-doc-style` + `starlight-tech-services` *(archival audit style)* + `02-short-form-reels/video-editing-visual-language` + `03-motion-and-code/hyperframes` |
| **`starlight`** | About Starlight Tech Services as a company (`Connected Ecosystem`, `5 Quick Tech Fixes`, `If Starlight Built Your System`, `15 Ready Systems / 6 Industries`) | `knowledge/company/starlight-profile.md` + `knowledge/company/starlight-reels-blueprint.md` | `02-short-form-reels/ui-morph-reel` *(One-scene continuous UI morph & system architecture)* OR `02-short-form-reels/saas-explainer-motion` *(Light-mode UI grammar from `Starlight_1/2/3`)* + `02-short-form-reels/video-editing-visual-language` + `03-motion-and-code/hyperframes` |
| **`general-tech`** | Latest AI/tech news, WhatsApp/Meta shifts, or tech explainers translated for Indian businesses | `knowledge/general-tech/trends-playbook.md` + `search_web` live trends + `07-strategy-and-ideation/generate-fresh-ideas` | `02-short-form-reels/editorial-motion-reels` + `02-short-form-reels/video-editing-visual-language` + `03-motion-and-code/hyperframes` |

### Agent Execution Rules
1. **Always check `knowledge/used-ideas.md` first** before brainstorming, and record newly selected ideas into `knowledge/used-ideas.md` in Step 2.
2. **Inspect `CATALOG.json` & `knowledge/categories.json` next.**
3. **For `general-tech`:** Verify `trends-playbook.md` Section 5 freshness (auto-updated twice weekly via `.github/workflows/update-tech-trends.yml` / `scripts/update_tech_trends.py`; refresh via `search_web` if >3 days old).
4. **Load 1 category knowledge set + 1 research skill + at most 2–3 visual/engine skills.** Never mix visual themes across categories (keep `products`, `starlight` company light-UI, and `general-tech` editorial styles distinct!).
5. **Check `has_resources: true`** in `CATALOG.json`—skills like `instagram-editing`, `motion-studio`, and `starlight-tech-services` contain bundled scripts, assets, and references.

---

## 2. Disambiguation Rules (Avoid Overlapping Skills)

### Video Direction & Engines
- **Want HTML/GSAP frame-by-frame video (or `.aep` handoff)?** -> `03-motion-and-code/hyperframes` (+ `hyperframes-to-after-effects`)
- **Want React-based programmatic video?** -> `03-motion-and-code/remotion-best-practices`
- **Want a fast local voiced explainer with minimal setup?** -> `01-video-production/explainroo`
- **Want a Playwright screen-recorded app demo?** -> `01-video-production/argo-guide` (or `video-shotcraft` for Remotion shot cards)
- **Want a full multi-role agency production workflow?** -> `01-video-production/motion-studio` or `take-one`

### Short-Form 9:16 Reels
- **One-scene continuous UI morphs, system walkthroughs, or mascot checklists (`starlight` / `general-tech`)?** -> `02-short-form-reels/ui-morph-reel` (zero cuts, central morphing hero object, word-by-word wipe with serif underline/tinted pill treatments, 4 proven formats)
- **Product POV / Frosted Daylight + Obsidian AI flow demos (`products` default)?** -> `08-clients-and-brands/starlight-hybrid-visual`
- **Tactile dark/archival audit editorial (`products` audit variant)?** -> `08-clients-and-brands/starlight-tech-services` + `08-clients-and-brands/starlight-doc-style`
- **Light-mode connected UI SaaS systems (`starlight` company default)?** -> `02-short-form-reels/saas-explainer-motion`
- **Clean editorial/news breakdown explainer (`general-tech` default)?** -> `02-short-form-reels/editorial-motion-reels`
- **Editing raw talking-head footage or exporting Premiere XML?** -> `02-short-form-reels/instagram-editing`
- **Universal story/cut/hierarchy rules for any edit?** -> `02-short-form-reels/video-editing-visual-language`

### Cross-Platform Runtime Compatibility Note
- `starlight-hybrid-visual`, `starlight-doc-style`, and `starlight-tech-services` include reference macOS paths (`/Users/pushkarverma/...`, `/Applications/iMovie.app/...`) from original authoring.
- Cross-platform default across Windows, macOS, and Linux inside Antigravity: use **`scripts/studio_voice.py`** (automatically runs **`gemini-2.5-flash-preview-tts` `Charon`** when `GEMINI_API_KEY` is in env or `.env`, else falls back to `edge-tts`) + **`scripts/studio_audio.js`** (`-14 LUFS` procedural SFX & sidechain-ducked BGM) + bundled fonts directly in `assets/fonts/` (`Plus Jakarta Sans`, `Instrument Serif`, `JetBrains Mono`, `Bodoni Moda`).

### Audio, Voice & Captions
- **Studio Hinglish/English Voice & Synced Captions?** -> `scripts/studio_voice.py` (Gemini TTS `Charon` via `GEMINI_API_KEY` / `.env`, or `edge-tts` fallback)
- **Procedural/recorded SFX & `-14 LUFS` mix?** -> `scripts/studio_audio.js` / `05-audio-and-voice/earshot`
- **BPM / exact beat timestamps?** -> `05-audio-and-voice/librosa-audio-sync`
- **Word-level caption JSON/SRT?** -> `05-audio-and-voice/whisper-captions`

### Strategy, Research & Ideation
- **Live competitor Instagram research ($\ge 3.0\times$ outlier math), Starlight Problem Vectors & viral hooks?** -> `07-strategy-and-ideation/starlight-viral-research`
- **Turn any fetched tech article / brief into 5 viral angles (`general-tech`)?** -> `07-strategy-and-ideation/generate-fresh-ideas`
- **Stress-testing a strategy across 5 advisor lenses?** -> `07-strategy-and-ideation/get-more-perspectives`

---

## 3. Rules for Future Growth

- **New Starlight Product?** Add `knowledge/products/<slug>.md` + 1 row in `knowledge/products/_index.md` (zero code changes).
- **New Editor Category Skill?** Add `<NN-category>/<skill-name>/SKILL.md`, run `CATALOG.json` update, and register the skill path in `knowledge/categories.json` + Table 1 above.
- **Keep category count tight (8–12 max)** and require YAML frontmatter (`name` + `description`) on every `SKILL.md`.
