---
name: starlight-tech-services
description: Master creative and technical brand skill for Starlight Tech Services Pvt Ltd (starlight-india.com) vertical 9:16 documentary and motion-graphics reels, color tokens, typography, HyperFrames, VoiceStudio SAHU, and real recorded Foley.
---

# Starlight Tech Services — Documentary Reel Motion & Editing Skill (v3)

**Purpose:** Master creative & technical specification for producing high-retention, vertical (9:16) Vox / documentary-style reels for **Starlight Tech Services Pvt Ltd** ([starlight-india.com](https://starlight-india.com/)), synthesized with `video-editing-visual-language`, **HyperFrames** (`1080×1920`, `30 fps`, motion blur), **VoiceStudio (`SAHU`)**, symmetric `864px` layout grids, `Helvetica Neue` + condensed Didone (`Onyx` aesthetic), Posterize Time tactile cadence, and 100% real recorded Foley.

---

## 1. Client & Brand Identity (Starlight Tech Services Pvt Ltd)

- **Company:** Starlight Tech Services Pvt Ltd (`starlight-india.com`)
- **Positioning:** Digital Solution Partner — Enterprise Operations, Data Engineering & Product Engineering (*"Built around your business."*).
- **Unified Color Tokens:**
  - `--bg-dark: #141210` (Gallery obsidian & seam base)
  - `--color-amber: #B86B22` (Historical cutting mat)
  - `--color-emerald: #124D3B` (Starlight operational clarity mat)
  - `--bg-paper: #F4EFE6` / `#FAF7F0` (Archival ruled & halftone cardstock)
  - `--color-crimson: #D62828` (Highlighters, underlines, COPY-PASTE TAX stamp)
  - `--color-gold: #F59E0B` (Spotlight brass, `700,000+` milestone, active caption word)
  - `--color-royal: #1F45B8` (Onyx italic brand accent)
  - `--accent-sky: #38BDF8` (Connected Clarity wipe beam & Tracing Beam pulse)

---

## 2. Typography Combo (`Helvetica Neue` + Condensed Didone `Onyx` Aesthetic)

Never allow HyperFrames Compiler auto-mapping to fall back to generic system/Google sans fonts (`Inter`). Always declare explicit `@font-face` rules in `index.html`:
1. **Grotesque Sans (`--font-sans: "Helvetica Neue", sans-serif`):** Static TTF weights (`400`, `500`, `700–800`, `900 CondensedBlack`) extracted cleanly from macOS `/System/Library/Fonts/HelveticaNeue.ttc` into `assets/fonts/`. Powers headlines, uniform pipeline rows, pills, HUD badges, and word-synced captions.
2. **Condensed Modern Didone (`--font-onyx: "Bodoni Moda", serif`, `Onyx` style):** Bundled `.woff2` weights (`700`, `700 Italic`, `900`, `900 Italic`) with condensed `scaleX(0.78–0.84)` proportions to achieve Onyx's tall, hairline-contrast vertical silhouette on emphasis words (*"1979"*, *"15 MIN"*, *"trap."*, *"workday tax"*, *"system"*, *"your business."*).
- **Legibility Floor:** Every readable label renders `>= 28px` after scene scaling (`captions`: `46px`; display accents: `68–220px`).

---

## 3. Symmetric `864px` Reels Safe Grid (Visual Literacy Rule)

Never shift core layouts awkwardly left-of-center (`x = 438px`). Instagram Reels (`6%..94%` horizontal safe area = `64.8px..1015.2px`; vertical `14%..65%` = `268.8px..1248px`) allows dead-center alignment around **`x = 540px`**:
- **Universal Design Column:** `left: 108px; width: 864px;` (exact `108px` margins Left AND Right!).
- **Top HUD (`doc-overlays.html`):** Progress bar at `y = 196px`, HUD pills (`• TECH ORIGINS · 1979` / `01 / 07`) flush left/right across `left: 108px; width: 864px; top: 214px`.
- **Story Canvas (`y: 286..1068px`):** Uniform `20–30px` vertical gaps, uniform `24–28px` internal card padding, equal grid cells (`2×2` Bento tiles `420px × 240px`; `2`-column gallery plinths `420px × 236px`; uniform full-width `864px × 100px` workflow rows). Ensure top kickers stay `top >= 302px` when `z > 0` so `perspective: 1400px` stays clear of `y = 268.8px`.
- **Centered Captions (`y: 1106..1244px`):** `left: 108px; width: 864px;`, `column-gap: 18px`, max 3 words per frosted dark pill.

---

## 4. Visual Language, Seamless Continuity & Posterize Time

Guided by `video-editing-visual-language.skill.md`:
- **One Dominant Idea Per Shot + True Media:** Combine authentic archival photos, period photography, and Starlight website captures (`starlight_chaos_clarity_hero.jpg`, uncropped `starlight_unified_platform.jpg`, `starlight_team_office.jpg`, `logo-primary.png`).
- **3D DoF Z-Isolation:** Keep walls/backdrop surfaces back at `translateZ(-120px)` and elevate foreground rotated frames/cards explicitly (`z: 10..140`) so 3D tilts never clip or z-fight; shift focus with `filter: blur(...)`.
- **Seamless Continuity Over Harsh Cuts (Overlapping Clips in `index.html`):**
  1. `1 → 2`: Camera pushes (`scale 2.35`) straight into Scene 1's cream Polaroid border, expanding seamlessly into Scene 2's ruled cream ledger.
  2. `2 → 3`: Dim room lights around Scene 2's centered VisiCalc CRT bezel -> dissolve cleanly into Scene 3's centered Gold Gallery Frame around the Apple II monitor.
  3. `3 → 4`: Warm spotlight bloom dissolves into warm cream `"But here's the trap."`.
  4. `4 → 5`: Shared desaturated `paper_chaos_desk.jpg` desk paper stays continuous beneath disappearing bento cards as Scene 5 builds the halftone pipeline.
  5. `5 → 6`: Glowing `#38BDF8` vertical Clarity Beam sweeps a left-to-right `clipPath: inset(...)` wipe matching the left-to-right chaos→clarity pan of Scene 6.
  6. `6 → 7`: Centered Circular Aperture Iris (`clip-path: circle(0% -> 96% at 50% 48%)`) opens directly over live Scene 6's Emerald Mat (held to `47.90s`).
- **Deliberate Posterize Time (`8–12 fps`):** Quantize tactile archival craft using GSAP `ease: "steps(N)"` (`10–12 fps` stepped chalk dust, Polaroid rock, bento paper slams, and stopwatch escapement sweep, plus `12 fps` analog film grain & gate-weave in `doc-overlays.html`) contrasted against 30 fps 3D camera moves and fluid Starlight UI.

---

## 5. Organic Audio Architecture (`SAHU` + Real Foley + Studio Score)

**Strictly zero synthetic oscillator waveforms / AI-slop bleeps.**
- **Narration:** VoiceStudio **`SAHU`** (`voice: "a641ce8f"`, `model: "omnivoice"`, `speed: 1.15`) + local `faster-whisper` `timing.json`.
- **Music Bed (Apple `iLife Sound Effects/Jingles/`):** `Investigation Long.caf` (`0–36.5s`, looped seamlessly) crossfading into `Perspectives Long.caf` (`35.8–54.62s`), automatically **sidechain-compressed** (`threshold=0.025:ratio=4.0`) under SAHU's vocal.
- **Authentic Recorded Foley (`assets/audio/real_sfx/` & `/Applications/iMovie.app/Contents/Resources/`):**
  - Page turns & cardboard drops: `Turning_a_page.wav`, `Old_book.wav`, `Packing Boxes.caf`
  - Chalkboard erase & chalk write: `WWS_Chalk.wav`, `Chalkboard-writing.wav`
  - Felt highlighter drag: `377124_tubbsmedia_marker-lines.wav`
  - Mechanical switches, CRT, & 700K milestone: `Typewriter Electric.mp3`, `Combination Lock Opening.caf`, `Cash Register.caf`, `Canon_T50_shutter_noise.wav`
  - Clock pressure & Rubber Stamp impact (`35.15s`): `Time Passing.mp3`, `Clock Tick.mp3`, `Rubber_seal_dabbed_on_ink_pad.wav` layered with low-passed `Door close 1.mp3` wood desk thud
  - Connected track & resolution: `Servo Movement 01.caf`, ascending trimmed `Bell Transition.mp3` pings, `Camera Shutter.caf` + `Holga_shuttersound.wav`
- **Target Master Loudness:** `-14 LUFS` integrated (verified `-13.7 LUFS` master / `-13.8 LUFS` muxed MP4).

---

## 6. Build & QA Commands

```bash
"/Users/pushkarverma/Library/Application Support/VoiceStudio/runtime/project/.venv/bin/python" scripts/build_sahu_audio.py
python3 scripts/build_captions.py
PATH="$HOME/.local/bin:/usr/local/bin:$PATH" hyperframes check --safe-zone reels --json
PATH="$HOME/.local/bin:/usr/local/bin:$PATH" hyperframes render -o output/starlight-visicalc-doc-reel-v3.mp4 --fps 30 --workers 2
```
