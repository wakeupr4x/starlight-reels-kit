# Starlight Expandable Video Style Catalog (Non-Clashing Formats)

> **Golden Brand Rule:** The **ONLY** constant required across Starlight reels is **Starlight branding** (`assets/images/logo-mark.png` / Starlight attribution). Every style format below has its own **independent visual grammar, typography, color world, transition physics, and storytelling structure**. **NEVER blend formats accidentally or auto-pick one template.**

---

## Selectable Style Formats (Ask User Before Producing)

| ID | Style Format | Skill File(s) | Visual Identity & When to Pick | Isolation / Anti-Slop Rule |
| :--- | :--- | :--- | :--- | :--- |
| **`editorial-comic-host`** | **Single-Host Comic & Halftone Editorial** *(Calibrated on `Video-1484`)* | `.agents/skills/02-short-form-reels/editorial-comic-host/SKILL.md` | Bottom-right reactive comic host + bottom-left topic folder + cream/obsidian/signal-red polarity flips + Ben-Day halftone wipes + monospace HUD & sans/red-italic headlines. | Strictly single bottom-right host; depicts VO via comic diagrams, bubbles, error dialogs & real captures—never boring website cards. |
| **`dialogue-duo-stage`** | **Two-Character Dialogue Skit Stage** *(Calibrated on `Video-22328`)* | `.agents/skills/02-short-form-reels/dialogue-duo-stage/SKILL.md` | Two full-body characters conversing on a midnight sapphire lower stage + upper storyboard screen + active speaker pill + bold gold-highlight Hinglish captions. | Strictly 2-character dialogue skit format; never mixed into single-host or non-character reels. |
| **`paper-figma-editorial`** | **Warm Paper + Serif + Figma Handles** *(Calibrated on `Video-23486`)* | `.agents/skills/02-short-form-reels/paper-figma-editorial/SKILL.md` | Warm cream paper (`#F6F2EA`), italic serif words wrapped inside orange Figma resize handles (`□`), rotating terracotta starbursts, curved dashed arrows, clean minimal cards. | Character-free, dark-free, dot-grid-free. Uses calm negative space and tactile editorial pacing. |
| **`pixel-flip-tech-breakdown`** | **Pixel-Mosaic Dual-Polarity Breakdown** *(Calibrated on `Video-35684`)* | `.agents/skills/02-short-form-reels/pixel-flip-tech-breakdown/SKILL.md` | Subtle pixel-tile grid flipping Light ↔ Dark polarity via cascading square mosaic wipes, oversized Cobalt Blue keywords, `STEP 1-2-3` badges, 3D hardware/folder props, side-by-side splits. | Pure crisp SaaS/AI tech breakdown look; no comic hosts or warm paper mats. |
| **`white-kinetic-morph`** | **White Studio Kinetic Metaphor Morph** | `.agents/skills/08-clients-and-brands/starlight-white-ui-morph/SKILL.md` + `three-js` + `motion-graphics` | Clean dot-matrix studio (`Helvetica Neue` + Starlight spectrum). Physical/conceptual 3D & SVG metaphors morphing smoothly per VO beat. | **ZERO website-card/button slop.** Max 1 real product screen beat only if script demos software. |
| **`tactile-documentary`** | **Tactile Archival Documentary** | `.agents/skills/08-clients-and-brands/starlight-doc-style/SKILL.md` + `starlight-hybrid-visual/SKILL.md` | Dark obsidian/amber matte depth (`8px` DoF), archival photos, CAD schematics, `8–12 fps` tactile props, real recorded Foley. | Uses physical artifacts (stamps, blueprints, dials)—no clean SaaS website boxes. |
| **`3d-spatial-showreel`** | **3D Spatial & Volumetric Motion** | `.agents/skills/04-2d-3d-and-vfx/three-js/SKILL.md` + `react-three-rapier` + `motion-studio` | WebGL 3D camera flythroughs, physics collisions, exploded system layers, depth lighting. | Pure 3D scene choreography driven by VO narrative. |
| **`real-product-showcase`** | **Real Product Media & Live Walkthrough** | `.agents/skills/01-video-production/video-shotcraft/SKILL.md` + `argo-guide` + `assets/product-media/` | Built around **real product screenshots, dashboards, and photos from `assets/product-media/`** with smooth camera zooms and callouts. | **NEVER invent fake placeholder UI cards** when real media exists in `assets/product-media/`. |
| **`web-trend-bespoke`** | **Fresh Web / IG Trend-Inspired Format** | `starlight-viral-research` + `reanimate` + `video-watch` + `video-director` | Browse live Instagram/web trends via `browser` / `search_web` and build a fresh bespoke format. | Keeps reels current beyond static repo templates. |

---

## Expanding With Additional Reference Videos (Zero Clash Protocol)
1. Inspect each new video with `06-media-and-analysis/video-watch` (`ffmpeg` contact sheets + key stills + audio pacing).
2. Author a standalone `SKILL.md` under `.agents/skills/02-short-form-reels/<style-slug>/` with explicit isolation rules + copy its contact sheet to `references/sheet.jpg` inside that skill.
3. Register it in `references/STYLE-CATALOG.md`, `.agents/skills/CATALOG.json`, `.agents/skills/ROUTING.md`, and `knowledge/categories.json`.
