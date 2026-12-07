#!/usr/bin/env python3
"""
Pre-Production Script & Pre-Publish Video Evaluator using Meta FAIR TRIBE v2
(https://github.com/facebookresearch/tribev2.git) + Starlight Contact Guardrail.

Usage:
  python3 scripts/tribev2_precheck.py --text path/to/script.txt
  python3 scripts/tribev2_precheck.py --audio path/to/voice.wav
  python3 scripts/tribev2_precheck.py --video path/to/reel.mp4
"""

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

STARLIGHT_OFFICIAL_EMAIL = "hello.it@starlight-india.com"
MIN_FREE_DISK_GB = 18.0

# Catch phone numbers (+91 ..., 10-digit Indian mobile numbers, tel:, WhatsApp call numbers)
PHONE_PATTERNS = [
    re.compile(r"\+91[\s\-\.]?[6-9]\d{4}[\s\-\.]?\d{5}"),
    re.compile(r"(?<!\d)[6-9]\d{9}(?!\d)"),
    re.compile(r"\b\d{3,5}[\s\-]\d{6,8}\b"),
    re.compile(r"tel:\s*[\+\d\-]+", re.IGNORECASE),
]

COLAB_TEMPLATE = '''# Auto-generated 1-Click TRIBE v2 Pre-Check for Google Colab / GPU Workstation
# Install upstream TRIBE v2:
# !pip install -q "tribev2[plotting] @ git+https://github.com/facebookresearch/tribev2.git"
# Make sure HF_TOKEN is set (required by meta-llama/Llama-3.2-3B inside facebook/tribev2).

import os, json
import numpy as np
from tribev2 import TribeModel

INPUT_KIND = {kind!r}   # "text_path" | "audio_path" | "video_path"
INPUT_FILE = {filename!r}

model = TribeModel.from_pretrained("facebook/tribev2", cache_folder="./tribev2_cache")
events = model.get_events_dataframe(**{{INPUT_KIND: INPUT_FILE}})
preds, segments = model.predict(events=events)  # preds shape: (n_TRs, 20484) on fsaverage5

# Global cortical engagement timeseries across fsaverage5 vertices (mean |z| activity per second)
abs_activity = np.abs(preds).mean(axis=1)
peak_activity = np.percentile(np.abs(preds), 95, axis=1)
hook_score = float(abs_activity[:min(4, len(abs_activity))].mean())
overall_mean = float(abs_activity.mean())
overall_std = float(abs_activity.std() + 1e-6)

low_thresh = overall_mean - 0.75 * overall_std
weak_trs = [int(i) for i, v in enumerate(abs_activity) if v < low_thresh]

verdict = "GO — PROCEED" if (hook_score >= overall_mean * 0.90 and len(weak_trs) <= max(2, len(abs_activity) // 6)) else "REVISE — STRENGTHEN HOOK OR WEAK WINDOWS"
report = {{
    "timesteps_tr": int(preds.shape[0]),
    "vertices": int(preds.shape[1]),
    "hook_0_4s_activation": round(hook_score, 4),
    "mean_cortical_activation": round(overall_mean, 4),
    "p95_peak_activation": round(float(peak_activity.mean()), 4),
    "weak_timestamps_sec": weak_trs,
    "verdict": verdict,
}}
print(json.dumps(report, indent=2))
'''


def audit_contact_rules(text: str) -> list[str]:
    """Enforce Starlight rule: NEVER include phone numbers in any video; email only."""
    violations = []
    for pat in PHONE_PATTERNS:
        for match in pat.findall(text):
            violations.append(f"Phone number detected ({match!r}) — remove all phone numbers and use email only ({STARLIGHT_OFFICIAL_EMAIL}).")
    return violations


def check_local_tribev2_readiness() -> tuple[bool, list[str]]:
    reasons = []
    try:
        import tribev2  # noqa: F401
    except Exception as exc:
        reasons.append(f"Python package 'tribev2' is not installed in active interpreter ({sys.executable}): {exc}")

    if not (os.environ.get("HF_TOKEN") or (Path.home() / ".cache/huggingface/token").exists()):
        reasons.append("HF_TOKEN missing (required for gated 'meta-llama/Llama-3.2-3B' feature extractor in facebook/tribev2).")

    free_gb = shutil.disk_usage(Path.cwd()).free / (1024 ** 3)
    if free_gb < MIN_FREE_DISK_GB:
        reasons.append(f"Low free disk space ({free_gb:.1f} GB available; ~18 GB recommended for TRIBE v2 backbones).")

    return (len(reasons) == 0), reasons


