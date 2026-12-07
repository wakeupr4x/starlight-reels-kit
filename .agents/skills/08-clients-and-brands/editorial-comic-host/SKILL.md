---
name: editorial-comic-host
description: Single-Host Studio 3D/Pixar Character & Dual-Card (V1 Bold Editorial + V5 Sleek SaaS) Motion Format. Features a realistic talking character host synced frame-by-frame to VO amplitude, dual polarity flips (Cream, Obsidian, Signal Red), boosted Starlight logo watermark, dynamic every-second feature-synced motion graphics (V1-Heavy or V5-Heavy card + animation mixes), and zero-cartoon executive SaaS sound design. STRICTLY ISOLATED—use ONLY when chosen in Creative Intake.
---

# Editorial Host Explainer (`editorial-comic-host`)

**Reference Studies:**
- `references/sheet.jpg` (`Video-1484`, 52.6s) & `references/sheet_v2.jpg` (`Video-48737`, 38.4s)
- `references/v1_heavy_sheet.jpg` (V1-Heavy Propel Hybrid) & `references/v5_heavy_sheet.jpg` (V5-Heavy Propel Hybrid)
- Canvas: `1080×1920`, `30 fps`.

**Isolation Rule:** Keep strictly separate from dual-character skits (`dialogue-duo-stage`), paper Figma reels, and non-host reels. Only **Starlight branding** (`assets/images/logo-mark.png`) carries across when creating Starlight reels.

---

## 1. Visual Polarity, Boosted Watermark & Card Discipline

1. **Full-Screen Polarity Flips (Halftone Wipe + Optical Flash):**
   - **Editorial Cream (`#F0EFEA` / `#F5F4F0`):** Light narrative, discovery, and handoff beats with subtle dot grid.
   - **Obsidian Charcoal (`#111115` / `#0D0F14`):** Product reveal, RAG architecture, and dual security governance beats.
   - **Signal Crimson / Red (`#DC3522` / `#C8281A`):** High-impact CTA finale.
   - Use `#halftone-wipe` + subtle `#fx-flash` across beat polarity flips so every cut lands sharply without empty frames.

2. **Boosted Starlight Logo Watermark & Conic Spectrum Glow:**
   - Render `#bg-spectrum-glow` (conic Starlight gradient blur, slowly rotating `64°` across video) behind `#bg-starlight-watermark`.
   - Apply `assets/images/logo-mark.png` via CSS `background: url(...) center/contain no-repeat` on `#bg-starlight-watermark` with `data-layout-allow-overflow="true"` (prevents duplicate-`<img>` lint conflicts), radial soft mask (`18% -> 58% -> 84%`), and slow continuous rotation (`24°`, `scale 1.09`).
   - **Approved Opacity Levels:** `0.16` on Cream, `0.20` on Obsidian, `0.22` on Signal Red.

3. **Zero Slide/Pillar Numbers, Zero Phone Numbers (Email Only) & No Unrelated Generic 3D:**
   - **NEVER** render slide numbers, pillar numbers (`01`, `Pillar 2`, `Step 1`), or outer wrapper frames around motion graphic diagrams.
   - **NEVER** include any phone number or mobile digits anywhere in scripts, voiceovers, UI mockups, or CTA screens — **only email (`hello.it@starlight-india.com`)** and/or `starlight-india.com` are allowed.
   - **NEVER** substitute generic disconnected 3D primitives (abstract crystals, spinning polyhedra, random spheres) or bare cardless flowcharts for concrete product visuals. Every motion graphic must directly visualize what the voiceover is explaining.

---

## 2. Dual Approved Motion Graphic Styles (`V1` + `V5` Cards & Animations)

Combine or offer **V1-Heavy** (`4` V1 beats + `2` V5 beats) and **V5-Heavy** (`4` V5 beats + `2` V1 beats) when producing reels:

