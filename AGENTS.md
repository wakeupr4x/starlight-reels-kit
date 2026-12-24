# Starlight AI Reels Kit — Master Agent Rules & Workflow

> **⛔ STOP — MANDATORY BLOCKING GATE BEFORE MAKING ANY VIDEO:**
> Every selectable Starlight video template lives inside **`.agents/skills/08-clients-and-brands/`** (indexed in **`08-clients-and-brands/_INDEX.md`**).
> Whenever a user asks to make a reel (or says *"Make a reel using idea X"*), you are **FORBIDDEN** from auto-picking a template or writing video code until you:
> 1. Read **`.agents/skills/08-clients-and-brands/_INDEX.md`** and inspect ALL template folders inside **`08-clients-and-brands/`**.
> 2. Ask the user clarifying questions (via `ask_question` or numbered choices) requiring them to select:
>    - **Template from `.agents/skills/08-clients-and-brands/`** (`flow-avatar-reel`, `editorial-comic-host`, `dialogue-duo-stage`, `paper-figma-editorial`, `pixel-flip-tech-breakdown`, `voxel-step-switcher`, `voxel-diorama-split`, `starlight-white-ui-morph`, `starlight-doc-style`, `starlight-hybrid-visual`, or cross-category `Real Product Showcase` / `3D Spatial` / `Editorial Magazine`)
>    - **Language & Accent** (`Hinglish` / `Indian English` / `Hindi`)
>    - **Voiceover Engine & Music/SFX** (`VoiceStudio` vs `Google AI Studio GEMINI_API_KEY`, music mood & SFX)
>    - **Graphics & Demonstration Style** (metaphors / 3D / character acting / real screenshots from `assets/product-media/`)
>    - **Hook, Pillars & Target Duration** (`30–40s`, `50–65s`, `75–90s`; `Data Security` / `Data Integrity` / `Default Dashboards`)
> 3. **WAIT for the user's answer** before drafting scripts, VO, or code!

---

## Core Non-Negotiable Principles

1. **Starlight Branding Is the ONLY Cross-Video Constant:** Render clean Starlight branding (`assets/images/logo-mark.png`, and in host/editorial styles a visible rotating watermark at `0.16–0.22` opacity), while keeping each template inside `.agents/skills/08-clients-and-brands/` faithful to its own visual world.
2. **NO PHONE NUMBERS IN ANY VIDEO (EMAIL ONLY):** Never put any phone number, mobile digits, `+91`, or `tel:` link in any script, VO, caption, mockup, or CTA. **Only email (`hello.it@starlight-india.com`)** (plus `starlight-india.com` web CTA when requested) is permitted.
3. **Feature-Synced Screens, Interactive Tabs & Pure Motion Graphics (No All-Card Slop, No Layout Cloning, No Slide Numbers):**
   - **Cards/UI containers are strictly limited (`<= 2–3` scenes max):** NEVER wrap every scene of a reel in bordered white boxes/cards. All narrative, problem, metaphor, security, and stat scenes MUST use **open-canvas motion graphics directly on the bare backdrop** (sculptural SVGs, animated soundwaves, mechanical conveyor/funnel paths, glowing fiber conduits, circular radial gauges/lock irises, kinetic typography wakes, real media photos/videos — ZERO rectangular wrapper cards around diagrams!).
   - **Real Screens & Switching Tabs:** When showing product UI or software workflows, depict an **actual interactive browser/mobile screen window featuring visible switching TABS, animated cursor clicks, and real media/content updating inside the screen** (never static placeholder boxes).
   - **Zero Layout Replication Across Products:** Matching a reference reel's *aesthetic theme* (e.g., Light Paper Editorial) means sharing ONLY palette, typography, and Starlight BG watermark tokens — NEVER copying component layouts or scene compositions from a previous product video.
   - **No Slide Numbers / No Cartoon SFX / Continuous Motion:** NEVER put slide/pillar numbers (`01`, `Pillar 2`, `Step 1`), NEVER leave frames static for multi-second holds, NEVER drop random disconnected shapes, and NEVER use cartoon SFX.
