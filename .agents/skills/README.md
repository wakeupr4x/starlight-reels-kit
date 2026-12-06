# Master Skills Library

A structured, AI-and-human-ready library of **50 skills** organized into **8 domain categories** for video production, motion design, audio/voice, media analysis, creative strategy, and client brand work.

> **For AI Agents:** Read [`CATALOG.json`](./CATALOG.json) and [`ROUTING.md`](./ROUTING.md) first to select the exact skill(s) needed without loading unrelated files.

---

## Folder Architecture

```text
skills/
├── README.md                      # Human master index & production stacks
├── ROUTING.md                     # AI agent routing & disambiguation rules
├── CATALOG.json                   # Machine-readable registry of all 50 skills
├── 01-video-production/           # End-to-end direction, explainers & product demos (8)
├── 02-short-form-reels/           # 9:16 social reels, editorial explainers & grammar (12)
├── 03-motion-and-code/            # Remotion, HyperFrames, GSAP, cloning & AE export (9)
├── 04-2d-3d-and-vfx/              # Three.js, 3D physics, shaders, 2D illustration & VFX (12)
├── 05-audio-and-voice/            # VoiceStudio TTS, SFX/foley, beat sync & captions (4)
├── 06-media-and-analysis/         # Video breakdown, FFmpeg pipeline & media sourcing (4)
├── 07-strategy-and-ideation/      # Viral outlier research, fresh angles & perspectives (3)
├── 08-clients-and-brands/         # Starlight white UI-morph, hybrid, brand & doc systems (4)
└── _archives/                     # Backup zip archives
```

---

## Category Index

### `01-video-production/` — End-to-End Video Production (8)
- **`video-director`** — Direct, build, and verify short coded videos frame-by-frame (HTML/Canvas/SVG/Three.js/Remotion).
- **`motion-studio`** *(39 files)* — Director workflow for high-end motion graphics (showreels, beat-synced promos, voiced explainers).
- **`take-one`** — 12-role studio pipeline (strategist, writer, art director, editor, reviewer) for launch/brand films.
- **`explainroo`** — Fast local explainer MP4s with built-in local voiceover (no API key).
- **`argo-guide`** — Product demo videos recorded via Playwright with AI voiceover and animated overlays.
- **`video-shotcraft`** — Cinematic product videos from real frontend pages using Remotion, shot cards, and Ink Press.
- **`diffusion-studio`** — Analyze footage and compose programmatic multi-track timelines.
- **`openmontage-video`** — Multi-agent pipeline combining 3D assets, AI video/avatars, music/SFX, and timeline assembly.

### `02-short-form-reels/` — Vertical 9:16 Reels & Editing Grammar (12)
- **`editorial-comic-host`** *(2 files)* — Single bottom-right reactive comic host + tri-polarity halftone editorial format.
- **`dialogue-duo-stage`** *(2 files)* — Two full-body characters conversing on a dark sapphire stage beneath an upper storyboard.
- **`paper-figma-editorial`** *(2 files)* — Warm cream paper + serif inside animated Figma handles + terracotta starbursts & dashed arrows.
- **`pixel-flip-tech-breakdown`** *(2 files)* — Light/dark pixel-mosaic flip wipes + Cobalt keywords + STEP badges & 3D hardware.
- **`voxel-step-switcher`** *(2 files)* — Warm stone `[1..5]` stepper + blue cursor-select captions + retro pixel-art arcade cutaways.
- **`voxel-diorama-split`** *(2 files)* — Upper condensed display & proof + lower rounded 3D block-world mascot mini-stages.
- **`character-explainer-reel`** — Character archetype isolation router (`editorial-comic-host` vs. `dialogue-duo-stage`).
- **`instagram-editing`** *(15 files)* — Full talking-head & reference-matched IG/TikTok/Shorts editor (MP4 or Premiere Pro XML).
- **`editorial-motion-reels`** — Clean light-mode 9:16 editorial explainers (kinetic sans+serif, highlighter sweeps, pinned cards).
- **`saas-explainer-motion`** — Light-mode 9:16 SaaS & developer tip reels (blur-reveal words, squircle icons, Before/After UI).
- **`ui-morph-reel`** *(12 files)* — Continuous zero-cut one-scene UI morph grammar learned frame-by-frame across 6 reference reels.
- **`video-editing-visual-language`** — Universal visual storytelling grammar (hierarchy, motivated motion, cut-on-change rules).

### `03-motion-and-code/` — Coded Motion & Export Engines (9)
- **`remotion-best-practices`** — Programmatic React video creation, preview, and rendering with Remotion.
- **`hyperframes`** — HTML/GSAP video compositions rendered frame-by-frame.
- **`hyperframes-to-after-effects`** — Convert HyperFrames HTML/GSAP projects into editable Adobe After Effects (`.aep`) files.
- **`gsap-animation`** — Choreographed GSAP timelines, easings, staggered reveals, and SVG stroke animations.
- **`motion-design-code`** — Deterministic `seek(t)` HTML/CSS/SVG/Canvas motion engine with spring physics and frame-diff QA.
- **`motion-graphics`** — Continuous-shot, story-driven motion graphics with traveling hero elements and camera reveals.
- **`huashu-motion`** — Editable code motion graphics where you point at frames to iterate.
- **`reanimate`** — Clone any website section, widget, GIF, or reference video animation frame-by-frame into code.
- **`oil-motion`** — Turn videos or frame sequences into interactive scroll/pointer/audio-driven web animations.

