---
name: starlight-hybrid-visual
description: Combined visual storytelling and production skill for Starlight Tech Services (starlight-india.com) vertical 9:16 reels combining tactile documentary depth (starlight-doc-style principles), dual-world frosted/obsidian UI explainers (learned frame-by-frame from Video-20691, Video-62639, Video-62659), and video-editing-visual-language. Use when producing Starlight SaaS/AI/real-estate POV reels, WhatsApp & calendar automation demos, or hybrid documentary-meets-UI vertical videos.
---

# Starlight Tech Services — Hybrid Visual & Motion Language Skill (`starlight-hybrid-visual`)

**Purpose:** Master visual storytelling system combining **first-person / tactile documentary craft** (matching `08-clients-and-brands/starlight-doc-style` principles without modifying that skill), **sleek dual-world UI/system explainers** (learned frame-by-frame from `Video-20691.mp4`, `Video-62639.mp4`, `Video-62659.mp4`), and **`02-short-form-reels/video-editing-visual-language`**. Built for high-retention Starlight Tech Services reels (`9:16` vertical, `1080×1920`, `30 fps`, **HyperFrames** + **VoiceStudio `SAHU`**).

> *Note: This combined production skill sits alongside `08-clients-and-brands/starlight-doc-style/SKILL.md`, leaving the original documentary style skill 100% untouched.*

---

## 1. The Hybrid Aesthetic: Dual-World Storytelling + Documentary Depth

Rather than locking an entire reel inside flat SaaS slides or solely static archival cards, bridge **three visual planes** seamlessly across every beat:

1. **Real-World Documentary / POV Layer (Tactile Proof):**
   - Authentic first-person POV photographs, real construction/office environments, hands-busy physical props (blueprints, brass keys, smartphones, architectural towers from `business-agent-frontend.onrender.com/demo/real-estate.html`), film grain (`12 fps` stepped overlay), Venetian light gradients, and **Depth-of-Field blur** (`filter: blur(4px–11px)`) when pulling forward into UI layers.
2. **Daylight Frosted Clarity World (Client-Facing Apps & Results — `Video-62639` Style):**
   - Bright sunlit photography / frosted `#F8FAFC` off-white device frames (`rgba(255,255,255,0.94)`), subtle dot-matrix texture, WhatsApp emerald (`#047857` badges for WCAG AA+ readability with `#DCF8C6` message bubbles), architectural indigo (`#4F46E5`), clean media cards, and realistic message/calendar push confirmations.
3. **Midnight Obsidian System World (Under-the-Hood AI & Automation — `Video-20691` / `Video-62659` Style):**
   - Deep radial obsidian spotlight (`#090B1A -> #161C3D`), micro-dot technical grid, translucent dark navy glass UI cards (`rgba(17, 24, 48, 0.88)` + `1px` crisp rim borders), curved/linear glowing SVG signal beams (`stroke-dashoffset`), illuminated toggle/slot locks, and interactive **vector cursor clicks with expanding concentric ripples**.

---

## 2. Signature Visual Grammar (Learned From the 3 Reference Samples)

1. **Top-Third Dynamic Word-Illuminated Headlines (`y: 288..444px`):**
   - Render the **spoken narrative line cleanly in the top third** inside a dark frosted pill (`rgba(9,12,24,0.72)`), `<= 5 words` across max `2 lines`:
     - Upcoming words stay softened (`opacity: 0.45`, `#CBD5E1`).
     - Active words pop bright `#FFFFFF`.
     - High-impact emotional/proof words (`site visit`, `WhatsApp`, `2 second`, `₹85L`, `lock`, `ESTATE`) switch to **italic editorial serif** paired with a tinted sky-blue frosted highlight pill (`rgba(56,189,248,0.22)`).
     - Phrase transitions recede smoothly with a slight Z-blur dissolve (`filter: blur(6px–7px)`).
2. **Clean Centered Brand Watermark (`y: 1142..1226px`):**
   - Center the `@starlighttech.in` frosted handle badge symmetrically (`x = 540px`) directly under the captions lane inside the `108..972px` safe band (do **not** add `01 / 05` step/page numbering pills on the bottom-right; rely solely on the top thin progress track for timeline progress).
3. **Keyword Comment Trigger Pill CTA (Final Beat):**
   - Full-width frosted midnight pill (`border-radius: 999px`) featuring a left gradient orb, stepped letter-by-letter keystroke typing (`E S T A T E`), blinking cursor, vector pointer click + ripple on the glowing blue **Send** circle, and automated DM delivery confirmation card below.
4. **Crisp Inline SVG Icons Over Raw Unicode Emojis:**
   - Avoid headless-Chromium missing-font monochrome glyphs for emojis (`🙈`, `⚡`, `📩`). Always render custom inline SVGs inside pills, badges, and confirmation cards for pixel-crisp vector scaling at `1080×1920`.

---

## 3. Recommended Font Pairing (`>= 28px` Floor Everywhere)

Bundle local `.woff2` files via explicit `@font-face` in `index.html` (avoid unmapped fallbacks):
1. **Primary Geometric Sans — `Plus Jakarta Sans` (`500, 700, 800`):** Crisp modern geometric readability for top-third headlines, WhatsApp/Calendar cards, and UI callouts (`28px–44px`).
2. **Editorial Contrast Accent — `Instrument Serif` (`400 Regular` & `400 Italic`):** Elegant editorial contrast on emphasized words (`56px` inside top headlines & `46px` tactile badges).
3. **Telemetry / Timestamp Mono — `JetBrains Mono` (`600`):** Live DB status chips (`DB FETCH · 2.0s`), phone numbers, handle watermark (`@starlighttech.in`), and typed CTA keywords (`ESTATE`).