4. **Google Flow Avatar Credit-Cap Rule (`MAX 2` Clips = `~48 cr` Max):** NEVER generate Google Flow avatar video for every scene of a reel (`4–6` clips = `120–180+` cr is BANNED!). Show the talking lip-synced avatar **ONLY in key moments** (`Hook` `8s` + optional `Outro CTA` `8s`, `x1` output only, `Omni 1.2 Flash` `720p` = `24` cr each). ALL middle feature/graphic scenes MUST use **`0`-credit rich visual motion graphics + voice-only VO** (VoiceStudio local voice-clone from Hook when running, or Gemini TTS `0` Flow cr). Require explicit user approval before spending **`> 60` Flow credits** on any reel.
5. **Nano Banana-Heavy Visual Generation (Videos & Images):** Heavily use **Nano Banana** (`image-generator` / Gemini image generation) as the **primary visual craft engine** for BOTH videos (`9:16` reels) and static graphics (IG posts, carousels, posters, thumbnails):
   - **Bespoke Plates Over Primitive Shapes:** Generate detailed photorealistic scenes, tactile studio scale models, architectural cutaways, physical metaphors, and editorial props instead of crude flat SVGs, boxed CSS layouts, or primitive `BoxGeometry` 3D shapes. Pair Nano Banana plates with authentic product screenshots/walkthroughs from `assets/product-media/`.
   - **Match Canvas & Prompt Cleanly:** Always match the template's exact backdrop color/lighting with seamless edges and **ZERO baked-in text, numbers, UI, logos, phone numbers, or watermarks** (run `flow_avatar_prep.py strip-image` if any corner sparkle appears). Keep prompts specific on materials, lens/DoF, and studio lighting.
   - **Animate Heavily in Videos (Never Static):** For reels, generate multiple Nano Banana hero plates/states per video and animate them continuously (layered parallax, morphs, cross-dissolves, brass loupes, real video frames, cursor/tab UI overlays, kinetic typography) so motion evolves every `1–2s`.
   - **Composite Text Crisp in Images:** For IG posts/carousels, generate clean visual plates in Nano Banana and composite razor-sharp typography, Starlight branding, verified real data, and email-only CTA (`hello.it@starlight-india.com` | `starlight-india.com`) via 2× supersampled HTML/Playwright + Lanczos downscale.
   - **Sequential Generation, Caching & Quota Fallback:** Call Nano Banana **sequentially** (avoid parallel bursts causing HTTP `429`), cache approved plates under `assets/gen/`, and never regenerate approved plates. If Nano Banana hits an active `429` cooldown, reuse the best cached Nano Banana plate for that project and explicitly inform the user instead of shipping low-detail primitive shapes.
6. **TRIBE v2 Pre-Production & Pre-Publish Gate (`facebookresearch/tribev2.git`):** Before full VO synthesis/rendering (on `script.txt`) and before final delivery (on `<slug>.mp4`), run **`.agents/skills/06-media-and-analysis/tribev2-brain-eval/SKILL.md`** (`python3 scripts/tribev2_precheck.py --text ...` / `--video ...`) to validate no-phone/email compliance and predict cortical engagement / weak drop-off windows so we confirm whether the script or video will perform before proceeding.
7. **Explore & Connect the Whole Repo Ecosystem (50 Skills):** Use `.agents/skills/08-clients-and-brands/` for the chosen template style, paired seamlessly with `01-video-production/`, `03-motion-and-code/`, `04-2d-3d-and-vfx/`, `05-audio-and-voice/`, `06-media-and-analysis/`, and `07-strategy-and-ideation/`.
8. **Living Knowledge (No Closed Limits):** Combine `knowledge/` (`company/starlight-profile.md`, `company/engineering-pillars.md`, `products/*.md`), `assets/product-media/`, live **`https://starlight-india.com/`**, and web/IG browsing (`search_web`, `starlight-viral-research`).

---

## Workflow Steps

- **Step 0 (Setup Check):** Verify `python`, `node`, `ffmpeg`, `Pillow`, `edge-tts`, `npx -y hyperframes`, `assets/fonts/`, `assets/product-media/`, and confirm **Option A: VoiceStudio** (`http://localhost:3900`) or **Option B: Google AI Studio `GEMINI_API_KEY`**.
- **Step 1 (Research & Ideation):** Check `knowledge/used-ideas.md`, `knowledge/`, `assets/product-media/`, `https://starlight-india.com/`, and run live Instagram/web research (`starlight-viral-research`) -> pitch 3–5 fresh ideas + recommended templates from `08-clients-and-brands/`.
- **Step 2 (Intake Gate -> Storyboard -> Render):**
  1. Run the **Mandatory Blocking Intake Gate** above (`08-clients-and-brands/_INDEX.md` template choice + clarifying questions).
  2. Log selected idea in `knowledge/used-ideas.md`.
  3. **Gate 1 — TRIBE v2 Script Check (`06-media-and-analysis/tribev2-brain-eval`):** Run `python3 scripts/tribev2_precheck.py --text script.txt` to enforce the no-phone / email-only rule and evaluate predicted script cortical engagement (`0–3s` hook + drop-off risk) before proceeding to VO/render.
  4. Build **VO-to-Visual Beat Sheet** + fresh storyboard contact sheet depicting every spoken line.
  5. Render at `1080×1920`, `30 fps`, check `npx -y hyperframes check . --safe-zone reels`, master audio to `-14 LUFS`, and run **Gate 2 — TRIBE v2 Video Check** (`python3 scripts/tribev2_precheck.py --video output/<slug>.mp4`) + inspect frames/audio before delivery.
