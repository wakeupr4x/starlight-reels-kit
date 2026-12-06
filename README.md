# Starlight AI Reels Kit (Connected Multi-Style Studio)

Shareable local AI video production workspace for **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and **Gemini CLI** built around **Starlight Tech Services Pvt Ltd** ([`https://starlight-india.com/`](https://starlight-india.com/)).

- **50 Modular Skills (`01-video-production` → `08-clients-and-brands`)** — 3D (`three-js`, `react-three-rapier`), kinetic motion (`motion-studio`, `gsap-animation`, `motion-graphics`, `huashu-motion`), isolated style formats (`references/STYLE-CATALOG.md`, including `editorial-comic-host`, `dialogue-duo-stage`, `paper-figma-editorial`, `pixel-flip-tech-breakdown`, `voxel-step-switcher`, `voxel-diorama-split`, `character-explainer-reel`, `editorial-motion-reels`, `starlight-doc-style`, `starlight-white-ui-morph`, `video-shotcraft`), audio/voice (`VoiceStudio`, `Gemini TTS`, `earshot`), and live Instagram/web trend analysis (`starlight-viral-research`, `video-watch`, `reanimate`).
- **Only Common Constant = Starlight Branding:** Every style template produces a completely distinct visual language depicting what the voiceover actually says — **never repetitive website-card/button slop**.

---

## 1. Quick Setup Inside Antigravity
Open this folder and prompt:
> *"Help me set up this folder and verify everything needed for reels"*

The assistant verifies Python (`Pillow`, `edge-tts`), Node 20+ (`hyperframes`), FFmpeg, bundled fonts (`assets/fonts/`), `assets/product-media/`, and asks you to pick your **Voiceover Engine**:
1. **Option A — Local VoiceStudio (`http://localhost:3900`):** Custom cloned voices (`test-1`, `SAHU`, etc.) at `$0` API cost.
2. **Option B — Google AI Studio API Key (`GEMINI_API_KEY`):** Cloud Hinglish/English TTS (`gemini-2.5-flash-preview-tts`) stored in local `.env`.

---

## 2. Connected Workflow (Research → Intake Questions → Custom Production)

1. **Ideation (Live + Living Knowledge):** Combines `knowledge/` (including `engineering-pillars.md`, `starlight-profile.md`, and `products/`), real captures in `assets/product-media/`, live **`https://starlight-india.com/`**, web search, and live Instagram outlier browsing.
2. **Mandatory Creative Intake Gate:** Before generating scripts or code, the AI asks you to confirm **Style Format** (`references/STYLE-CATALOG.md`), **Language**, **Audio/VO**, **Graphics/Demonstration style**, **Hook/Flow**, and **Duration**.
3. **Bespoke Multi-Skill Render (`1080×1920`, `-14 LUFS`):** Designs 100% voiceover-accurate visual storytelling (physical metaphors, 3D objects, character rig, editorial collage, or real screenshots from `assets/product-media/`), verifies IG Reels safe zones (`references/ig-reels-9x16-safe-zone-guide.png`), and renders `renders/<slug>.mp4`.

---

## 3. Adding Product Docs, Screenshots & New Reference Video Styles
- **Product Screenshots & Photos:** Drop UI/dashboard/product media into `assets/product-media/<product-slug>/` and product markdown briefs into `knowledge/products/<product-slug>.md`.
- **New Video Style References:** Drop reference videos in chat and ask Antigravity to inspect them via `video-watch` / `reanimate` and register a new isolated skill in `references/STYLE-CATALOG.md` + `.agents/skills/CATALOG.json`.