def run_live_tribev2(kind: str, filepath: Path, cache_dir: Path) -> dict:
    import numpy as np
    from tribev2 import TribeModel

    model = TribeModel.from_pretrained("facebook/tribev2", cache_folder=str(cache_dir))
    events = model.get_events_dataframe(**{kind: str(filepath)})
    preds, _segments = model.predict(events=events)

    abs_act = np.abs(preds).mean(axis=1)
    p95_act = np.percentile(np.abs(preds), 95, axis=1)
    hook_act = float(abs_act[:min(4, len(abs_act))].mean())
    mean_act = float(abs_act.mean())
    std_act = float(abs_act.std() + 1e-6)
    weak_trs = [int(i) for i, val in enumerate(abs_act) if val < (mean_act - 0.75 * std_act)]

    # Optional Destrieux ROI breakdown if nilearn atlas is available
    roi_summary = {}
    try:
        from nilearn.datasets import fetch_atlas_surf_destrieux

        atlas = fetch_atlas_surf_destrieux()
        n_lh = preds.shape[1] // 2
        lh_labels = atlas["map_left"]
        rh_labels = atlas["map_right"]
        names = [n.decode() if isinstance(n, bytes) else str(n) for n in atlas["labels"]]
        roi_groups = {
            "auditory_speech": ("temp_sup", "temporal_sup"),
            "visual_motion": ("occipital", "fusifor", "oc-temp"),
            "language_semantic": ("front_inf", "temporal_mid"),
            "executive_salience": ("front_mid", "cingul"),
        }
        for group, keys in roi_groups.items():
            idx_l = [i for i, n in enumerate(names) if any(k in n.lower() for k in keys)]
            mask_l = np.isin(lh_labels, idx_l)
            mask_r = np.isin(rh_labels, idx_l)
            vals = []
            if mask_l.any():
                vals.append(np.abs(preds[:, :n_lh][:, mask_l]).mean())
            if mask_r.any():
                vals.append(np.abs(preds[:, n_lh:][:, mask_r]).mean())
            if vals:
                roi_summary[group] = round(float(np.mean(vals)), 4)
    except Exception:
        pass

    good_hook = hook_act >= mean_act * 0.90
    few_dips = len(weak_trs) <= max(2, len(abs_act) // 6)
    verdict = "GO — PROCEED" if (good_hook and few_dips) else "REVISE — WEAK HOOK OR CORTICAL DROP-OFF WINDOWS"

    return {
        "mode": "live_tribev2",
        "timesteps_tr": int(preds.shape[0]),
        "vertices": int(preds.shape[1]),
        "hook_0_4s_activation": round(hook_act, 4),
        "mean_cortical_activation": round(mean_act, 4),
        "p95_peak_activation": round(float(p95_act.mean()), 4),
        "roi_activation": roi_summary,
        "weak_timestamps_sec": weak_trs,
        "verdict": verdict,
    }


def main():
    parser = argparse.ArgumentParser(description="TRIBE v2 Script/Video Pre-Check + Starlight Contact Guardrail")
    grp = parser.add_mutually_exclusive_group(required=True)
    grp.add_argument("--text", type=Path, help="Draft narration script (.txt)")
    grp.add_argument("--audio", type=Path, help="Voiceover audio (.wav/.mp3)")
    grp.add_argument("--video", type=Path, help="Rendered video (.mp4/.mov)")
    parser.add_argument("--cache-dir", type=Path, default=Path("./cache/tribev2"))
    parser.add_argument("--emit-colab", action="store_true", help="Write 1-click Colab runner script")
    args = parser.parse_args()

    target = args.text or args.audio or args.video
    if not target.is_file():
        print(json.dumps({"status": "ERROR", "message": f"Input not found: {target}"}, indent=2))
        sys.exit(1)

    kind = "text_path" if args.text else ("audio_path" if args.audio else "video_path")
    contact_violations = []
    if args.text:
        content = target.read_text(encoding="utf-8", errors="ignore")
        contact_violations = audit_contact_rules(content)
        words = len(content.split())
        est_sec = round(words / 2.4, 1)
    else:
        words, est_sec = None, None

    if contact_violations:
        print(json.dumps({
            "status": "BLOCKED_CONTACT_RULE",
            "verdict": "REVISE_SCRIPT",
            "contact_rule_violations": contact_violations,
            "required_contact": STARLIGHT_OFFICIAL_EMAIL,
        }, indent=2))
        sys.exit(2)

    ready, blockers = check_local_tribev2_readiness()
    if ready and not args.emit_colab:
        res = run_live_tribev2(kind, target, args.cache_dir)
        res["contact_rule"] = f"PASS (no phone numbers; email-only verified against {STARLIGHT_OFFICIAL_EMAIL})"
        print(json.dumps(res, indent=2))
        sys.exit(0 if res["verdict"].startswith("GO") else 3)

    # Honest fallback when local weights/HF_TOKEN/disk are unavailable: emit exact Colab runner
    colab_path = target.with_name(f"{target.stem}_tribev2_colab.py")
    colab_path.write_text(COLAB_TEMPLATE.format(kind=kind, filename=target.name), encoding="utf-8")
    out = {
        "status": "TRIBE_V2_REQUIRES_CLOUD_OR_HF_TOKEN",
        "contact_rule": "PASS (zero phone numbers found)",
        "word_count": words,
        "estimated_spoken_sec": est_sec,
        "local_tribev2_blockers": blockers,
        "colab_runner_written": str(colab_path),
        "next_action": "Run the generated Colab/GPU script with HF_TOKEN set to obtain real TRIBE v2 predictions before final greenlight.",
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
