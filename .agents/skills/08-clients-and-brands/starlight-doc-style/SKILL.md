---
name: starlight-doc-style
description: Portable documentary aesthetic and visual language guide (v3) combining tactile Vox/archival craft, symmetric 864px 9:16 grids, condensed Didone typography, Posterize Time cadence, and real recorded Foley for Starlight reels.
---

# Starlight Documentary Aesthetic & Visual Language Guide (`starlight-doc-style`, v3)

**Purpose:** Portable motion & audio design grammar combining tactile Vox/archival craft with `video-editing-visual-language.skill.md` continuity rules for vertical (`9:16`) Starlight Tech Services reels.

---

## 1. Non-Negotiable Production Rules

1. **Symmetric `864px` Visual Grid (`1080×1920`):** Align all HUD tracks, titles, media windows, split bento grids, stacked pipelines, CTAs, and word-synced captions to `left: 108px; width: 864px;` (exact center `540px`, equal `108px` margins Left/Right — 100% clear of Instagram Reels `6%..94%` / `14%..65%` overlays). Keep `>= 28px` reading type minimum; use consistent `20–30px` spacing and equal card padding (`24–28px`).
2. **Typography (`Helvetica Neue` + `Onyx` Condensed Didone Style):**
   - Extract real static `.ttf` weights (`400`, `500`, `700`, `900 CondensedBlack`) from `/System/Library/Fonts/HelveticaNeue.ttc` and pair with condensed `Bodoni Moda` (`900/700` `.woff2` at `scaleX(0.78–0.84)`) via explicit `@font-face` rules so HyperFrames outputs `0` font errors and zero unwanted substitution to `Inter`.
3. **100% Real Recorded Foley (Zero Synthetic Slop):** Source actual recorded foley from `assets/audio/real_sfx/` (CC Wikimedia recordings) + `/Applications/iMovie.app/Contents/Resources/iLife Sound Effects/` & `iMovie Sound Effects/`, plus real `Jingles/Investigation Long.caf` → `Perspectives Long.caf` sidechain-ducked under VoiceStudio `SAHU`. Every sound must match physical on-screen action (chalk scrape, felt marker drag, rubber stamp on ink pad + wood thud, electric typewriter, mechanical counter bell, real camera aperture shutter).
4. **Seamless Match Cuts & Continuity Bridges:** Never leave empty black cuts. Overlap scene containers (`index.html`) so each shot passes cleanly into the next (Polaroid border zooming into cream paper, CRT monitor morphing into gilded gallery frame, continuous halftone desk paper across chaos→pipeline, left-to-right Cyan Clarity Beam wiping chaos away, centered Circular Aperture Iris blooming out of live Emerald Mat).
5. **Posterize Time (`8–12 fps` Craft Cadence):** Use GSAP `ease: "steps(N)"` and `Math.floor(t * 12)` film grain/dust steps on tactile archival props (chalk wipe, Polaroid settle, bento paper slams, stopwatch escapement) while keeping modern Starlight transitions silky at `30 fps`.
6. **3D Z-Layer Discipline:** Anchor backdrop plates at `translateZ(-120px)` and foreground props at `z: 10..140` with subtle `filter: blur(...)` depth-of-field racks so 3D camera rotations never intersect walls or cover active cards.

---

## 2. Color Palette & Verification

```css
:root {
  --bg-dark: #141210;
  --bg-paper: #f4efe6;
  --color-amber: #b86b22;
  --color-emerald: #124d3b;
  --color-crimson: #d62828;
  --color-gold: #f59e0b;
  --color-royal: #1f45b8;
  --font-sans: "Helvetica Neue", sans-serif;
  --font-onyx: "Bodoni Moda", serif;
}
```
Always validate before delivery:
```bash
PATH="$HOME/.local/bin:/usr/local/bin:$PATH" hyperframes check --safe-zone reels --json
PATH="$HOME/.local/bin:/usr/local/bin:$PATH" hyperframes render -o output/final.mp4 --fps 30 --workers 2
ffmpeg -y -i output/final.mp4 -vf "fps=1/2,scale=360:640,tile=6x5" output/contact-sheet.jpg
```

---

## Anti-Website-Slop & Creative Storytelling Rule (Mandatory Override)
- **Never render repetitive walls of HTML cards, pills, and buttons** as a substitute for visual storytelling. Every single beat must **visually depict what the spoken voiceover is saying** using custom illustrations, physical/conceptual metaphors, archival or freshly generated photography, 3D scenes (`three-js`), spatial diagrams, or **real screenshots from `assets/product-media/`** (never fake placeholder mockups).
- **Only Common Constant = Starlight Branding:** Preserve Starlight's brand mark and integrity, while freeing every reel to vary framing, visual metaphors, graphic techniques, and narrative rhythm using the full `.agents/skills/` ecosystem and fresh web/Instagram research.

