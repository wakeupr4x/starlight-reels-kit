---
name: ui-morph-reel
description: The "one-scene UI morph" explainer Reel style learned frame by frame from six reference Reels (Nov 2026) - a vertical 9:16, 55-95 s English voiceover video with no cuts. One hero object stays in the middle of the screen and keeps morphing into the next one, such as a YouTube logo into an Instagram logo, a card into a vault, or a database into two databases. Clean, premium UI cards, isometric 3D props and app icons sit on a soft gradient. Bold sans captions build word by word at the top, and one keyword per line becomes a serif italic, a colour, or a word on a tinted pill. It has three formats: a story/news explainer (light theme), a "how X works" system walkthrough (light, with isometric props), and a "Claude, please do these N things" checklist (dark navy, an orange pixel mascot and an NN/total counter). Every video ends with a "Comment WORD" call to action. Use when the user runs /ui-morph-reel, says "like the six reels", "morph reel", "UI card reel", "Claude checklist reel", "payment gateway style" or "ransomware style", or brings a client script for this kind of tech/SaaS explainer Reel.
---

# UI morph Reel (six-reference style)

The reference images are in this skill's `references/` folder:
- `Video-*_sheet.jpg` are timestamped 2 fps contact sheets, covering the first 30 s of each reference.
- `hi_a.jpg` and `hi_b.jpg` are full-resolution stills.
- `strip_text.jpg` shows the caption build frame by frame.
- `strip_trans.jpg` shows the YouTube→Instagram morph frame by frame.
- `end26738.jpg` shows a CTA ending.

All six references were 720x1280, 30 fps and mastered to **-14 LUFS**.

| Ref | Length | Theme | Format |
|---|---|---|---|
| 3819 Instagram "Features" | 69 s | light lavender-white | news + list of niches, CTA "Comment HI" |
| 26738 YouTube Agent Skill | 54 s | light warm peach-white | product promo, CTA "Comment YOUTUBE" |
| 50644 Hospital ransomware | 68 s | light grey-white, red accent | story walkthrough with isometric props |
| 62639 Payment gateway | 95 s | light lavender, dips to navy for the "vault" | "Let's build X" system walkthrough with a persona (Sarah, $120) |
| 20691 Data safety checklist | 75 s | dark navy/indigo | "Claude! … so please:" checklist with 20 items, NN/20 counter |
| 62659 App speed checklist | 86 s | dark navy, teal/orange glows | same format with 31 items, NN/31 counter |


> **CRITICAL — Direction & Morph Grammar ONLY (Never Copy Reference Scenes):**
> The six reference videos and `references/` stills exist solely to teach **morph physics, caption timing, spacing, and visual hierarchy**. **NEVER clone, trace, or repeat the same hero objects, UI cards, or scene layouts across new videos.** Always invent **100% fresh visual metaphors, bespoke illustrations/3D props/photography, and creative multi-skill compositions** tailored uniquely to the new script.

## The core idea
**There are no cuts and no slides.** The whole Reel is one continuous stage. A single **hero object** sits in the centre (about the middle 45% of the frame, y ≈ 35-75%). When the script moves on, that object **morphs, splits, flies or opens** into the next object. For example:
- YouTube logo → Instagram logo, which then becomes a door that opens to show a video card.
- An invoice → a hospital → the network → servers → patient records → locked records.
- A card → a vault, and a database → two databases.

The viewer's eye never has to look for the new thing, because it grows out of the old one. When a change truly can't morph, the old object **blur-dissolves** (about 6-8 frames, blur up to 20 px, fade out, scale to 0.96) while the new one blur-resolves in at the same spot.

## Layout (720x1280)
- **Caption zone:** top, with the text centred around y ≈ 55-80 px on the first line. It is one or two lines, never three.
- **Stage:** y ≈ 300-950 holds the hero UI card or prop, and only one main thing is in focus at a time. Secondary labels are small chips such as "Billing PC", "Our gateway" or "Hosted".
- **Bottom ~25%** is mostly empty gradient. The checklist format puts the **mascot** at the bottom left (x ≈ 20-120, y ≈ 900-1000) and the **counter ring** at the bottom right ("02 / 20", a small circle with a progress arc).
- The safe margin is about 40 px each side.