---

## 4. Visual Decision Matrix (`video-editing-visual-language` + Hybrid Mapping)

Choose **one primary visual device + at most one support accent** per story beat based on what the script claims:

| Narrative / Script Situation | Primary Technique & Visual Representation | Motion & Sound Pairing | Avoid |
|------------------------------|--------------------------------------------|------------------------|-------|
| **Real-World Conflict / POV Hook** (*"I'm mid site-visit, hands full"*) | **1st-person POV Photography (`2.5D Parallax`)** + floating physical/glass push toast | **Posterize Time (`12 fps` stepped handheld breath)** + footstep ambience + notification chime + 4-step buzz rattle | Busy multi-card collages or tofu emoji glyphs during the 0–3s hook |
| **Customer Inquiry & Fast AI Response** (*"Buyer asks on WhatsApp, AI replies in 2s"*) | **PiP Frosted Phone UI (`Ask Star`)** + real project photo card (`Star One`) + floating `DB MATCH` badge + **Open Viewing Experience** preview | `blur(11px)` POV background + bubble pop, tap, crisp reply chime | Tiny `<28px` chat text or external names (`Avinash`, `Ask Avi`) |
| **4-Tab Interactive Viewing Showroom** (*"Floor Plan -> 3D View -> Location -> 360° VR"*) | Frosted 4-tab device frame (`Floor Plan` real layout SVG/PNG -> `3D View` real 3D massing PNG -> `Location` proximity hub w/ `Airport`, `Metro Station`, `Hospital`, `Tech Park` -> `360° VR` interior pan + Day/Evening toggle) | Glass upward wipe, tab click ticks, radial route beams (`stroke-dashoffset`), VR chime, lighting pop | Placeholder fake CSS grids or skipping `Location Advantages` |
| **Smart Q&A + Autonomous Booking** (*"Mid-chat doubt? AI answers + suggests & books slot"*) | **Midnight Obsidian Node Flow** + Buyer Question bubble + glowing SVG trace beam + AI Reply card + Saturday Site Visit lock w/ cursor click | Circular midnight portal bloom + SVG stroke beam + reply chime + booking confirm chime | `"bina flow tode"` filler or broken flow state |
| **Resolution / Tangible ROI Payoff** (*"No scattered photos. Direct confirmed visits."*) | **Bright Sunlit Balcony Reveal** (upward clarity wipe) + dark top gradient scrim + Starlight banner + `2-col` Metric Tiles (`2 sec`, `360° VR`) | Camera shutter snap + crisp confirm chime | Dense multi-metric walls obscuring photography |
| **Lead-Magnet / Comment Keyword CTA** (*"Comment ESTATE for demo link"*) | **Frosted Comment Bar UI** typing exact keyword letter-by-letter + glowing **Send Button Ripple** + **DM Confirmation Card** | Crisp keystroke ticks (`steps(N)`) + send pop + DM chime | Flashing salesy banners or unicode glyph boxes |

---

## 5. Continuity, Naming, & Audio Rules

1. **Symmetric `864px` Safe Grid (`1080×1920`):** Keep all primary containers aligned to `left: 108px; width: 864px;` (exact center `540px`), clearing IG Reels safe bands (`y: 269..1248px`, `x: 65..1015px`), with `>= 3:1` WCAG AA large-text contrast everywhere. Center the **`@starlighttech.in`** badge horizontally (`justify-content: center`) below the captions lane; never add `01 / 05` page numbers.
2. **Client-Safe Brand Naming:** Always use **`Star One`** (project), **`Ask Star`** (concierge AI), and **`@starlighttech.in`** (Instagram). Never show external third-party builder names (`Avinash`, `Avinash Chitwan`, `Ask Avi`, or third-party group footers).
3. **Continuous Visual Flow ("Something Ends, Another Begins"):** Overlap adjacent scenes inside `index.html` using motivated transitions: toast scale-up into Scene 2 mobile UI, upward clarity glass wipe into the 4-tab Showroom, circular obsidian portal blooming into Scene 4 Q&A/Booking, upward clarity wipe exposing the sunlit terrace CTA in Scene 5.
4. **Gemini TTS Hinglish Pattern (`Charon` via `scripts/studio_voice.py`):** When `GEMINI_API_KEY` is configured (env or `.env`), `scripts/studio_voice.py` uses **`gemini-2.5-flash-preview-tts`** (`Charon`, warm urban Indian Hinglish). Provide `ttsText` per segment using **Devanagari** for Hindi words (`"WhatsApp पे flat की बीस photos..."`, `"AI खुद answer करता है और suggestions भी देता है."`) alongside Roman Hinglish `text` for captions! *(On macOS VoiceStudio setups, `SAHU` remains compatible; without `GEMINI_API_KEY`, `edge-tts` acts as fallback.)*
5. **Balanced `-14 LUFS` Audio Mix (`scripts/studio_audio.js`):** Layer speech (`-15 LUFS`), subtle 3-act BGM sidechain-ducked under voice (`sidechaincompress`), and crisp UI clicks/wipes/chimes normalized to **`-14 LUFS`** integrated (`TP <= -1.5 dBFS`).

---

## 6. Production Verification Commands

```bash
python scripts/studio_voice.py --spec voice_spec.json --out-dir assets/audio
node scripts/studio_audio.js --timing assets/audio/timing.json --voice assets/audio/voice_clean.wav --out assets/audio/master.wav
npx -y hyperframes check . --safe-zone reels
npx -y hyperframes render . -o renders/starlight-reel.mp4 --fps 30 --workers 2
```
