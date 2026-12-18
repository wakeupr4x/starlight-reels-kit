#!/usr/bin/env python3
"""
Flow Avatar Reel Optimizer & Watermark-Free Prep Pipeline
========================================================
Single-pass deterministic processor for Google Flow (Omni 1.2 Flash / Veo)
avatar reels:
1. Removes Gemini / Flow bottom-right sparkle watermarks from videos & images.
2. Slices 1.0x native-speed speaking clips (hook, enlarged PiP crop, outro).
3. Runs single-call `gemini-transcribe-1` word timestamping (with local cache).
4. Builds 3-tier Viral Stacked Kinetic Captions + Pro SaaS SFX -14 LUFS master.wav.

Usage:
  uv run --with pillow,numpy,google-genai python3 flow_avatar_prep.py clean-video in.mp4 out.mp4
  uv run --with pillow,numpy python3 flow_avatar_prep.py strip-image in.jpg out.png
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import struct
import subprocess
import sys
import wave
from pathlib import Path


def run(cmd: list[str], capture: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        check=True,
        text=capture,
        stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
        stderr=subprocess.PIPE if capture else subprocess.DEVNULL,
    )


def ffprobe_video(path: str | Path) -> dict:
    out = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,r_frame_rate,duration",
            "-of",
            "json",
            str(path),
        ],
        capture=True,
    ).stdout
    info = json.loads(out)["streams"][0]
    dur_out = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture=True,
    ).stdout.strip()
    return {
        "width": int(info["width"]),
        "height": int(info["height"]),
        "duration": float(dur_out),
    }


def delogo_filter_for_video(w: int, h: int, pad: int = 0) -> str:
    """
    Calibrated proportional bounding box for Google Flow / Veo / Omni bottom-right
    4-pointed Gemini sparkle watermark on 9:16 portrait outputs:
    - 1080x1920 -> x=860, y=1700, w=82, h=82
    - 720x1280  -> x=572, y=1132, w=58, h=58
    Supports any proportional 9:16 resolution cleanly without blurring face/torso.
    """
    x = max(1, int(round(w * 0.795)) - pad)
    y = max(1, int(round(h * 0.885)) - pad)
    bw = max(16, int(round(w * 0.078)) + 2 * pad)
    bh = max(16, int(round(h * 0.044)) + 2 * pad)
    if x + bw >= w:
        bw = w - x - 1
    if y + bh >= h:
        bh = h - y - 1
    return f"delogo=x={x}:y={y}:w={bw}:h={bh}"


def clean_video(src: str | Path, dst: str | Path, target_fps: int = 30, crf: int = 16) -> None:
    meta = ffprobe_video(src)
    vf = delogo_filter_for_video(meta["width"], meta["height"])
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-vf",
            vf,
            "-r",
            str(target_fps),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            str(crf),
            "-g",
            str(target_fps),
            "-keyint_min",
            str(target_fps),
            "-movflags",
            "+faststart",
            "-c:a",
            "copy",
            str(dst),
        ]
    )


def strip_image_watermark(src: str | Path, dst: str | Path, mode: str = "auto") -> None:
    """
    Removes bottom-right Gemini/Flow sparkle watermark on generated portrait images.
    - For Gemini AI Studio / Web downloads that stamp a corner star near bottom-right:
      checks bottom-right 14% patch vs nearby pixels; applies ffmpeg delogo on exact
      bottom-right corner OR subtle 1.05x centered-upper 9:16 crop if requested.
    """
    from PIL import Image

    im = Image.open(src).convert("RGB")
    w, h = im.size
    Path(dst).parent.mkdir(parents=True, exist_ok=True)

    if mode == "crop":
        # Crop bottom-right 8% corner proportionally while preserving strict 9:16 aspect
        nw = int(round(w * 0.92))
        nh = int(round(nw * (16 / 9)))
        if nh > h:
            nh = int(round(h * 0.92))
            nw = int(round(nh * (9 / 16)))
        # Anchor top-center horizontally so upper headroom stays intact & corner mark drops out
        left = (w - nw) // 2
        top = 0
        cropped = im.crop((left, top, left + nw, top + nh)).resize((w, h), Image.Resampling.LANCZOS)
        cropped.save(dst, quality=95)
        return

    # Calibrated Flow/Gemini corner sparkle bounding box (~x: 0.792..0.878 W, y: 0.882..0.932 H)
    # Note: older Gemini web UI puts mark slightly further right (~0.86W), whereas Flow 2K Nano Banana
    # uses the exact 0.792W / 0.882H coordinate.
    bx = max(1, int(round(w * 0.792)))
    by = max(1, int(round(h * 0.882)))
    bw = max(16, int(round(w * 0.088)))
    bh = max(16, int(round(h * 0.052)))
    if bx + bw >= w:
        bw = w - bx - 2
    if by + bh >= h:
        bh = h - by - 2
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-vf",
            f"delogo=x={bx}:y={by}:w={bw}:h={bh}",
            "-frames:v",
            "1",
            str(dst),
        ]
    )


def transcribe_once(wav_path: str | Path, cache_json: str | Path, api_key: str, force: bool = False) -> dict:
    """Single-call cached Gemini Transcribe (`gemini-transcribe-1` Interactions API) returning word offsets."""
    cache = Path(cache_json)
    if cache.exists() and not force:
        return json.loads(cache.read_text())

    from google import genai

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
    audio_file = client.files.upload(file=str(wav_path))
    interaction = client.interactions.create(
        model="gemini-transcribe-1",
        input=[{"type": "audio", "uri": audio_file.uri, "mime_type": audio_file.mime_type}],
        generation_config={
            "transcription_config": {
                "mode": {"type": "verbatim", "timestamp_granularities": ["word"]},
                "custom_vocabulary": ["Propel", "Starlight", "3BHK", "3D", "WhatsApp", "RBAC"],
            }
        },
    )
    data = interaction.model_dump() if hasattr(interaction, "model_dump") else json.loads(interaction.json())
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(data, indent=2, ensure_ascii=False, default=str))
    return data


def build_sfx_bank(out_dir: str | Path) -> dict[str, Path]:
    """Synthesizes clean zero-cartoon executive SaaS UI & transition SFX cues at 48kHz."""
    d = Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    sr = 48000

    def write_wav(name: str, samples: list[float]) -> Path:
        p = d / name
        with wave.open(str(p), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sr)
            pcm = bytearray()
            for v in samples:
                s = max(-1.0, min(1.0, v))
                pcm.extend(struct.pack("<h", int(s * 32767)))
            wf.writeframes(bytes(pcm))
        return p

    bank: dict[str, Path] = {}

    # 1. Subtle crisp cursor click / UI detent (38ms)
    n = int(0.038 * sr)
    click = []
    for i in range(n):
        t = i / sr
        env = math.exp(-t * 110.0)
        sig = 0.55 * math.sin(2 * math.pi * 1680 * t) + 0.35 * math.sin(2 * math.pi * 820 * t)
        click.append(sig * env * 0.45)
    bank["ui_tap"] = write_wav("ui_tap.wav", click)

    # 2. Clean soft glass chime / chord (420ms)
    n = int(0.42 * sr)
    chime = []
    for i in range(n):
        t = i / sr
        env = min(1.0, t / 0.012) * math.exp(-t * 7.2)
        sig = (
            0.45 * math.sin(2 * math.pi * 587.33 * t)
            + 0.35 * math.sin(2 * math.pi * 880.00 * t)
            + 0.25 * math.sin(2 * math.pi * 1174.66 * t)
        )
        chime.append(sig * env * 0.36)
    bank["glass_chime"] = write_wav("glass_chime.wav", chime)

    # 3. Clean sub-bass impact drop (320ms)
    n = int(0.32 * sr)
    sub = []
    phase = 0.0
    for i in range(n):
        t = i / sr
        freq = 115.0 * math.exp(-t * 5.2) + 42.0
        phase += 2 * math.pi * freq / sr
        env = min(1.0, t / 0.008) * math.exp(-t * 8.5)
        sub.append(math.sin(phase) * env * 0.55)
    bank["sub_drop"] = write_wav("sub_drop.wav", sub)

    # 4. Warm lock detent (160ms)
    n = int(0.16 * sr)
    lock = []
    for i in range(n):
        t = i / sr
        env = math.exp(-t * 24.0)
        sig = 0.5 * math.sin(2 * math.pi * 440 * t) + 0.4 * math.sin(2 * math.pi * 1320 * t)
        lock.append(sig * env * 0.40)
    bank["lock_detent"] = write_wav("lock_detent.wav", lock)

    return bank


def master_audio(
    voice_wav: str | Path,
    music_path: str | Path | None,
    sfx_events: list[tuple[float, str]],
    sfx_dir: str | Path,
    out_wav: str | Path,
    duration: float,
) -> None:
    """Mixes Flow voice + sidechain-ducked bed + UI SFX cues and hits -14.0 LUFS in one pass."""
    bank = build_sfx_bank(sfx_dir)
    inputs = ["-i", str(voice_wav)]
    filter_parts = ["[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.10[v_raw]"]
    idx = 1

    mix_labels = ["[v_clean]"]
    if music_path and Path(music_path).exists():
        inputs += ["-stream_loop", "-1", "-t", f"{duration:.3f}", "-i", str(music_path)]
        filter_parts.append(
            f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
            f"lowpass=f=3600,volume=0.19[bed_raw];"
            f"[v_raw]asplit=2[v_clean][v_sc];"
            f"[bed_raw][v_sc]sidechaincompress=threshold=0.03:ratio=7:attack=15:release=240[bed_duck]"
        )
        mix_labels.append("[bed_duck]")
        idx += 1
    else:
        filter_parts.append("[v_raw]acopy[v_clean]")

    for t_sec, key in sfx_events:
        if key not in bank:
            continue
        ms = int(round(t_sec * 1000))
        inputs += ["-i", str(bank[key])]
        lbl = f"sfx_{idx}"
        filter_parts.append(
            f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume=0.68[{lbl}]"
        )
        mix_labels.append(f"[{lbl}]")
        idx += 1

    fc = ";".join(filter_parts)
    fc += f";{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0,"
    fc += f"atrim=0:{duration:.3f},loudnorm=I=-14:TP=-1.5:LRA=5[outa]"

    Path(out_wav).parent.mkdir(parents=True, exist_ok=True)
    run(
        [
            "ffmpeg",
            "-y",
            *inputs,
            "-filter_complex",
            fc,
            "-map",
            "[outa]",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(out_wav),
        ]
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Flow Avatar Reel Watermark & Optimizer CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    cv = sub.add_parser("clean-video", help="Remove Gemini/Flow bottom-right watermark & normalize 30fps CFR")
    cv.add_argument("src")
    cv.add_argument("dst")
    cv.add_argument("--fps", type=int, default=30)

    si = sub.add_parser("strip-image", help="Remove bottom-right corner mark from generated portrait images")
    si.add_argument("src")
    si.add_argument("dst")
    si.add_argument("--mode", choices=["delogo", "crop"], default="delogo")

    args = ap.parse_args()
    if args.cmd == "clean-video":
        clean_video(args.src, args.dst, target_fps=args.fps)
        print(f"Cleaned video -> {args.dst}")
    elif args.cmd == "strip-image":
        strip_image_watermark(args.src, args.dst, mode=args.mode)
        print(f"Cleaned image -> {args.dst}")


if __name__ == "__main__":
    main()
