---
name: starlight-white-ui-morph
description: Current production visual and motion style for Starlight Tech Services (starlight-india.com) clean White Studio UI-Morph vertical 9:16 reels (validated on OmniOne Smart Real Estate OS). Uses pure white dot-matrix canvas, exact Starlight logo spectrum colors, Helvetica Neue only, card-free floating top captions, expanded IG Reels safe zone (y=436..1396px), zero slide numbers or unverified TM marks, fluid cross-act morphs, and dual VoiceStudio or Google AI Studio Gemini TTS narration at -14 LUFS.
---

# Starlight Tech Services — White Studio UI-Morph Style (`starlight-white-ui-morph`)

**Purpose:** The signature **White Studio UI-Morph** reel system combining minimal bright UI architecture with continuous zero-cut morphs, literal visual-to-voiceover context lock, and Starlight Tech Services' exact brand spectrum. Reference build: **`reels/2026-11-29-omnione-white-ui-morph/`** and contact sheet **`references/contact-sheets/omnione-white-ui-morph-final-sheet.jpg`**.

---

## 1. Visual Grammar & Brand Tokens (Zero Deviation)

1. **White Studio Dot-Matrix Ground (Persistent Across Acts):**
   - Place the studio background on `#base-ground` (`z-index: 0`) inside `index.html`, keeping sub-composition roots (`stage-act1`, `stage-act2`) `background: transparent` so cross-act UI morphs never suffer opaque background cuts:
     - `radial-gradient(rgba(15, 23, 42, 0.055) 1.2px, transparent 1.2px) 0 0 / 36px 36px, linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 56%, #F1F5F9 100%)`
   - Soft ambient stage halo (`rgba(36,174,222,0.12)` / `rgba(0,186,144,0.12)` / `rgba(252,138,12,0.12)`) shifts slowly per beat behind frosted UI cards (`#FFFFFF`, `border: 1.5px solid #E2E8F0`, `border-radius: 28px`, subtle elevation shadow).

2. **Exact Starlight Logo Color Spectrum (`logo-mark.png`):**
   - **Crimson `#AE001E`:** Legacy friction alerts, unsynced CRM warnings, red caption emphasis pills
   - **Tangerine `#FC8A0C` (`#EA580C` / `#C2410C` text):** Portals sync, Step 01 routing, site construction rise
   - **Citron Lime `#A8CC0C` (`#4D7C0F` dark-accessible text):** Progress trajectories & status bands
   - **Emerald Teal `#00BA90` (`#047857` dark-accessible text):** 24/7 AI bot live status, confirmed site visits, handover toggles
   - **Cerulean Sky `#24AEDE` (`#0284C7` dark-accessible text):** Interactive 3D Buyer Portal, primary OS hub & DM CTA bars
   - **Slate Ink `#0F172A` / Secondary `#475569`:** High-contrast primary and secondary copy (`avoid low-contrast light gray #94A3B8 on small text`).

3. **Typography (`Helvetica Neue` Only) & Readability Floor:**
   - Load static extracted TTF weights (`HelveticaNeue.ttf`, `HelveticaNeue-Medium.ttf`, `HelveticaNeue-Bold.ttf`, `HelveticaNeue-Italic.ttf`, `HelveticaNeue-CondensedBlack.ttf` from `assets/fonts/`). Never mix serif or monospace display fonts in White Studio reels.
   - Non-heading UI copy, checklist items, cards, buttons, and chat bubbles: **`>= 28–32px`**; helper kickers/tags: **`>= 18–24px`**.

---

## 2. Safe Zone Envelope, Top HUD & Card-Free Captions

Follow **`references/ig-reels-9x16-safe-zone-guide.png`** (`1080×1920`) and **`references/starlight-hud-lockup-reference.jpg`**:
- **Top Clearance (`>= 220px`):** Place the Starlight HUD at **`top: 222px; left: 72px; width: 936px`**.
  - Left white pill: `[logo-mark.png]` + **`STARLIGHT TECH SERVICES`** (zero `@starlight.slts` IG handle).
  - Right white badge: **`OMNIONE · REAL ESTATE OS`** (or matching product/topic slug) + **ZERO slide numbers (`01 / 10` banned)** and **ZERO unverified `™` marks**.
  - Beneath HUD pills: full-width Starlight Rainbow Progress Bar (`#AE001E → #FC8A0C → #A8CC0C → #00BA90 → #24AEDE`) terminating in an OS cube icon ring.
- **Card-Free Floating Top Subtitles (`top: 296px; height: 126px`):**
  - Render `42px` Helvetica Neue word-by-word animated captions directly on the clean white canvas (`background: transparent; border: none; box-shadow: none`).
  - Lock hyphenated/numeric pairs (`"3D tour"`, `"2 sec"`, `"6 Modules"`, `"OmniOne OS"`, `"DM"`) so pairs never split across caption screens.
- **Lower Interactive Stage (`top: 436px; left: 72px; width: 880px; height: 960px`):**
  - Reaches `y = 1396px` cleanly inside Instagram's `450px` bottom clear limit (`y <= 1470px`) while staying left of `x = 952px` (`128px` clearance for the `100px` bottom-right Reels action column) and `>= 35px` off the left edge.

---

## 3. Continuous UI Morphs & Visual-to-VO Lock

1. **Hold Until Spoken Message Lands:** Never cut or dissolve an infographic mid-explanation. Let each element animate into clarity right on its spoken trigger and remain legible until the full beat's insight finishes before morphing out cleanly into the next beat.
2. **Literal Visual Depiction:**
   - *Portals / 3D Tour / e-Booking* → Portal source pills streaming traces into an interior photo (`360° LIVE`), crisp floorplan blueprint overlay, and animated `✓ e-Book` cursor press.
   - *24/7 AI Chatbot / Schedule* → Clean white mobile frame running live WhatsApp messages, property thumbnail + rate reply (`2.0s DB REPLY` arc), and locked `SAT 4 PM` calendar slot card.
   - *Smart CRM Steps* → Step `01 · ROUTING` squarely anchored on the bottom starting baseline (`y = 720` inside SVG `900px` frame), stepping up cleanly to `02 · VISITS` and `03 · NEXT STEPS · 100% Visible`.
   - *Hero Reveal Timing:* Bring Starlight / OmniOne into the hero center within `<= 10–15s`.
3. **Calm Conversational Pacing & Mix (`-14 LUFS`):**
   - Ask the user whether to synthesize narration with **VoiceStudio** (local cloned voice such as `test-1` / `SAHU`) or **Google AI Studio (`GEMINI_API_KEY`)**, pacing calmly around `0.94–0.98x` so every Hinglish/English word lands cleanly.
   - Verify spoken words via Whisper + direct playback listening, pair with a chill ambient groove and crisp macOS/UI clicks (`shutter`, `tink`, `pop`, `glass`, `typewriter`, `sparkle`), master to **`-14.0 LUFS`**, verify `hyperframes check --safe-zone reels` (`0` errors), and inspect the final `6×5` contact sheet + key frames before delivery.
