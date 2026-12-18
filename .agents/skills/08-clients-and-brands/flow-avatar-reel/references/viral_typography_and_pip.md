# Viral Stacked Hook Typography, Oversized Corner PiP & Flow Credit Optimizer

> Core visual & production specification for **`flow-avatar-reel`**.

---

## 1. Instagram / TikTok 3-Tier Stacked Viral Hook Typography

Replace plain uniform rectangle subtitle boxes with **3-tier asymmetric kinetic lockups** anchored either in the clean upper-headroom band (`y: 120–360px` during full-screen speaker beats) or cleanly across open upper canvas during POV/demo beats:

```
   [Tier 1 — Kicker]      36–40px · Weight 800 · Crisp #FFFFFF · tight lead-in
   [Tier 2 — HERO WORD]   92–114px · Weight 900 · Electric Accent (#D9FF3F / #34D399 / #38BDF8) · -0.04em tracking · neon soft shadow
   [Tier 3 — Sub-Punch]   46–54px · Weight 800 · Right-staggered #FFFFFF + Inline Glowing Vector Icon
```

### Alignment & Readability Rules (Non-Negotiable)
1. **No opaque box behind normal words:** Use pure high-contrast drop shadows (`0 4px 18px rgba(0,0,0,0.72), 0 0 28px rgba(0,0,0,0.45)`) instead of bulky dark pill bars, letting the real studio office / product UI breathe through. *(When sitting over bright skies/walls, add a subtle feathered top vignette `rgba(10,13,20,0.52 -> transparent)` so contrast stays >= `7:1` WCAG AAA.)*
2. **Staggered Line Entry (`0.06s` beat offsets):**
   - `Kicker` slides/pops first (`0.00s`)
   - `HERO WORD` snaps with elastic punch (`scale: 0.84 -> 1.03 -> 1.0`, `0.05s`)
   - `Inline Vector Icon + Sub-Punch` glides diagonally from right (`0.10s`)
3. **Inline Vector Icon Pairings:** Put a crisp stroke/glow SVG icon directly beside Tier 3 matching the spoken action (paper plane for outreach/WhatsApp, red stopwatch for missed leads, 3D cube for walkthrough tour, shield lock for governance, mail envelope for email-only CTA).
4. **Max `1–2` Product Name Mentions Rule:** Never repeat the product name in every scene (`"Propel... Propel... Propel"` hurts watch time and feels robotic). Name the product cleanly **once** (reveal or CTA) and use crisp natural Hinglish/English terms everywhere else (`AI agent`, `smart link`, `system`, `instant reply`).

---

## 2. Enlarged Live Lip-Synced Corner PiP (`308×410px`)

When switching from full-screen Hook (`0–8s`) into visual product/screen/workflow graphics (`8–28s`), keep the real lip-synced presenter alive in a prominent bottom-right corner cam (`308×410px`, `~1.7x` area over tiny `236px` PiPs):

```css
.pip-shell {
  position: absolute;
  right: 28px;
  bottom: 50px;
  width: 308px;
  height: 410px;
  border-radius: 30px;
  overflow: hidden;
  border: 3px solid rgba(255, 255, 255, 0.90);
  box-shadow: 0 24px 56px rgba(0, 0, 0, 0.52);
  background: #14171F;
  z-index: 42;
}
```

- **PiP Safe-Zone Rule:** Keep main interactive buttons, chart badges, and cursor click targets above `y <= 1410px` OR left of `x <= 720px` whenever `.pip-shell` is active so the larger presenter never covers a UI button or caption!
- **Pre-Crop High-Res:** Slice `v2_pip.mp4` (`640×854` square pixels via `crop=iw*0.667:ih*0.50:iw*0.166:ih*0.10,scale=640:854`) from the Flow Extend clip so the enlarged `308×410px` widget renders with >`2x` pixel density.

---

## 3. Hybrid Token & Credit Optimization Blueprint (`Omni 1.2 Flash` Face-Only + `Veo 3.1 Lite` B-Roll)

1. **Zero Avatar Re-Generation (`0` credits):** Pick directly from `assets/avatars/avatar_01_front_executive.jpg`, `avatar_02_3q_navy_studio.jpg`, or `avatar_03_3q_slate_founder.jpg` (watermark-free, exact multi-angle likeness).
2. **Pre-Flight Before Opening Flow (`0` credits):**
   - Lock exact Hinglish/English script (`~68–80` words for `34–38s`, **max 1–2 product-name mentions**, **zero phone numbers**).
   - Run `python3 scripts/tribev2_precheck.py --text script.txt` first! Only open Google Flow after TRIBE v2 passes `GO`.
3. **Hybrid Model Allocation (Never Waste `Omni` on No-Face Shots):**
   - **`Omni 1.2 Flash` (`24 cr / 8s`) -> Face-Visible Scenes ONLY:** Call A (`Frames 1080p` `0–8s` Hook), Call B (`Extend +16s` `8–24s` enlarged PiP keeping identical voice & lip-sync), and Call C (`Frames 1080p` `8s` Outro).
   - **`0 cr` Hyperframes Canvas OR `Veo 3.1 Lite` (`10 cr`) -> Non-Face Scenes:** Render full-screen screens, cursor clicks, embedded 3D property tours, and SVG security/merge graphics directly in Hyperframes (`0` credits). Only if an additional AI-generated no-face B-roll shot is needed, use **`Veo 3.1 Lite`** (muted visual track) beneath `Omni 1.2 Flash`'s single continuous voice track so the speaker's voice never changes!
4. **1-Command Post-Processing:** Run `scripts/flow_avatar_prep.py` to strip Gemini sparkles (`clean-video`), slice `1.0x` tracks, run 1 cached `gemini-transcribe-1` pass, and output `-14.0 LUFS` `master.wav`. **Zero `playbackRate` slow-down hacks (`1.0x` strict).**
