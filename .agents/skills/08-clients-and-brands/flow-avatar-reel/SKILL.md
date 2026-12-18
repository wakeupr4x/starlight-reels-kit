---
name: flow-avatar-reel
description: Real-Human Flow Avatar Presenter & Viral Kinetic Hook 9:16 Style (`Omni 1.2 Flash`). Uses verified multi-angle executive/founder avatar images (`assets/avatars/`), Flow-native audio & lip-sync strictly at 1.0x speed, enlarged live corner PiP overlay (`308×410px`), Instagram/TikTok 3-tier stacked kinetic hook typography, big visual-first motion graphics (minimal card/text clutter), automatic Gemini/Flow watermark stripping, max 1-2 product name mentions, and a 2-3 call Flow credit & token optimizer. STRICTLY ISOLATED — use ONLY when chosen in Creative Intake.
---

# Flow Avatar Presenter & Viral Kinetic Hook (`flow-avatar-reel`)

> **Use Case:** High-trust Hinglish or Indian English vertical `9:16` (`1080×1920`, `30 fps`) product explainers & founder reels starring Starlight's verified real-human presenter generated cleanly with **Google Flow (`Omni 1.2 Flash`)**, paired with big visual motion graphics and Instagram/TikTok-style stacked kinetic hook captions.
>
> **Isolation Rule:** Load ONLY when selected in Creative Intake (`08-clients-and-brands/_INDEX.md`). Keep strictly separate from Pixar comic host (`editorial-comic-host`), 2-character skits (`dialogue-duo-stage`), paper editorial (`paper-figma-editorial`), and character-free styles. Combine ONLY with Starlight brand mark (`assets/images/logo-mark.png`), real product media, and shared technical engines (`01`–`06`).

---

## 1. Pre-Curated Multi-Angle Avatar Kit (Zero Look-Dev Waste)

All 3 watermark-free `9:16` studio anchors matching the verified multi-angle facial geometry are packaged directly inside `assets/avatars/`:

| File | Wardrobe & Camera Angle | Best Used For |
| :--- | :--- | :--- |
| **`assets/avatars/avatar_01_front_executive.jpg`** | Tailored ivory-cream blazer + charcoal mock-neck, straight eye-level front camera, daylight glass office | High-retention `0–8s` Hook (`1080p` Start Frame) & full-screen Outro |
| **`assets/avatars/avatar_02_3q_navy_studio.jpg`** | Midnight-navy blazer + warm ivory satin top, `25°` 3/4 presenter angle, wood-and-glass studio | Mid-reel enlarged corner PiP cam & executive explainer beats |
| **`assets/avatars/avatar_03_3q_slate_founder.jpg`** | Charcoal-slate wool blazer + stone-beige knit top, `20°` 3/4 founder angle, sunlit studio lounge | Founder insights, alternate hooks, B2B/SaaS product storytelling |

- **Strict Face & Eye Rules:** Zero eyeglasses/sunglasses, authentic skin texture, `>=20%` top headroom for upper stacked hook typography, and zero corner watermarks.

---

## 2. Viral Stacked Hook Typography + Visual-First Grammar

*(Full CSS tokens & safe-zone layout specs: `references/viral_typography_and_pip.md`)*

1. **3-Tier Stacked Viral Hook & Key-Beat Lockups (IG/TikTok Style):**
   - Never trap punchlines inside tiny uniform black pill boxes across the screen.
   - Format hooks and key statements as staggered typographic lockups directly over open canvas / crisp feathered upper vignette:
     - **Line 1 (`Kicker`):** `36–40px` Weight `800` crisp `#FFFFFF` lead-in.
     - **Line 2 (`HERO KEYWORD`):** `92–114px` Weight `900` electric accent (`#D9FF3F` chartreuse lime / `#34D399` emerald / `#38BDF8` sky cyan) with `-0.04em` tight tracking + glow + `scale` snap (`0.84 -> 1.03 -> 1.0`).
     - **Line 3 (`Sub-Punch + Vector Icon`):** `46–54px` Weight `800` right-staggered `#FFFFFF` paired inline with a glowing animated SVG stroke icon (`paper plane`, `red stopwatch`, `3D cube`, `shield lock`, `email envelope`).
2. **Enlarged Live Lip-Synced Corner PiP (`308×410px`):**
   - Mid-reel screen/graphic scenes keep the Flow presenter speaking in a bold **`308×410px`** (`border-radius: 30px`, crisp `3px` light border) rounded PiP at bottom-right (`right: 28px; bottom: 50px;`), using `640×854` high-DPI cropped footage (`v2_pip.mp4`).
   - Reserve bottom-right `y > 1420px, x > 720px` so main buttons, cursors, and charts remain 100% unobstructed.