| Element | **V1 Signature (Bold Editorial Cards)** | **V5 Signature (Executive SaaS Glass Cards)** |
| :--- | :--- | :--- |
| **Surface Framing** | Crisp `3.5px solid #111111` borders + hard offset shadow (`6px 6px 0 #111111`) | Matte frosted studio cards (`1.5px` subtle hairline border, soft studio elevation `0 22px 48px`) |
| **Problem / Hook** | Bouncing `ERR ???` wind-up bot, blinking sparks/eyes, `"Wait... which brochure?"` bubbles & dashed `UNANSWERED` ticket | Sleek Legacy Bot chat thread showing buyer query, looping keyword matcher, `"Sorry, I didn't understand"` fallback & `INTENT LOST` bar |
| **RAG / Core Engine** | Dark bold source pills (`Project PDFs`, `Specs`, `URLs`) firing glowing Bezier packets into crimson `PROPEL` hex core → `WhatsApp` & `Website Chat` | Frosted dark source cards streaming luminous optical Bezier pulses through precision concentric radar core → verified frosted channel cards |
| **Discovery / Flow** | Circular `BUYER INTENT` sonar radar sweep → isometric apartment tower + orbiting `360°` badge → routed ticket | `BUYER INTENT EXTRACTION` analyzer card → hairline architectural elevation blueprint (`360° TOUR READY`) → animated completion bar |
| **Security / Locks** | Giant Cobalt Padlock `Human RBAC` (`shackle snap` + dial rotation) alongside Crimson `AI SHIELD` (`laser sweep` + deflecting breach probes) | Twin dark glass architecture cards (`LOCK 01 · RBAC` & `LOCK 02 · RETRIEVAL`) with optical scan line and role/isolation badges |
| **Handoff & Finale** | High-speed crimson `ZERO RESTART` baton conduit + bold hero CTA ticket (`Talk to Starlight · starlight-india.com ↗`) | `Qualified Context` summary card → `ZERO RESTART` fiber → `Sales Team` equalizer console + elevated matte hero CTA card |

### Dynamic Every-Second Motion Rules
- Keep continuous alive motion in every beat: camera push-in (`#scene-camera` `scale: 0.985 -> 1.035` with `immediateRender: false` on delayed `fromTo` tweens), marching dashed SVG wires (`strokeDashoffset`), physical path-following packets (`path.getPointAtLength()`), radar sweeps, bouncing typing dots, equalizer bars, and progress bars.
- **GSAP SVG Coordinate Safety:** Precompute `path.getTotalLength()` once at build time outside `onUpdate`, and wrap any SVG group carrying `transform="translate(x,y)"` inside an outer `<g transform="translate(x,y)">` before animating `x`/`y` on the inner `<g>`.

---

## 3. Realistic Talking Character Host Rig (`1080×1920`)

1. **Consistent Studio 3D/Pixar Character Portraits:**
   - Generate consistent bottom-right poses on chroma green (e.g., `host_think` for problem/security thinking; `host_point` for solutions/discovery/handoff/CTA) and key cleanly with `ffmpeg colorkey` into transparent RGBA PNGs (`896×1200`).
   - Display inside fixed-ratio `.host-frame` (`470px × 629.46px` anchored bottom-right `right: 12px; bottom: -16px;`) with natural chest breathing (`y: -7px`) and expressive head-nod cadence (`rotation: ±1.35°`) restricted to active VO timestamps.
2. **Real Audio-Driven Chin & Mouth Rig (Zero Flat Cartoon Mouths):**
   - Crop feathered native lower-lip & chin skin/beard cutouts (`chin_think.png`, `chin_point.png`) from the exact PNGs using `ffmpeg geq`.
   - Layer behind them a small Gaussian-feathered oral cavity (`#mouth-cavity`, `blur(0.45px)`) + muted warm-ivory upper teeth edge (`#mouth-teeth`, never harsh `#FFFFFF`).
   - Extract a 30 fps RMS amplitude envelope (`vo_env.json` → `assets/js/vo_env.js`) directly from `voice_clean.wav` so the chin patch translates cleanly (`0..3.9px`) and the cavity opens in tight sync with spoken syllables while staying completely closed/invisible during pauses.
   - *(Full implementation reference: `references/talking_rig_and_pro_audio.md`.)*

---

## 4. Audio Design Rules (Strict Non-Cartoon Pro SFX + `-14 LUFS`)

- **ZERO Cartoon SFX:** Never use `Cartoon Boing`, `Clock Wind Up`, walkie-talkie static, comical metal clanks, rubber ink stamps, or cheesy sci-fi laser swells.
- **Approved Executive SaaS SFX Suite (`scripts/build_pro_sfx_template.py`):** Synthesize/mix clean `48 kHz` pro UI cues (`sub_drop.wav`, `air_whoosh.wav`, `ui_tap.wav`, `soft_alert.wav`, `lock_detent.wav`, `glass_chord.wav`) plus subtle filtered clicks/pings (`lowpass=f=5200`) layered with a warm filtered breakbeat bed (`lowpass=f=3600`, sidechain-ducked beneath the VO).
- **Voiceover (`Option A VoiceStudio` or `Option B Google AI Studio GEMINI_API_KEY`):** For Gemini TTS (`gemini-2.5-flash-preview-tts`, voice `Charon`, crisp Indian English conversational tone), store API key strictly in local gitignored `.env` (`chmod 600`), never printed or committed.
- **Loudness & Stream Gate:** Master to **`-14.0 LUFS` (`±0.2 LU`)**, true peak **`<= -1.4 dBTP`**, `1080×1920`, `30 fps`, passing `npx -y hyperframes check . --safe-zone reels` with `0` layout/runtime/motion/craft/audio errors and `100%` WCAG AA text contrast before delivery.
