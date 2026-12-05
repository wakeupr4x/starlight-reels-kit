# AI Agent Skill Routing & Composition Guide

> **Read this file, `references/README.md`, `knowledge/categories.json`, and `CATALOG.json` before loading individual `SKILL.md` files.**
> Keeping context lean prevents conflicting instructions and maximizes output quality.

## 1. Standard 3-Category Routing (Products · Starlight · General Tech)

Before brainstorming or creating ANY reel, check **`knowledge/categories.json`** and route cleanly:

| Category | When Used | Knowledge & Visual References to Load | Default Visual & Motion Skills *(Plug Editor's Custom Skills Here)* |
| :--- | :--- | :--- | :--- |
| **`products`** | Showcasing **OmniOne Smart Real Estate OS**, a Starlight chatbot (`Real Estate`, `Hospital`, `Retail Customer`, `Retail Staff`), or a BAP feature | `knowledge/products/_index.md` + matching `knowledge/products/*.md` + `references/ig-reels-9x16-safe-zone-guide.png` + `references/starlight-hud-lockup-reference.jpg` | **Theme Direction: `08-clients-and-brands/starlight-white-ui-morph`** *(theme/palette/safe-zones ONLY — generate fresh bespoke visuals every time)* + creatively combine `02-short-form-reels/ui-morph-reel`, `saas-explainer-motion`, `editorial-motion-reels`, `03-motion-and-code/gsap-animation`, `motion-graphics`, `04-2d-3d-and-vfx/three-js`, `06-media-and-analysis/image-fetcher` + `hyperframes` |
| **`starlight`** | About Starlight Tech Services as a company (`Connected Ecosystem`, `5 Quick Tech Fixes`, `If Starlight Built Your System`, `15 Ready Systems / 6 Industries`) | `knowledge/company/starlight-profile.md` + `knowledge/company/starlight-reels-blueprint.md` + `references/README.md` | `08-clients-and-brands/starlight-white-ui-morph` OR `02-short-form-reels/ui-morph-reel` / `saas-explainer-motion` + `02-short-form-reels/video-editing-visual-language` + `03-motion-and-code/hyperframes` |
| **`general-tech`** | Latest AI/tech news, WhatsApp/Meta shifts, or tech explainers translated for Indian businesses | `knowledge/general-tech/trends-playbook.md` + `search_web` live trends + `07-strategy-and-ideation/generate-fresh-ideas` | `02-short-form-reels/editorial-motion-reels` + `02-short-form-reels/ui-morph-reel` + `02-short-form-reels/video-editing-visual-language` + `03-motion-and-code/hyperframes` |

### Agent Execution Rules
1. **Always ask for the user's Voiceover Engine preference** (**VoiceStudio** at `http://localhost:3900` OR **Google AI Studio `GEMINI_API_KEY`**) during initial setup and before producing voiceovers.
2. **Always check `knowledge/used-ideas.md` first** before brainstorming, and record newly selected ideas into `knowledge/used-ideas.md` in Step 2.
3. **Inspect `CATALOG.json`, `references/`, & `knowledge/categories.json` next.**
4. **For `general-tech`:** Verify `trends-playbook.md` Section 5 freshness (auto-updated twice weekly via `.github/workflows/update-tech-trends.yml` / `scripts/update_tech_trends.py`; refresh via `search_web` if >3 days old).
5. **Load 1 category knowledge set + `references/ig-reels-9x16-safe-zone-guide.png` + 1 primary visual theme (`starlight-white-ui-morph`, `starlight-hybrid-visual`, or `starlight-doc-style`) + diverse creative graphic skills (`three-js`, `gsap-animation`, `motion-graphics`, `ui-morph-reel`, `editorial-motion-reels`, `saas-explainer-motion`, `image-fetcher`) + `hyperframes`.** Never clone layouts, scenes, or contact sheets from past reels; always invent fresh script-native visuals.
6. **Check `has_resources: true`** in `CATALOG.json`—skills like `instagram-editing`, `motion-studio`, `ui-morph-reel`, and `starlight-tech-services` contain bundled assets and reference sheets.

---

## 2. Disambiguation Rules (Avoid Overlapping Skills)

### Video Direction & Engines
- **Want HTML/GSAP frame-by-frame video (or `.aep` handoff)?** -> `03-motion-and-code/hyperframes` (+ `hyperframes-to-after-effects`)
- **Want React-based programmatic video?** -> `03-motion-and-code/remotion-best-practices`
- **Want a fast local voiced explainer with minimal setup?** -> `01-video-production/explainroo`
- **Want a Playwright screen-recorded app demo?** -> `01-video-production/argo-guide` (or `video-shotcraft` for Remotion shot cards)
- **Want a full multi-role agency production workflow?** -> `01-video-production/motion-studio` or `take-one`

### Short-Form 9:16 Reels
- **Starlight White Studio UI-Morph theme direction (`products` & `starlight` default)?** -> `08-clients-and-brands/starlight-white-ui-morph` *(Design system, palette & safe zones ONLY — always invent 100% fresh bespoke visuals & multi-skill graphics per reel; never clone prior reels)*
- **Hybrid Documentary + Kinetic Split UI (`Helvetica Neue`, 3–4 colors, shallow DoF)?** -> `08-clients-and-brands/starlight-hybrid-visual` + `08-clients-and-brands/starlight-tech-services`
- **Tactile dark/archival audit editorial?** -> `08-clients-and-brands/starlight-doc-style` + `08-clients-and-brands/starlight-tech-services`
- **One-scene continuous UI morph study reference (`6-reel grammar`)?** -> `02-short-form-reels/ui-morph-reel`
- **Light-mode connected SaaS diagrams?** -> `02-short-form-reels/saas-explainer-motion`
- **Clean editorial/news breakdown explainer (`general-tech` default)?** -> `02-short-form-reels/editorial-motion-reels`
- **Editing raw talking-head footage or exporting Premiere XML?** -> `02-short-form-reels/instagram-editing`
- **Universal story/cut/hierarchy rules for any edit?** -> `02-short-form-reels/video-editing-visual-language`

### Cross-Platform Runtime Compatibility & Dual Voiceover Support
- `starlight-doc-style`, `starlight-hybrid-visual`, and `starlight-tech-services` note reference macOS sound/font tools. All bundled Starlight fonts (`HelveticaNeue*.ttf`, `Plus Jakarta Sans`, `Instrument Serif`, `JetBrains Mono`, `Bodoni Moda`) live directly inside root **`assets/fonts/`** so compositions run identically across Windows, macOS, and Linux.
- **Voiceover Engines Supported in `scripts/studio_voice.py` (`--engine voicestudio|gemini|edge|auto`):**
  1. **VoiceStudio (`--engine voicestudio`, local at `http://127.0.0.1:3900`):** Cloned brand voices (`test-1`, `SAHU`, etc.) via `POST /v1/audio/speech` or `/generate` (with optional `--ref-audio` & `--ref-text` crop for accurate bilingual Hindi+English diction). See `05-audio-and-voice/voicestudio`.
  2. **Google AI Studio (`--engine gemini`, `GEMINI_API_KEY` in env or `.env`):** Cloud **`gemini-2.5-flash-preview-tts` (`Charon`)** Hinglish/English narration with zero local VoiceStudio server needed.
  3. **Offline Fallback (`--engine edge`):** Automatic `edge-tts` fallback when neither VoiceStudio nor `GEMINI_API_KEY` is configured.

### Audio, Voice & Captions
- **Dual-Engine Hinglish/English Voice & Synced Captions?** -> `scripts/studio_voice.py` (VoiceStudio OR Google AI Studio `GEMINI_API_KEY`, plus `edge-tts` fallback)
- **Procedural/recorded SFX & `-14 LUFS` mix?** -> `scripts/studio_audio.js` / `05-audio-and-voice/earshot`
- **BPM / exact beat timestamps?** -> `05-audio-and-voice/librosa-audio-sync`
- **Word-level caption JSON/SRT?** -> `05-audio-and-voice/whisper-captions`

### Strategy, Research & Ideation
- **Live competitor Instagram research ($\ge 3.0\times$ outlier math), Starlight Problem Vectors & viral hooks?** -> `07-strategy-and-ideation/starlight-viral-research`
- **Turn any fetched tech article / brief into 5 viral angles (`general-tech`)?** -> `07-strategy-and-ideation/generate-fresh-ideas`
- **Stress-testing a strategy across 5 advisor lenses?** -> `07-strategy-and-ideation/get-more-perspectives`

---

## 3. Rules for Future Growth

- **New Starlight Product?** Add `knowledge/products/<slug>.md` + 1 row in `knowledge/products/_index.md`.
- **New Editor Category Skill / Reference Sheet?** Add `<NN-category>/<skill-name>/SKILL.md`, save its contact sheet under `references/contact-sheets/`, update `CATALOG.json`, and register it in `knowledge/categories.json` + Table 1 above.
- **Keep category count tight (8–12 max)** and require YAML frontmatter (`name` + `description`) on every `SKILL.md`.
