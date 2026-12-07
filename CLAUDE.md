# Starlight AI Reels Kit (Claude Code / Multi-IDE Entry)

Read **`AGENTS.md`** and **`.agents/skills/08-clients-and-brands/_INDEX.md`** FIRST.

Mandatory rules:
1. **ALL Selectable Video Templates Live in `.agents/skills/08-clients-and-brands/`:** Always read `.agents/skills/08-clients-and-brands/_INDEX.md`, list EVERY template folder inside `08-clients-and-brands/`, and **ASK the user to choose one (plus language, VO engine `VoiceStudio` vs `GEMINI_API_KEY`, music/SFX, graphics/real screenshots in `assets/product-media/`, hook, and duration)** BEFORE creating scripts or visuals.
2. **NO PHONE NUMBERS — EMAIL ONLY:** Never put any phone number or mobile digits inside any video script, voiceover, caption, or CTA; only include email (`hello.it@starlight-india.com`) and/or website (`starlight-india.com`).
3. **TRIBE v2 Pre-Check Gate (`06-media-and-analysis/tribev2-brain-eval`):** Always evaluate draft scripts (`scripts/tribev2_precheck.py --text`) and rendered MP4s (`--video`) via [`facebookresearch/tribev2`](https://github.com/facebookresearch/tribev2.git) before proceeding.
4. **Feature-Synced V1/V5 Motion Graphics (Zero Slide Numbers, No Random Shapes, No Cartoon SFX):** Visually depict every spoken voiceover feature cleanly using **V1 bold editorial cards** or **V5 sleek SaaS cards** with continuous animated diagrams, talking Pixar character rigs (`VO_ENV`), or real captures in `assets/product-media/`. Never render slide/pillar numbering behind graphics, generic disconnected 3D shapes, bare empty flowcharts, or cartoon SFX.
3. **Only Common Constant = Starlight Branding:** Keep every style in `08-clients-and-brands/` strictly isolated.
4. **Living Knowledge:** Always check `knowledge/company/starlight-profile.md`, `knowledge/company/engineering-pillars.md`, `knowledge/products/`, `assets/product-media/`, and live **`https://starlight-india.com/`**.