3. **Visual-First & Anti-Clutter Motion Graphics (Not Text-Card Heavy):**
   - Depict workflows with **large, bold visual components (`85–94%` canvas scale)**: pulsing notification pings, handheld/overhead zoomable screens with live cursor clicks & embedded product walkthrough video (`walkthrough_clean.mp4`), icon-to-hub convergence streams (channel SVG logos flowing into 1 unified profile orb), and animated beam/shield locks — **never crammed small multi-column text spreadsheets**.
4. **No Repeating Brand/Product Name Spam:**
   - Mention the product name **at most `1–2` times** across the entire script (once on clear reveal or CTA); refer to it naturally elsewhere (`AI agent`, `smart system`, `instant reply`, `link`).
5. **No Phone Numbers — Email Only (`hello.it@starlight-india.com`):**
   - Zero phone digits, `+91`, or WhatsApp call numbers anywhere in script, captions, mockups, or CTA.

---

## 3. Gemini / Flow Watermark Removal + Strict `1.0x` Optimizer

Every Flow / Gemini video or image must pass through `scripts/flow_avatar_prep.py` before composition:

1. **Remove Gemini / Flow Watermark Automatically:**
   - **Videos (`1080×1920` or `720×1280`):** `uv run --with pillow,numpy python3 scripts/flow_avatar_prep.py clean-video raw.mp4 clean.mp4` applies calibrated proportional `ffmpeg delogo` over the bottom-right 4-point Gemini/Veo sparkle (`x=860, y=1700, w=82, h=82` at `1080p`; `x=572, y=1132, w=58, h=58` at `720p`) at native `30 fps` CFR without blurring the face or upper frame.
   - **Images:** `python3 scripts/flow_avatar_prep.py strip-image raw.jpg clean.png` removes bottom-right sparkle stamps cleanly before repo commit or Flow upload.
2. **Hybrid Minimum Token / Credit Flow Blueprint (`Omni 1.2 Flash` Face-Only + `Veo 3.1 Lite` / `0 cr` Hyperframes B-Roll):**
   - **Rule A (`Omni 1.2 Flash` = Face-Visible Segments ONLY):** Spend `Omni 1.2 Flash` (`24` cr/`8s`) strictly where the presenter's face & lip-sync appear (`0–8s` Hook, `8–24s` `Extend` for enlarged PiP keeping **100% identical voice**, and `1080p` Outro).
   - **Rule B (`Veo 3.1 Lite` or `0 cr` Hyperframes = Non-Face Scenes):** NEVER spend `Omni 1.2 Flash` credits on no-face B-roll! Use `0`-credit Hyperframes visual components & embedded product video by default; if AI-generated no-face B-roll is explicitly needed, generate it with **`Veo 3.1 Lite`** (`10` cr, muted underlay under `Omni 1.2 Flash`'s single continuous voice track so the speaker's voice never changes!).
   - **Gate 1 First:** Lock ~`68–80` word script (`<= 1–2` product name mentions, zero phone numbers) and run `python3 scripts/tribev2_precheck.py --text script.txt` BEFORE opening Google Flow.
   - **Minimal Generation Sequence:**
     - **Call A (`Frames to Video · 1080p Upscaled`, `24` cr):** `avatar_01_front_executive.jpg` -> `8s` Hook (`1.0x` strictly).
     - **Call B (`Extend · 16s`, `48` cr):** Mid-reel lines seamlessly extending Call A -> slice to `640×854` PiP (`720p` extend yields >`100%` native pixel density inside `308×410px` with identical continuous voice).
     - **Call C (`Frames to Video · 1080p Upscaled`, `24` cr):** `avatar_01_front_executive.jpg` (or saved smiling neutral frame) -> `8s` Outro CTA.
     - **Single Cached Transcribe + Audio Master:** Run `gemini-transcribe-1` ONCE (`transcribe_raw.json` cached) + FFmpeg sidechain breakbeat & non-cartoon pro SaaS SFX mastered to `-14.0 LUFS` (`master.wav`).
3. **Hyperframes Zero-Lint Safety:** Animate ONLY GPU transforms (`x`, `y`, `scale`, `rotation`, `opacity`) — never `left`/`top`/`width`/`height` — and verify `npx hyperframes check . --safe-zone reels` reports `0` errors / `0` warnings prior to `--strict-all` render.
