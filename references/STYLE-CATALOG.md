# Starlight Expandable Video Style Catalog (Non-Clashing Formats)

> **Golden Brand Rule:** The **ONLY** constant required across Starlight reels is **Starlight branding** (`assets/images/logo-mark.png` / Starlight attribution). Every style format below has its own **independent visual grammar, typography, color world, camera physics, and storytelling structure**. **NEVER blend styles accidentally or default to one template.**

---

## Selectable Style Formats (Ask User Before Producing)

| ID | Style Format | Skill File(s) | Visual Identity & When to Pick | Isolation / Anti-Slop Rule |
| :--- | :--- | :--- | :--- | :--- |
| **`white-kinetic-morph`** | **White Studio Kinetic Metaphor Morph** | `.agents/skills/08-clients-and-brands/starlight-white-ui-morph/SKILL.md` + `three-js` + `motion-graphics` + `gsap-animation` | Clean dot-matrix studio (`Helvetica Neue` + Starlight spectrum). Storytelling via physical/conceptual 3D & SVG metaphors morphing continuously on each VO beat. | **ZERO website-card/button slop.** Max 1 real product UI beat only if script demos software; all other beats use illustrated/3D metaphors matching VO. |
| **`character-explainer`** | **Character / Host Explainer Format** | `.agents/skills/02-short-form-reels/character-explainer-reel/SKILL.md` | Dedicated animated/illustrated/video host explaining directly to camera with synced pop-up visual callouts, props, and kinetic captions. | **STRICT ISOLATION:** Never mix this format's character rig/stage rules into non-character reels or vice-versa. |
| **`editorial-magazine`** | **Editorial Magazine & Kinetic Ink** | `.agents/skills/02-short-form-reels/editorial-motion-reels/SKILL.md` + `image-fetcher` | Warm editorial paper, bold sans + italic serif pairing, marker highlighter sweeps, photo cutouts, sharp typographic rhythm. | **Not** locked to Starlight dot-matrix HUD or Helvetica-only; leans into editorial journalism craft. |
| **`tactile-documentary`** | **Tactile Archival & Investigation Documentary** | `.agents/skills/08-clients-and-brands/starlight-doc-style/SKILL.md` + `starlight-hybrid-visual/SKILL.md` | Dark obsidian/amber matte depth (`8px` DoF), archival photos, CAD schematics, Didone accents, `8–12 fps` posterized tactile props, real recorded Foley. | **Zero clean SaaS website cards.** Uses physical artifacts (stamps, receipts, chalk, blueprints, mechanical dials). |
| **`3d-spatial-showreel`** | **3D Spatial & Volumetric Motion** | `.agents/skills/04-2d-3d-and-vfx/three-js/SKILL.md` + `react-three-rapier` + `react-postprocessing` + `01-video-production/motion-studio` | WebGL 3D camera flythroughs, physics collisions, exploded system layers, lighting & depth shaders. | Pure 3D scene choreography driven by VO narrative—no flat HTML div stacks. |
| **`real-product-showcase`** | **Real Product Media & Live Proof Walkthrough** | `.agents/skills/01-video-production/video-shotcraft/SKILL.md` + `argo-guide` + `assets/product-media/` | Built around **authentic product screenshots, dashboards, and photos from `assets/product-media/`** with smooth camera zooms, cursor highlights, and real chat/workflow proof. | **NEVER invent fake placeholder UI cards** when real product screenshots exist in `assets/product-media/`. |
| **`web-trend-bespoke`** | **Fresh Web / IG Trend-Inspired Format** | `starlight-viral-research` + `reanimate` + `video-watch` + `video-director` | Browse live Instagram/design trends on the web, analyze a fresh outlier reference with `video-watch` / `reanimate`, and invent a bespoke style on the spot. | Keeps every reel culturally current instead of trapped inside static repo examples. |

---

## Expanding With User Reference Videos (Zero Clash Protocol)
Whenever a team member drops a new reference video for a new look:
1. Analyze its framing, pacing, character/object mechanics, color system, caption motion, and audio cadence via **`.agents/skills/06-media-and-analysis/video-watch/SKILL.md`** and **`.agents/skills/03-motion-and-code/reanimate/SKILL.md`**.
2. Save a **dedicated standalone `SKILL.md`** under `.agents/skills/02-short-form-reels/<style-slug>/SKILL.md` (with its own explicit `Isolation` section so it never overrides existing templates).
3. Register it in **`references/STYLE-CATALOG.md`**, **`.agents/skills/CATALOG.json`**, **`.agents/skills/ROUTING.md`**, and **`knowledge/categories.json`**, and save an optional contact sheet under `references/contact-sheets/`.
