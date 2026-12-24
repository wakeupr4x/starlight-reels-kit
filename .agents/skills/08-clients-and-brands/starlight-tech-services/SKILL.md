---
name: starlight-tech-services
description: Master creative and technical brand skill for Starlight Tech Services Pvt Ltd (starlight-india.com) vertical 9:16 documentary, UI-morph, and motion-graphics reels using Helvetica typography only, disciplined 3-4 color palette, Starlight rainbow progress HUD, symmetric layouts, HyperFrames, VoiceStudio SAHU, and real recorded Foley.
---

# Starlight Tech Services — Master Brand & Reel Production Skill (`v5`)

**Purpose:** Master creative & technical specification for producing high-retention vertical (`9:16`, `1080×1920`, `30 fps`) reels for **Starlight Tech Services Pvt Ltd** ([www.starlight-india.com](https://www.starlight-india.com/)), fusing **tactile documentary craft** (`starlight-doc-style`), **single-hero morph continuity** (`ui-morph-reel`), and **`02-short-form-reels/video-editing-visual-language`** using **HyperFrames**, **VoiceStudio (`SAHU`)**, and 100% real recorded Foley.

---

## 1. Client Branding & Top HUD Signature (Exact Reference Lockup)

- **Never Mention Social Handles:** Never render `@starlight.slts` or IG handles anywhere on screen.
- **No Phone Numbers — Email Only (Mandatory Contact Rule):** **NEVER** include any phone number, WhatsApp dial number, or `+91 ...` digits in any video script, VO, UI mockup, caption, or CTA. **Only include official email (`hello.it@starlight-india.com`)** and/or website (`starlight-india.com`).
- **Exact Starlight Brand HUD (`left: 108px; width: 864px; top: 192px`):**
  - Dark warm capsule badge (`background: rgba(24, 18, 12, 0.78); border-radius: 999px; padding: 8px 22px 8px 12px;`): `[logo-mark.png]` + tracked uppercase **`S T A R L I G H T   T E C H   S E R V I C E S`** (`Helvetica Neue`, white `#FAF7F0`, `letter-spacing: 0.16em`).
  - Flush beneath the capsule: full-width subtle white track (`rgba(255,255,255,0.24)`) filled dynamically by the **signature Starlight rainbow gradient progress bar** (`linear-gradient(90deg, #E11D48, #EA580C, #F59E0B, #10B981, #0EA5E9, #6366F1)`), terminating into an amber-rimmed circular chapter icon badge on the far right (`x = 914..972px`).

---

## 2. Helvetica-Only Typography & Strict 3–4 Color Discipline

1. **Helvetica Only Across the Entire Reel:**
   - Do **not** mix serif, monospace, or multiple decorative fonts inside videos. Use strictly **`Helvetica Neue`** weights (`Medium 500`, `Bold 700`, `Bold Italic`, `CondensedBlack 900`) bundled via `@font-face` across headlines, emphasis words, numerical counters, HUD text, labels, and captions.
2. **Strict 3–4 Color Palette (Zero Multi-Color Clutter):**
   - Limit canvas, shapes, charts, and diagrams strictly to **4 cohesive tones** (+ neutral ivory `#FAF7F0` on dark):
     1. **Obsidian Charcoal:** `#141210` (dark ink & charcoal bases)
     2. **Warm Documentary Amber / Ivory Cardstock:** `#B86B22` / `#9C5417` cutting-mat tone + `#FAF7F0` / `#F4EFE6` neutral ivory
     3. **Crisp Royal / Sky Blue Accent:** `#0284C7` / `#38BDF8` (single primary tech/OS highlight color)
     4. **Muted Crimson (alerts/friction only):** `#D62828` — OR use subtle amber + charcoal + blue alone!
   - *(Only the tiny top branding hex mark & rainbow progress strip carry multi-color spectrum.)*

---

## 3. Symmetric Alignment, Equal Padding & Goldilocks Background DoF

1. **Strict Symmetry & Equal Internal Padding:** Every component, text block, node, and headline must be centered (`x = 540px` across `left: 108px; width: 864px;`), use identical horizontal/vertical padding (`padding: 24px 28px;`), equal grid columns (`flex: 1`), and balanced text baselines — zero skewed labels or uneven gaps.
2. **Background Visual Focus Discipline (`blur(8px–10px)` + `0.62–0.68` Matte Wash):**
   - Background photography must never distract from or overpower foreground graphics, nor be hidden completely beneath `95%` opaque blacks. Apply real cinema depth-of-field blur (`blur(8px)`) + balanced translucent `0.62–0.68` matte tint + subtle cutting-mat grid lines so background scenes provide unmistakable depth while foreground Helvetica typography and motion graphics stay razor-sharp in focus.
3. **Always Use Fresh Visuals & Nano Banana Heavily (Videos & Images):** Never repeat photos or hero renders used in previous reels for another client reel. Use **Nano Banana** (`image-generator`) heavily for bespoke photorealistic plates, architectural/product scale models, studio stills, and editorial props across **both reels and static IG posts/carousels**:
   - Prompt for exact background HEX matching, seamless edges, studio lighting, and **zero baked-in text, numbers, UI, logos, phone numbers, or watermarks** (strip any bottom-right sparkle via `flow_avatar_prep.py strip-image`).
   - Call **sequentially** (avoid HTTP `429` parallel bursts), cache approved plates in `assets/gen/`, and pair them with authentic product captures from `assets/product-media/`.
   - **Never leave plates static in videos:** animate with parallax, morphs, cross-dissolves, real video frames, and vector/UI overlays every `1–2s`. On active `429` cooldown, reuse cached Nano Banana plates and tell the user rather than substituting primitive boxy shapes.
4. **Open Kinetic Motion + Exact Voiceover-Visual Lock:** Favor large flowing motion graphics (`y: 448..1130px`) over dull vertical walls of boxed cards/pills, paired with tasteful low-opacity architectural scale ticks and viewfinder brackets along non-focus outer gutters. Every scene and UI beat **must depict literally what the spoken voiceover says at that exact timestamp** (e.g., show an active mobile phone screen with live streaming chat messages for WhatsApp/chatbot narration, anchor Step 01 squarely on the starting baseline of a progression path, match numeric multipliers verbatim). In GSAP SVG animations, always wrap static `transform="translate(x,y)"` on an outer `<g>` and animate inner groups so GSAP never overwrites SVG origin coordinates back to `(0,0)`.
5. **Early Product Reveal (`<= 10–15s`):** Introduce the client's core product/solution cleanly within the first `10–15 seconds` before unfolding modules and proof.

---

## 4. Audio (`VoiceStudio SAHU` + Real Foley) & Pre-Render Gate

- **Voice & Mix:** VoiceStudio **`SAHU`** (`a641ce8f`, `omnivoice`, `language: "hi"`, `speed: 1.15–1.18`), `Perspectives Long.caf` / `Investigation Long.caf` sidechain-ducked bed + genuine Apple Foley (`-14 LUFS` integrated).
- **Mandatory Approval Gate:** Produce written Script, Beat Sheet, and verified `1080×1920` Storyboard Contact Sheet for user review before VoiceStudio VO & final MP4 render.

---

## Anti-Website-Slop & Creative Storytelling Rule (Mandatory Override)
- **Never render repetitive walls of HTML cards, pills, and buttons** as a substitute for visual storytelling. Every single beat must **visually depict what the spoken voiceover is saying** using custom illustrations, physical/conceptual metaphors, archival or freshly generated photography, 3D scenes (`three-js`), spatial diagrams, or **real screenshots from `assets/product-media/`** (never fake placeholder mockups).
- **Only Common Constant = Starlight Branding:** Preserve Starlight's brand mark and integrity, while freeing every reel to vary framing, visual metaphors, graphic techniques, and narrative rhythm using the full `.agents/skills/` ecosystem and fresh web/Instagram research.