## Captions (this is the signature)
- Use a **bold geometric sans** with tight tracking (-2 to -3%), white on dark or near-black (#151515) on light, about 30-34 px at 720 wide. Inter Display Bold, SF Pro Display Bold or the client's brand sans all work.
- **Word-by-word build, synced to the VO.** Each new word **wipes/types in left to right letter by letter** with a soft leading edge over about 3-6 frames per word (see `strip_text.jpg`). Earlier words stay put. Lines are centred, so the line re-centres smoothly as words are added.
- **Phrase change:** the old line **blurs and fades out** (about 5 frames) while the first word of the new line resolves in the same place. Sometimes the new first word appears over the ghost of the old one.
- **One keyword per line gets a treatment** (pick one per word):
  1. **Serif italic** in an accent colour, such as "*separate*", "*insane*", "*fake*", "*foothold*" or "*eleven*". Use Instrument Serif Italic, Playfair Display Italic or similar, about 8% larger. It often gets a **thin underline that draws left to right** after the word finishes.
  2. **Accent colour, still sans**, such as "Instagram" in purple, "ransomware" or "malicious software" in red, "sneaker" in blue, or "Claude" in brand orange.
  3. **Tinted pill highlight:** a rounded rectangle (radius 6) in a 25-40% accent tint **slides in behind the word from the left** as it is spoken ("banner", "credentials", "payment gateway", "API", "HTTPS").
  4. **Price/stat chip:** a red/coral filled pill with a white number ("$120").
- Red means danger, blue/purple means the product or a positive term, and serif italic means emotional or abstract words.
- Never use subtitles at the bottom, karaoke bars or full-sentence captions.

## Anti-Website-Slop Rule (Important)
- Do NOT stack generic website UI cards and buttons on every beat when the script is describing physical operations, money leaks, engineering pillars, or human pain. Translate each line into **visual metaphors, isometric 3D objects (`three-js`), kinetic diagrams, custom SVGs, or real product screenshots from `assets/product-media/`**—only using UI micro-scenes when the spoken line specifically highlights an interactive software action.

## Visual kit
- **Backgrounds:**
  - Light: a near-white gradient (#F6F5FB to #EEF0F8) with one or two very soft colour blooms behind the hero, such as lavender, peach or pink.
  - Dark: deep navy #0E1030 to #1A1B45 with a soft indigo vignette, faint dust specks, and a coloured glow behind the hero (teal, orange or violet).
  - The background never cuts. It can slowly change hue between sections.
- **UI cards:** white (or #1B1D3A on dark) cards with 14-18 px radius, soft long shadows (y 20, blur 40, 10% black), a thin 1 px border and tiny realistic content. Examples:
  - a terminal with `> Delete live data?`
  - an admin console with a "● LIVE PRODUCTION" yellow-black hazard banner
  - checkout forms, upload rows, comment boxes, a calendar, toggles, a "Pending approval / Deny / Approve" card
  - progress bars and a minutes slider (0 → 53 → 90)
  
  Use real-sounding data, such as `orders-prod`, `3,412`, `4242 4242 4242 4242` or `billing@northvale-pay.net`.
- **3D props:** glossy, slightly isometric icons and objects with soft studio lighting. Examples are a YouTube or Instagram 3D logo, a Bitcoin coin, a database stack, server towers on a white isometric base, a hospital block, a vault door, a monitor, a phone in a hand, and a mascot app tile. Keep them clay-smooth, never photoreal.
- **Crowds and grids:** to show a big number, a field of tiny coloured person icons grows outward ring by ring ("3 billion users"), then greys out except one ("you").
- **Data and flow:** curved connector lines with a travelling dot, encrypted gibberish text scrambling (`4242` → `Qe#8 A242`), a magnifier showing "unreadable", circles that pulse on a target, red rings on compromised nodes, a red highlight spreading along network lines, and a grid of squares filling up with a counter (0 → 18 → 36 → 53).
- **Cursor:** a small arrow cursor clicks buttons such as "Pay", "Run data cleanup" or "Create channel", with a ring pulse on click.
- **Mascot (checklist format):** an orange (#F26B3A) pixel-block creature. It does small idle bobs and reacts to each item: it jumps, gets devil horns at the "bad" opening, or hides behind the database.
- **Counter:** an NN / total ring that ticks with each checklist item and bumps briefly (scale 1.0 → 1.15 → 1.0).

## Motion rules
- Every move eases (cubic or expo in-out). Use springs with a little overshoot for pops: scale 0.85 → 1.04 → 1.0 over about 10 frames.
- The camera is a constant **slow push-in** of 1.00 → 1.04 per beat. On a new element it makes a gentle reframe or pan toward it. There are never hard cuts.
- **Pacing:** a new visual idea every 1.5-3 s, and each **checklist item lasts about 2.5 s** (VO line, then the card shows that fix happening, e.g. toggle on, a "Blocked - 0 records deleted" chip, or a green check).
- Highlight rings: a thin coloured circle that draws around the thing being named, then fades.
- Small sparkles or "+" stars burst when something good appears (a new format or a check).
- Depth of field: background elements stay slightly blurred and the focus element is sharp.

## Script formats (write the client's script into one of these)
1. **News/opportunity (3819, 26738):** a hook that challenges a belief ("If you think YouTube's too crowded…" / "…like buying Bitcoin in 2010") → what's new → the big number → why it matters → "your secret weapon" → 2-3 examples → money/outcome → CTA.
2. **Story walkthrough (50644):** "An attacker sends…" → step-by-step chain with one prop per step → the chaos moment → a real stat with year and company ("Change Healthcare paid $22M in 2024") → lesson → solution.
3. **Build/explain a system (62639):** "Let's build a ___." → a persona and amount (Sarah, $120) → each layer is a problem followed by "To solve this, we…" → the chain end to end → a summary line ("One click for Sarah, and a whole chain…") → an isometric stack of all layers as the closer.
4. **Claude checklist (20691, 62659):** "Claude! I don't want ___ to ___, so please:" → 20-31 imperative one-liners, each with its own mini UI demo and the counter ticking → "And most importantly…" → CTA.

## Ending/CTA
- Use the line "Comment WORD and I'll send you the ___."
- A comment box types the WORD in big red or brand bold letters, the send button gets clicked, and a gift/toolkit card or box opens with icons popping out. In 3819 it is a "Comment [HI]" pill under a "The full list" card.
- Hold about 1.5 s.
- Nothing comes after it. The video loops naturally.

## Audio
- Use a clear, close English VO at about 165-180 wpm with very few gaps. Silencedetect at -45 dB finds only 11-28 pauses per video, so **cut gaps to ≤0.25 s**.
- Add soft UI SFX on every pop, click, type, whoosh and check: light ticks, short swishes, soft chimes, and a low thud for the danger beats. Under that goes a quiet, low tech music bed. Check the client brief, because they may want to add the music themselves.
- Master to **-14 LUFS integrated**, with true peak ≤ -1 dBTP.

## Build pipeline
1. Get the script (or VO) from the user. If there is no VO, ask which voice/TTS to use. Run Whisper (whisper.cpp `whisper-cli -oj`, or openai-whisper with word timestamps) to get word timings.
2. Choose the format and theme (light or dark), plus the client's brand colours and font.
3. Write a **beat sheet**: for every caption phrase, give the time, the hero object, how it morphs from the previous one, the keyword treatment and the SFX.
4. **Make a fresh, original storyboard with one still per beat (verifying ZERO cloned layouts or recycled assets from prior reels or reference sheets) and send it for approval. Do not render before approval.**
5. Build it in Remotion, HyperFrames, or any code-based video tool you have. Make one continuous composition with persistent elements whose props tween, never separate scenes. Captions come from the word timings.
6. Render at 1080x1920, 30 fps (the references are 720 wide, so use 1.5x every px value above).
7. **Two reviewer agents check it frame by frame.** They look for:
   - caption sync to the VO within 2 frames
   - no three-line captions
   - no hard cuts or empty frames
   - every morph continuous
   - text and UI inside the safe margins
   - no typos in the UI data
   - -14 LUFS
   
   Fix what they find, then send.

## Don'ts
- Don't use cuts, stock footage, photos of people, or AI-generated video.
- Don't put more than one focus object on screen at a time.
- Don't use big text on the stage. The only text there is the tiny realistic UI text and chips.
- Don't use emoji, cartoon faces (except the mascot in the checklist format), or neon overload.
- Don't treat more than one keyword per line.