### `04-2d-3d-and-vfx/` — 2D, 3D, Physics & VFX (12)
- **`three-js`** — Deterministic 3D scenes, cameras, lighting, GLSL shaders, and particle systems.
- **`react-three-rapier`** — 3D rigid-body physics, collisions, gravity, and joints for React Three Fiber / Remotion.
- **`react-postprocessing`** — GPU Bloom, Depth of Field, Vignette, Chromatic Aberration, and Tone Mapping.
- **`claude-animation-base`** — Hand-crafted painterly 2D character and music-video animation in p5.js / p5.brush.
- **`rossark-motion-skill`** — Calm, believable secondary motion for drawn illustrations, mascots, icons, and scenes.
- **`pixelfx`** — 244 ready-made pixel-art VFX and sprite-sheet animations (fire, impacts, UI, weather).

### `05-audio-and-voice/` — Voice, Sound Design & Captions (4)
- **`voicestudio`** — Local TTS voice cloning/synthesis (`http://localhost:3900`), transcription, and dubbing.
- **`earshot`** — Programmatic sound design, UI/foley SFX bank, and audio inspection/verification.
- **`librosa-audio-sync`** — Extract exact BPM, beat timestamps, downbeats, and energy curves for beat-synced edits.
- **`whisper-captions`** — Word-level speech transcription and animated caption timing with OpenAI Whisper.

### `06-media-and-analysis/` — Analysis, FFmpeg & Asset Sourcing (4)
- **`video-watch`** — Study and reverse-engineer any reference video (keyframes, pacing, transcripts, transitions).
- **`ffmpeg-video-pipeline`** — Trim, concat, composite, normalize (`-14 LUFS`), contact sheets, and MP4/WebM/GIF encoding.
- **`openverse-media`** — Source openly licensed (CC0 / CC-BY) stock photos, illustrations, and audio via Openverse API.
- **`image-fetcher`** — Single and batch image downloading across JPG, PNG, WebP, SVG, and GIF formats.

### `07-strategy-and-ideation/` — Creative Strategy & Research (3)
- **`starlight-viral-research`** — Empirical Instagram competitor outlier audit ($\ge 3.0\times$ median math), Starlight problem-vector matching, 12 hook formulas, and editor-ready story briefs.
- **`generate-fresh-ideas`** — Remix articles, briefs, or notes into 5 sharp angles (Contrarian, Story, Data, Playbook, Missed).
- **`get-more-perspectives`** — Stress-test decisions across 5 expert lenses (Operator, Skeptic, Visionary, Customer, Finance).

### `08-clients-and-brands/` — Client Brand & Style Systems (4)
- **`starlight-white-ui-morph`** — **Current Flagship Style:** Pure white dot-matrix canvas, exact Starlight logo palette, `Helvetica Neue` only, card-free floating top captions, expanded IG safe zone (`y=436..1396px`), continuous cross-act morphs, zero slide numbers / zero `™` marks.
- **`starlight-hybrid-visual`** — Combined documentary + UI-morph system (`Helvetica Neue`, 3–4 colors, shallow DoF background separation).
- **`starlight-tech-services`** *(5 files)* — Master brand identity, HUD lockup, and Starlight asset tokens for Starlight Tech Services Pvt Ltd (`starlight-india.com`).
- **`starlight-doc-style`** — Portable tactile Vox/archival documentary motion & Foley grammar (`v3`) for Starlight reels.

---

## High-Potential Skill Combos (Recommended Stacks)

| Goal | Primary Skill | Supporting Skills |
|---|---|---|
| **White Studio UI-Morph Reel (Current Default)** | `08-clients-and-brands/starlight-white-ui-morph` | `ui-morph-reel` + `video-editing-visual-language` + `hyperframes` + `studio_voice.py` (`VoiceStudio` or `GEMINI_API_KEY`) |
| **Viral Research $\rightarrow$ StarLight Brief** | `07-strategy-and-ideation/starlight-viral-research` | Hands off to `08-clients-and-brands/starlight-white-ui-morph` or `starlight-hybrid-visual` |
| **Client Documentary / Hybrid Reel (StarLight)** | `08-clients-and-brands/starlight-tech-services` | `starlight-hybrid-visual` / `starlight-doc-style` + `video-editing-visual-language` + `hyperframes` + `voicestudio` |
| **Talking-Head / Reference-Matched IG Reel** | `02-short-form-reels/instagram-editing` | `video-watch` + `whisper-captions` + `ffmpeg-video-pipeline` |
| **Light-Mode SaaS / Tech Explainer Reel** | `02-short-form-reels/saas-explainer-motion` | `editorial-motion-reels` + `remotion-best-practices` + `earshot` |
| **Live Web App Product Demo** | `01-video-production/argo-guide` or `video-shotcraft` | `voicestudio` + `librosa-audio-sync` + `ffmpeg-video-pipeline` |
| **3D / Cinematic Launch Film** | `01-video-production/motion-studio` or `take-one` | `three-js` + `react-postprocessing` + `react-three-rapier` + `earshot` |
| **Clone a Reference Website / Animation** | `03-motion-and-code/reanimate` | `gsap-animation` + `video-watch` |

---

## How to Add Future Skills

1. **Pick the right numbered category folder** (`01-` through `08-`), or create `09-<new-domain>/` if it's a brand-new discipline (e.g., `09-web-dev/` or `09-copywriting/`).
2. **Use a kebab-case folder name** containing a required `SKILL.md` (plus optional `scripts/`, `references/`, `assets/`):
   ```text
   <category>/<skill-name>/
   ├── SKILL.md
   ├── references/   (optional)
   ├── scripts/      (optional)
   └── assets/       (optional)
   ```
3. **Always include YAML frontmatter** at the top of `SKILL.md`:
   ```yaml
   ---
   name: my-new-skill
   description: What this skill does and the exact user phrases or workflows that should trigger it.
   ---
   ```
4. **Keep `CATALOG.json` in sync** so AI agents immediately discover the new skill without scanning every directory.
