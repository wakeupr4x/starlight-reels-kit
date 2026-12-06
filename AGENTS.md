# Starlight AI Reels Kit — Master Agent Rules & Workflow

> **⛔ STOP — MANDATORY BLOCKING GATE BEFORE MAKING ANY VIDEO:**
> Every selectable Starlight video template lives inside **`.agents/skills/08-clients-and-brands/`** (indexed in **`08-clients-and-brands/_INDEX.md`**).
> Whenever a user asks to make a reel (or says *"Make a reel using idea X"*), you are **FORBIDDEN** from auto-picking a template or writing video code until you:
> 1. Read **`.agents/skills/08-clients-and-brands/_INDEX.md`** and inspect ALL template folders inside **`08-clients-and-brands/`**.
> 2. Ask the user clarifying questions (via `ask_question` or numbered choices) requiring them to select:
>    - **Template from `.agents/skills/08-clients-and-brands/`** (`editorial-comic-host`, `dialogue-duo-stage`, `paper-figma-editorial`, `pixel-flip-tech-breakdown`, `voxel-step-switcher`, `voxel-diorama-split`, `starlight-white-ui-morph`, `starlight-doc-style`, `starlight-hybrid-visual`, or cross-category `Real Product Showcase` / `3D Spatial` / `Editorial Magazine`)
>    - **Language & Accent** (`Hinglish` / `Indian English` / `Hindi`)
>    - **Voiceover Engine & Music/SFX** (`VoiceStudio` vs `Google AI Studio GEMINI_API_KEY`, music mood & SFX)
>    - **Graphics & Demonstration Style** (metaphors / 3D / character acting / real screenshots from `assets/product-media/`)
>    - **Hook, Pillars & Target Duration** (`30–40s`, `50–65s`, `75–90s`; `Data Security` / `Data Integrity` / `Default Dashboards`)
> 3. **WAIT for the user's answer** before drafting scripts, VO, or code!

---

## Core Non-Negotiable Principles

1. **Starlight Branding Is the ONLY Cross-Video Constant:** Render clean Starlight branding (`assets/images/logo-mark.png`, and in host/editorial styles a visible rotating watermark at `0.16–0.22` opacity), while keeping each template inside `.agents/skills/08-clients-and-brands/` faithful to its own visual world.
2. **Feature-Synced Cards + Kinetic Motion Graphics (No Slide Numbers, No Random Shapes, No Cartoon SFX):** NEVER put slide/pillar numbers behind graphics, NEVER leave frames static for multi-second holds, NEVER drop disconnected random 3D primitives or bare empty flowcharts, and NEVER use cartoon/comical SFX. Always depict what the voiceover explains using well-crafted **V1 bold editorial cards** and/or **V5 sleek SaaS cards** with continuous animated diagrams, realistic talking character rigs, or real captures in `assets/product-media/`.
3. **Explore & Connect the Whole Repo Ecosystem (50 Skills):** Use `.agents/skills/08-clients-and-brands/` for the chosen template style, paired seamlessly with `01-video-production/`, `03-motion-and-code/`, `04-2d-3d-and-vfx/`, `05-audio-and-voice/`, `06-media-and-analysis/`, and `07-strategy-and-ideation/`.
4. **Living Knowledge (No Closed Limits):** Combine `knowledge/` (`company/starlight-profile.md`, `company/engineering-pillars.md`, `products/*.md`), `assets/product-media/`, live **`https://starlight-india.com/`**, and web/IG browsing (`search_web`, `starlight-viral-research`).

---

## Workflow Steps

- **Step 0 (Setup Check):** Verify `python`, `node`, `ffmpeg`, `Pillow`, `edge-tts`, `npx -y hyperframes`, `assets/fonts/`, `assets/product-media/`, and confirm **Option A: VoiceStudio** (`http://localhost:3900`) or **Option B: Google AI Studio `GEMINI_API_KEY`**.
- **Step 1 (Research & Ideation):** Check `knowledge/used-ideas.md`, `knowledge/`, `assets/product-media/`, `https://starlight-india.com/`, and run live Instagram/web research (`starlight-viral-research`) -> pitch 3–5 fresh ideas + recommended templates from `08-clients-and-brands/`.
- **Step 2 (Intake Gate -> Storyboard -> Render):**
  1. Run the **Mandatory Blocking Intake Gate** above (`08-clients-and-brands/_INDEX.md` template choice + clarifying questions).
  2. Log selected idea in `knowledge/used-ideas.md`.
  3. Build **VO-to-Visual Beat Sheet** + fresh storyboard contact sheet depicting every spoken line (zero website-card slop).
  4. Render at `1080×1920`, `30 fps`, check `npx -y hyperframes check . --safe-zone reels`, master audio to `-14 LUFS`, and inspect frames + audio before delivery.
