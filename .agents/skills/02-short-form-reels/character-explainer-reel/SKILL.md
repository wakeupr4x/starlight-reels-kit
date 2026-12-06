---
name: character-explainer-reel
description: Dedicated standalone format for Character / Host Explainer vertical 9:16 reels where an illustrated, 3D, or presenter character speaks and explains concepts directly to the audience while dynamic scene props and visual metaphors reinforce every line of narration. STRICTLY ISOLATED from non-character UI/documentary styles. Use ONLY when the user selects the Character Explainer style format.
---

# Character Explainer Reel Format (`character-explainer-reel`)

**Isolation Rule (CRITICAL):** This is an **independent, standalone visual format**.
- **NEVER** bleed character rigs, mascot poses, or speech-stage rules into UI-Morph, Documentary, or Editorial styles.
- **NEVER** force UI-Morph website cards, Step-01 staircases, or fixed documentary mats into a Character Explainer reel.
- The **ONLY shared constant** with other Starlight styles is clean **Starlight branding** (`assets/images/logo-mark.png` + non-intrusive brand mark within IG Reels safe zones).

---

## 1. Core Concept & Visual Ownership
In a Character Explainer reel, **the explaining character IS the anchor of attention and storytelling**:
1. **Expressive Explaining Host (40–55% Stage Presence):**
   - Lip-sync / cadence-reactive states (explaining, pointing, confused/frustrated on problem beats, aha/confident on solution beats, gesturing toward side props).
   - Smooth idle breathing, blinks, and micro head/hand motion tied directly to voiceover energy (`librosa-audio-sync` / timing cues).
2. **VO-Synced Visual Storytelling Props (Zero Random Decoration):**
   - Every object the character points to or spawns beside/behind them MUST literally illustrate **what the voiceover is saying right then** (e.g., overflowing paper stack, locked security vault, live ledger book, real product screenshot frame from `assets/product-media/`, architectural blueprint, revenue needle).
   - Never fill the screen with generic rounded HTML website boxes or button lists.
3. **Bespoke Backdrop & Lighting Per Script:**
   - Choose backdrop mood freshly per story (warm studio gradient, stylized office/field scene, abstract spatial depth, or clean tinted canvas)—never locked to one mandatory template color.

---

## 2. Safe Zones, Typography & Captions
- Keep character face, gestures, spawned props, and captions inside **`references/ig-reels-9x16-safe-zone-guide.png`** (`>= 220px` top, `>= 35px` sides, `>= 450px` bottom clear, `100px` bottom-right exclusion).
- Use bold, clean, high-contrast typography matching the chosen character world (1–2 lines max, word-synced to VO, never overlapping the character's eyes or mouth).
- Place minimal Starlight mark cleanly inside the top safe band without distracting from the character.

---

## 3. Calibration Slot for User Reference Videos
> **Team Extension Note:** Whenever you share/upload a specific Character Explainer reference video, inspect it frame-by-frame with `06-media-and-analysis/video-watch` and `03-motion-and-code/reanimate`, then fill/refine:
> - Exact character art style (2D vector rig / 3D clay avatar / cutout presenter / illustrated sprite sheets)
> - Shot transitions (waist-up anchor vs. over-the-shoulder cutaway vs. prop zoom-in)
> - Prop entry physics, caption animation curve, and SFX cadence
> without merging any of these rules into non-character skills.

---

## 4. Production Checklist
1. Confirm via Creative Intake: character art style, voiceover engine (`VoiceStudio` / `GEMINI_API_KEY`), language, backdrop mood, and real product screenshots (if referencing `assets/product-media/`).
2. Write beat-by-beat script with explicit `[CHARACTER EXPRESSION/GESTURE]` + `[SPAWNED VISUAL METAPHOR]` per spoken sentence.
3. Verify storyboard frames via `read_file`, check `npx -y hyperframes check . --safe-zone reels`, mix audio to `-14 LUFS`, and inspect final render before delivery.
