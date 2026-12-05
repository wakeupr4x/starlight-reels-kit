---
name: starlight-white-ui-morph
description: Creative theme, brand palette, typography, safe-zone envelope, and audio direction for Starlight Tech Services (starlight-india.com) White Studio UI-Morph vertical 9:16 reels. Defines ONLY the design system and motion principles—NEVER a fixed layout or scene template. Every new reel must invent 100% original visuals, metaphors, and multi-skill graphic techniques tailored to its script.
---

# Starlight Tech Services — White Studio UI-Morph Direction (`starlight-white-ui-morph`)

**Purpose:** This skill defines Starlight's clean **White Studio visual direction, color spectrum, typography, safe-zone architecture, and fluid morphing discipline**. It is a **design system and creative direction — NOT a reusable scene blueprint or layout template.**

---

## 0. CRITICAL: Anti-Cloning & Originality Mandate (Read First)

1. **NEVER Clone Reference Reels or Contact Sheets:**
   - Any contact sheets in `references/contact-sheets/` or sample reels in `reels/` exist **exclusively** to show brand color contrast, white-space breathing room, safe-zone bounds, and caption sizing.
   - **Strictly forbidden:** copying, tracing, or lightly reskinning the same cards, mobile WhatsApp frames, 3-step staircases, progress boxes, or generated images from `omnione-white-ui-morph-final-sheet.jpg` or any prior reel.
2. **Start Every Video From a Blank Creative Canvas:**
   - Derive every scene, hero prop, graphic metaphor, and camera move **100% fresh** from the current script's actual story, domain, and voiceover lines.
   - If the topic is healthcare, build fresh healthcare-native mechanics (triage pulses, prescription OCR scanners, doctor slot heatmaps, lab telemetry). If it is retail or general tech, invent domain-native visuals—**never force a previous video's template onto a new script.**
3. **Zero Recycled Media & Zero Repeated Beat Layouts:**
   - Generate or fetch **brand-new bespoke imagery/SVGs/3D props** for every video; never reuse image assets or SVG hero components from previous reels.
   - Vary composition across consecutive beats so two adjacent scenes never share the same card-stack or layout silhouette.

---

## 1. Visual Grammar & Brand Tokens (Theme Direction)

1. **White Studio Dot-Matrix Ground (Persistent Across Acts):**
   - Place the studio background on `#base-ground` (`z-index: 0`) inside `index.html`, keeping sub-composition roots transparent so cross-act morphs never suffer opaque background cuts:
     - `radial-gradient(rgba(15, 23, 42, 0.055) 1.2px, transparent 1.2px) 0 0 / 36px 36px, linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 56%, #F1F5F9 100%)`
   - Shift subtle ambient stage halos (`rgba(36,174,222,0.12)` / `rgba(0,186,144,0.12)` / `rgba(252,138,12,0.12)`) softly behind hero objects as the narrative tone evolves.

2. **Exact Starlight Logo Color Spectrum (`logo-mark.png`):**
   - **Crimson `#AE001E`:** Friction alerts, bottlenecks, red caption keyword emphasis
   - **Tangerine `#FC8A0C` (`#EA580C` / `#C2410C` text):** Transitions, routing energy, velocity & highlights
   - **Citron Lime `#A8CC0C` (`#4D7C0F` dark-accessible text):** Positive trajectory & growth vectors
   - **Emerald Teal `#00BA90` (`#047857` dark-accessible text):** Live automation, verified outcomes, resolution states
   - **Cerulean Sky `#24AEDE` (`#0284C7` dark-accessible text):** Primary tech hub, interactive focal props & CTA elements
   - **Slate Ink `#0F172A` / Secondary `#475569`:** High-contrast primary and secondary copy (`avoid low-contrast light gray #94A3B8 on small text`).

3. **Typography (`Helvetica Neue` Only) & Readability Floor:**
   - Load static TTF weights from `assets/fonts/` (`HelveticaNeue.ttf`, `HelveticaNeue-Medium.ttf`, `HelveticaNeue-Bold.ttf`, `HelveticaNeue-Italic.ttf`, `HelveticaNeue-CondensedBlack.ttf`).
   - Non-heading UI copy, labels, callouts, and interactive text: **`>= 28–32px`**; helper kickers/tags: **`>= 18–24px`**.

