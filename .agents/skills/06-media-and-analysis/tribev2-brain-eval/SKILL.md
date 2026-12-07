---
name: tribev2-brain-eval
description: Zero-install + optional-model Pre-Production Script & Pre-Publish Video Virality Evaluator inspired by Meta FAIR TRIBE v2 (https://github.com/facebookresearch/tribev2.git). Evaluates draft scripts (.txt), voiceovers (.wav), and rendered videos (.mp4) across TRIBE v2's multimodal cortical engagement dimensions (Hook Spike, Auditory/Speech Cadence, Visual Motion Novelty, Semantic/Narrative Flow, Executive Salience) + Starlight's no-phone / email-only guardrail to predict virality potential BEFORE proceeding to render or publish.
---

# TRIBE v2 Neural Virality & Performance Gate (`06-media-and-analysis/tribev2-brain-eval`)

**Upstream Reference:** [`facebookresearch/tribev2`](https://github.com/facebookresearch/tribev2.git)
**Works Two Ways:**
1. **Zero-Install Agent Analysis (Default on any device — no 15 GB weights required):** The AI agent directly evaluates your script (`.txt`), audio/transcript, or video contact sheet (`.mp4` via `ffmpeg`) using TRIBE v2's multimodal cortical framework below to output a **Virality Potential Score (`0–100`)**, **Drop-Off Risk Windows**, and **Actionable Fixes** before proceeding.
2. **Optional Hardware `TribeModel` Mode (`scripts/tribev2_precheck.py`):** If Python `3.11+`, `HF_TOKEN`, and `~18 GB` disk/GPU (or Colab) are available, runs actual `TribeModel.from_pretrained("facebook/tribev2")` predictions on `fsaverage5` (`20,484` vertices).

---

## 1. Mandatory Pre-Check Gate (Run Before Proceeding)

1. **Contact Guardrail (Hard Fail):** Scan script, captions, and CTAs for any phone number (`+91`, 10-digit mobile, `tel:`). **ZERO phone numbers allowed — email only (`hello.it@starlight-india.com`)** (+ `starlight-india.com` if web CTA is shown).
2. **Gate 1 (Before VO / Render):** Evaluate `script.txt` + beat sheet. If Virality Score `< 75/100` or `0–3s` Hook `< 15/20`, **revise the script first** before generating VO or rendering frames.
3. **Gate 2 (Before Final Publish):** Evaluate rendered `output/<slug>.mp4` (inspecting `6×4` contact sheet + audio pacing) to confirm visual novelty every `1–2s` and zero dead/static segments.

---

## 2. TRIBE v2 Multimodal Cortical Virality Rubric (`100 pts`)

TRIBE v2 models how human cortex responds to **Language (LLaMA 3.2)**, **Vision/Motion (V-JEPA2 + DINOv2)**, and **Audio/Speech (Wav2Vec-BERT)** over time (`1 TR = 1s`, `5s` hemodynamic lag). Score every script or video honestly across these 5 dimensions:

| Dimension | Cortical System | Weight | What Drives High Activation (High Virality) | What Causes Cortical Drop-Off (Low Virality) |
| :--- | :--- | :---: | :--- | :--- |
| **1. `0–3s` Hook Spike** | Salience & Early Attention | **20** | Immediate pattern-interrupt, specific relatable pain or bold contrarian claim in first `1–2` sentences + instant visual motion in `0.0–1.5s`. | Slow throat-clearing intros (*"Today we will talk about..."*), static title cards, generic greetings. |
| **2. Visual Motion & Novelty** | Visual / Ventral & Dorsal Stream (`V-JEPA2`/`DINOv2`) | **25** | Continuous motion **every second** (camera drift, data packets, polarity wipes, talking host expressions, concrete UI/diagrams matching VO). | Static `4–8s` holds, repetitive identical card walls, generic disconnected 3D shapes, text-heavy slides. |
| **3. Auditory & Speech Cadence** | Superior Temporal / Auditory (`Wav2Vec-BERT`) | **20** | Crisp conversational pacing (`~2.2–2.6 words/s`), short punchy sentences, clean micro-pauses (`0.25–0.4s`), pro non-cartoon SFX accents (`-14 LUFS`). | Monotone long run-on sentences, dead silence `> 1.5s`, jarring/cartoonish boing SFX. |
| **4. Semantic & Narrative Continuity** | Language & DMN (`LLaMA 3.2`) | **20** | Tight causal chain (`Pain -> Mechanism -> Proof -> Handoff -> CTA`), concrete real-world examples, zero jargon bloat, early product reveal (`<= 15s`). | Disjointed bullet lists, abstract buzzwords without concrete proof, late product reveal (`> 25s`). |
| **5. Executive Payoff & Shareability** | Prefrontal Valuation | **15** | Clear memorable takeaway, credible specific benefit (no fake metrics), clean high-contrast CTA (`hello.it@starlight-india.com` / `starlight-india.com`). | Weak fade-out ending, cluttered multi-link CTA, unverified hype claims. |

---

## 3. Virality Verdict & Output Format

Always output a concise, honest verdict **before** proceeding to render or publish:

- **`85–100` (`HIGH VIRALITY POTENTIAL — GO`):** Strong `0–3s` hook, sustained sensory novelty, tight narrative arc. Proceed immediately.
- **`70–84` (`MODERATE — POLISH WEAK WINDOWS`):** Fix the specific flagged timestamps/lines (`0–3s` hook, mid-reel `15–25s` sag, or static visual beat) before proceeding.
- **`< 70` (`LOW — REWRITE BEFORE RENDERING`):** Do not waste TTS or render time. Rewrite the hook/structure and re-score.

### Standard Report Template
```markdown
### TRIBE v2 Virality Pre-Check
- **Target:** `<script.txt | reel.mp4>`
- **Mode:** `Zero-Install Cortical Rubric` *(or `Live TribeModel fsaverage5`)*
- **Contact Guardrail:** `PASS (No phone numbers; email-only)`
- **Scores:** Hook `__/20` · Visual Motion `__/25` · Audio/Cadence `__/20` · Narrative `__/20` · Payoff `__/15` → **Total: `__/100`**
- **Weak / Drop-Off Windows:** `<exact lines or timestamps, or None>`
- **Verdict:** `<GO | POLISH | REWRITE>` + top 2 concrete improvements
```
