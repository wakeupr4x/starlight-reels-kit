# Organized AI Agent Routing (`08-clients-and-brands/` = All Templates)

> **CLEAN RULE — ZERO GUESSING:**
> - **All selectable video templates live inside `.agents/skills/08-clients-and-brands/`** (see **`08-clients-and-brands/_INDEX.md`**).
> - **Shared motion, 3D, audio, media, and general editing craft skills live inside `01`–`07`.**
> - **NEVER pick a template silently.** Always run the Mandatory Intake Gate and let the user select from `.agents/skills/08-clients-and-brands/`.

---

## 1. Folder Structure & Responsibility

| Folder | Role | How Agents Use It |
| :--- | :--- | :--- |
| **`08-clients-and-brands/`** | **SINGLE SOURCE OF TRUTH FOR ALL TEMPLATES** (10 isolated style skills + `starlight-tech-services` brand constants + `_INDEX.md`) | Read `_INDEX.md` first → present ALL templates to user → load **ONLY** the 1 chosen template (+ `starlight-tech-services` logo/brand constants). Never mix templates! |
| **`01-video-production/`** | Directors & shot pipelines (`motion-studio`, `take-one`, `video-director`, `video-shotcraft`, `argo-guide`) | Use alongside your chosen template for camera choreography, pacing, or real screenshot showcases. |
| **`02-short-form-reels/`** | General non-client editing & grammar references (`ui-morph-reel`, `editorial-motion-reels`, `saas-explainer-motion`, `instagram-editing`, `video-editing-visual-language`) | Reference principles & optional cross-category styles only—Starlight-calibrated templates live in `08-clients-and-brands/`. |
| **`03-motion-and-code/`** | Animation & rendering engines (`hyperframes`, `gsap-animation`, `motion-graphics`, `huashu-motion`, `reanimate`, `remotion-best-practices`) | Drive smooth timelines, SVG paths, halftone/pixel wipes, and deterministic renders. |
| **`04-2d-3d-and-vfx/`** | 3D scenes, physics & effects (`three-js`, `react-three-rapier`, `react-postprocessing`, `pixelfx`, `rossark-motion-skill`, `claude-animation-base`) | Build genuine 3D props, miniature dioramas, and depth lighting instead of flat website boxes. |
| **`05-audio-and-voice/`** | Voice, Foley & Beat Sync (`voicestudio`, `earshot`, `librosa-audio-sync`, `whisper-captions`) + `scripts/studio_voice.py` & `studio_audio.js` | VoiceStudio OR Google AI Studio `GEMINI_API_KEY`, real SFX, and `-14 LUFS` mix. |
| **`06-media-and-analysis/`** | Footage, analysis & pre-flight brain gate (`tribev2-brain-eval`, `video-watch`, `image-fetcher`, `openverse-media`, `ffmpeg-video-pipeline`) | Screen scripts/videos via Meta FAIR `tribev2` BEFORE proceeding, study user reference videos & pull real visual media. |
| **`07-strategy-and-ideation/`** | Trend research & hooks (`starlight-viral-research`, `generate-fresh-ideas`, `get-more-perspectives`) | Live Instagram & web research + `knowledge/used-ideas.md` deduplication. |

---

## 2. Mandatory Clarifying Intake Questions (Before Any Production)
Ask the user to confirm:
1. **Template from `.agents/skills/08-clients-and-brands/`** (list every template from `08-clients-and-brands/_INDEX.md`!)
2. **Language & Accent** (Hinglish / Indian English / Hindi)
3. **Voiceover & Music/SFX** (`VoiceStudio` vs `GEMINI_API_KEY` + music vibe)
4. **Graphics & Proof Mode** (metaphors, 3D, character acting, or real product screenshots from `assets/product-media/`)
5. **Hook, Narrative Flow & Pillars** (`Data Security`, `Data Integrity`, `Default Dashboards`, etc.)
6. **Target Duration & Pacing**.