---

## 2. Multi-Skill Creative Execution (Use the Full Skill Library)

Never rely on one monotonous card layout. Actively blend creative techniques from the rest of `.agents/skills/` inside the White Studio palette:
- **3D & Spatial Visuals (`04-2d-3d-and-vfx/three-js`, `claude-animation-base`, `pixelfx`):** Isometric exploded stacks, orbital nodes, kinetic 3D rings, tactile hardware/device renders, particle streams.
- **Kinetic Diagrams & Morphs (`03-motion-and-code/gsap-animation`, `motion-graphics`, `huashu-motion`):** Elastic Bezier pipelines, SVG stroke drawing, live gauges/radars, expanding radial grids, continuous shape-to-container morphs, interactive cursor drags & clicks.
- **Editorial & Fresh Photography Integration (`02-short-form-reels/editorial-motion-reels`, `saas-explainer-motion`, `video-editing-visual-language`, `06-media-and-analysis/image-fetcher` + image generation):** Custom freshly generated domain imagery framed in crisp masks, high-contrast before/after split reveals, OCR beam sweeps, waveform/audio visualizers, and kinetic typographic reveals.
- **UI Morph Mechanics (`02-short-form-reels/ui-morph-reel`):** Borrow morph physics (continuous hero transformation, blur-dissolve when an object cannot physically morph, one keyword treatment per caption line)—while inventing 100% original props, UI concepts, and scenes per beat.

---

## 3. Safe Zone Envelope, Top HUD & Card-Free Captions

Follow **`references/ig-reels-9x16-safe-zone-guide.png`** (`1080×1920`) and **`references/starlight-hud-lockup-reference.jpg`**:
- **Top Clearance (`>= 220px`):** Place the Starlight HUD at **`top: 222px; left: 72px; width: 936px`**.
  - Left white pill: `[logo-mark.png]` + **`STARLIGHT TECH SERVICES`** (zero `@starlight.slts` IG handle).
  - Right white badge: Dynamic topic/product slug matching THIS video + **ZERO slide numbers (`01 / 10` banned)** and **ZERO unverified `™` marks**.
  - Beneath HUD pills: Starlight Rainbow Progress Bar (`#AE001E → #FC8A0C → #A8CC0C → #00BA90 → #24AEDE`) terminating in an icon ring.
- **Card-Free Floating Top Subtitles (`top: 296px; height: 126px`):**
  - Render `42px` Helvetica Neue word-by-word animated captions directly on the clean white canvas (`background: transparent; border: none; box-shadow: none`).
  - Lock hyphenated/numeric pairs so numbers/units never split awkwardly across lines.
- **Lower Interactive Stage (`top: 436px; left: 72px; width: 880px; height: 960px`):**
  - Stays above Instagram's `450px` bottom clear limit (`y <= 1470px`), left of `x = 952px` (`100px` Reels action column), and `>= 35px` off the left edge.

---

## 4. Pacing, Originality Audit & Audio Mix (`-14 LUFS`)

1. **Hold Until Spoken Message Lands:** Never cut or dissolve an infographic mid-explanation. Let each visual animate cleanly on its spoken trigger and remain legible until the beat's insight lands before smoothly morphing into the next visual idea.
2. **Pre-Render Originality Gate (Mandatory):**
   - Before running final render, export a storyboard contact sheet and inspect it via `read_file`:
     - **Fail & Redesign** if any scene mimics `omnione-white-ui-morph-final-sheet.jpg` or an earlier reel's visual composition.
     - **Pass Only** when the storyboard showcases fresh domain metaphors, zero repeated asset files, and >= 3 distinct graphic/motion techniques across the reel.
3. **Calm Conversational Pacing & Mix (`-14 LUFS`):**
   - Ask the user whether to synthesize narration with **VoiceStudio** (`test-1` / `SAHU`) or **Google AI Studio (`GEMINI_API_KEY`)**, pacing calmly around `0.94–0.98x`.
   - Verify spoken clarity via Whisper + direct playback listening, pair with chill ambient music + UI Foley SFX, master to **`-14.0 LUFS`**, pass `npx -y hyperframes check . --safe-zone reels` (`0` errors), and inspect final rendered frames before delivery.
