---
name: tribev2-brain-eval
description: Mandatory pre-production script & pre-publish video performance evaluation skill powered by Meta FAIR TRIBE v2 (https://github.com/facebookresearch/tribev2.git). Runs neural cortical fMRI engagement screening (plus Starlight no-phone / email-only contact guardrail) on draft scripts (.txt), voiceovers (.wav), and rendered videos (.mp4) BEFORE proceeding to full video generation or final publish.
---

# TRIBE v2 Script & Video Performance Gate (`06-media-and-analysis/tribev2-brain-eval`)

**Upstream Repo Integrated:** [`facebookresearch/tribev2`](https://github.com/facebookresearch/tribev2.git) ([HuggingFace Weights](https://huggingface.co/facebook/tribev2))
**Core Wrapper Script:** `scripts/tribev2_precheck.py`
**Environment Setup:** `tools/tribev2/setup_tribev2.sh` (`Python >= 3.11`, `PyTorch >= 2.5.1 < 2.7`)

---

## Why Use TRIBE v2 Before Proceeding

Meta FAIR's **TRIBE v2** (`TribeModel`) combines **LLaMA 3.2-3B** (language), **V-JEPA2 + DINOv2** (vision/motion), and **Wav2Vec-BERT 2.0** (audio/speech) to predict time-resolved fMRI cortical activity across the `fsaverage5` surface (`20,484` vertices, `1 TR = 1s`) directly from:
1. **Draft Scripts (`--text script.txt`)** — screens spoken narrative hook & pacing *before* spending TTS credits or rendering frames.
2. **Voiceovers (`--audio voice.wav`)** — evaluates real spoken delivery, cadence, and clarity.
3. **Rendered Videos (`--video reel.mp4`)** — scores combined visual motion + audio + speech engagement *before* final publishing.

---

## Two-Stage Blocking Gate Workflow

| Stage | When It Runs | Input | Gate Action |
| :--- | :--- | :--- | :--- |
| **Gate 1 (Script Pre-Check)** | Immediately after drafting script + beat sheet (BEFORE Voiceover / Storyboard / Render) | `--text script.txt` | Validates no-phone / email-only contact compliance + predicts `0–3s` hook cortical activation and flags weak drop-off segments for rewrite. |
| **Gate 2 (Video Pre-Publish Check)** | Immediately after HyperFrames render (BEFORE final delivery/posting) | `--video output/<slug>.mp4` | Runs multimodal prediction (Video + Audio + Speech) across `fsaverage5` functional ROIs and checks for visual/auditory engagement dips. |

---

## How to Run (`scripts/tribev2_precheck.py`)

```bash
# Check draft script before VO / rendering
python3 scripts/tribev2_precheck.py --text storyboard/propel-script.txt

# Check rendered MP4 before final approval/publish
python3 scripts/tribev2_precheck.py --video output/starlight-propel.mp4
```

### Runtime & Hardware Requirements (Honest Pre-Flight Rules)
- Running full `TribeModel.from_pretrained("facebook/tribev2")` locally requires:
  - Python `3.11+` (`tools/tribev2/setup_tribev2.sh`)
  - HuggingFace token (`HF_TOKEN`) with accepted license for `meta-llama/Llama-3.2-3B` (used inside `facebook/tribev2`'s `config.yaml`)
  - `~15–18 GB` free disk space (for `best.ckpt` + LLaMA 3.2-3B + V-JEPA2 ViT-G + DINOv2-Large + Wav2Vec-BERT 2.0) and preferably GPU / Apple Silicon MPS (`24 GB+` RAM)
- **Strict Honesty Rule:** If `tribev2`, `HF_TOKEN`, or required disk/RAM is not present locally, `scripts/tribev2_precheck.py` **must never fabricate TRIBE v2 neural scores**. Instead, it runs the deterministic Starlight contact/structural gate, clearly reports the missing local prerequisite, and outputs a ready-to-run **Google Colab / Cloud GPU evaluator script** (`*_tribev2_colab.py`) using `https://github.com/facebookresearch/tribev2.git`.
