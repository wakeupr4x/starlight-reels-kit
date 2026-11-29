import argparse
import asyncio
import base64
import json
import math
import os
import re
import struct
import subprocess
import time
import urllib.error
import urllib.request
import wave

PUNCT_CHARS = set(",.!?;:—–-")
STYLE_PREFIX = "Say naturally in warm conversational urban Indian Hinglish: "


def load_gemini_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    here = os.path.abspath(os.getcwd())
    kit_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for candidate_dir in (here, os.path.dirname(here), kit_root):
        env_path = os.path.join(candidate_dir, ".env")
        if os.path.isfile(env_path):
            with open(env_path, encoding="utf-8") as f:
                for line in f:
                    s = line.strip()
                    if s.startswith("GEMINI_API_KEY=") and not s.startswith("#"):
                        val = s.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val
    return ""


def get_wav_duration(wav_path: str) -> float:
    with wave.open(wav_path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def build_captions(words_raw, max_words=4, max_chars=28):
    cleaned = []
    for w in words_raw:
        tok = w["word"].strip()
        if not tok or all(c in PUNCT_CHARS for c in tok):
            continue
        cleaned.append({
            "clip": w.get("clip", ""),
            "word": tok,
            "start": float(w["start"]),
            "end": float(w["end"]),
        })

    captions = []
    cur = []

    def flush():
        nonlocal cur
        if not cur:
            return
        start = round(max(0.0, cur[0]["start"] - 0.04), 3)
        end = round(cur[-1]["end"] + 0.12, 3)
        captions.append({
            "start": start,
            "end": end,
            "text": " ".join(x["word"] for x in cur),
            "words": [{"t": x["word"], "s": x["start"], "e": x["end"]} for x in cur],
        })
        cur = []

    for idx, item in enumerate(cleaned):
        if cur:
            prev = cur[-1]
            same_clip = item["clip"] == prev["clip"]
            gap = item["start"] - prev["end"]
            projected_len = len(" ".join([x["word"] for x in cur] + [item["word"]]))
            # Avoid leaving tiny trailing 1-word orphans by merging into cur if close
            if not same_clip or gap > 0.42 or len(cur) >= max_words or projected_len > max_chars:
                flush()
        cur.append(item)
        if re.search(r"[.?!]$", item["word"]) or idx == len(cleaned) - 1:
            flush()
    flush()

    for i in range(len(captions) - 1):
        if captions[i]["end"] > captions[i + 1]["start"] - 0.01:
            captions[i]["end"] = round(captions[i + 1]["start"] - 0.01, 3)

    return captions


def align_words_rms(wav_path: str, display_text: str):
    """Map display words accurately onto active speech bursts measured from the WAV RMS envelope."""
    tokens = [re.sub(r"^[,.\"']+|[,.\"'?!;:]+$", "", tok) for tok in display_text.split()]
    tokens = [t for t in tokens if t]
    if not tokens:
        return []

    with wave.open(wav_path, "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        raw = w.readframes(w.getnframes())
    samples = struct.unpack("<" + "h" * (len(raw) // 2), raw)
    mono = [samples[i] for i in range(0, len(samples), ch)]
    dur = len(mono) / float(sr)

    win = max(1, int(0.025 * sr))
    active = []
    in_seg = False
    seg_s = 0.0
    for i in range(0, len(mono), win):
        chunk = mono[i : i + win]
        if not chunk:
            break
        rms = math.sqrt(sum(x * x for x in chunk) / len(chunk)) / 32768.0
        t = i / float(sr)
        if rms >= 0.012:
            if not in_seg:
                seg_s = t
                in_seg = True
        else:
            if in_seg:
                if t - seg_s >= 0.06:
                    active.append([seg_s, t])
                in_seg = False
    if in_seg:
        active.append([seg_s, dur])

    # Merge micro-pauses < 110ms inside words
    merged = []
    for st, en in active:
        if merged and st - merged[-1][1] < 0.11:
            merged[-1][1] = en
        else:
            merged.append([st, en])

    if not merged:
        merged = [[0.0, dur]]

    total_active = sum(en - st for st, en in merged)
    weights = [max(2.0, len(t) + 1.2) for t in tokens]
    total_w = sum(weights)

    def map_active_time(active_offset: float) -> float:
        rem = active_offset
        for st, en in merged:
            span = en - st
            if rem <= span + 1e-6:
                return min(en, st + max(0.0, rem))
            rem -= span
        return merged[-1][1]

    words = []
    acc = 0.0
    for tok, wt in zip(tokens, weights):
        t0 = map_active_time((acc / total_w) * total_active)
        acc += wt
        t1 = map_active_time((acc / total_w) * total_active)
        words.append({"word": tok, "start": round(t0, 3), "end": round(max(t0 + 0.08, t1), 3)})
    return words


def synth_gemini_clip(idx: int, cid: str, tts_text: str, display_text: str, voice_name: str, clips_dir: str, ffmpeg_bin: str, api_key: str, target_dur: float = None):
    raw_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_raw.wav")
    trim_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_trim.wav")
    fit_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_fit.wav")

    if not os.path.exists(raw_wav):
        body = json.dumps({
            "contents": [{"parts": [{"text": STYLE_PREFIX + tts_text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {
                    "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}
                },
            },
        }).encode("utf-8")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
        for attempt in range(6):
            try:
                req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=45) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                cand = (data.get("candidates") or [{}])[0]
                parts = cand.get("content", {}).get("parts", [])
                if not parts or "inlineData" not in parts[0]:
                    if attempt < 5:
                        time.sleep(4)
                        continue
                    raise RuntimeError(f"Gemini TTS returned empty audio for {cid}: {cand.get('finishReason')}")
                pcm = base64.b64decode(parts[0]["inlineData"]["data"])
                with wave.open(raw_wav, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(24000)
                    wf.writeframes(pcm)
                time.sleep(1.8)
                break
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 503) and attempt < 5:
                    time.sleep(10 + attempt * 8)
                else:
                    raise RuntimeError(f"Gemini TTS HTTP {e.code} on {cid}: {e.read().decode('utf-8', 'ignore')[:240]}")

    subprocess.run(
        [
            ffmpeg_bin, "-y", "-i", raw_wav,
            "-af", "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-42dB,areverse",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", trim_wav,
        ],
        check=True, capture_output=True,
    )
    raw_dur = get_wav_duration(trim_wav)
    tempo = 0.96
    if target_dur and raw_dur > target_dur:
        tempo = min(1.28, (raw_dur / target_dur) * 1.01)

    subprocess.run(
        [ffmpeg_bin, "-y", "-i", trim_wav, "-af", f"atempo={tempo:.4f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", fit_wav],
        check=True, capture_output=True,
    )
    actual_dur = get_wav_duration(fit_wav)
    words = align_words_rms(fit_wav, display_text)
    return fit_wav, actual_dur, words


def is_voicestudio_alive(vs_url: str) -> bool:
    try:
        req = urllib.request.Request(vs_url.rstrip("/") + "/v1/audio/voices", method="GET")
        with urllib.request.urlopen(req, timeout=2.0) as resp:
            return resp.status == 200
    except Exception:
        return False


def post_multipart(url: str, fields: dict, file_field: tuple) -> bytes:
    """Send HTTP multipart/form-data request cleanly using stdlib only."""
    boundary = f"----StarlightBoundary{int(time.time() * 1000)}"
    chunks = []
    for k, v in fields.items():
        if v is None:
            continue
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(f'Content-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode("utf-8"))
    if file_field:
        fname_key, file_path = file_field
        data = open(file_path, "rb").read()
        chunks.append(f"--{boundary}\r\n".encode())
        chunks.append(
            f'Content-Disposition: form-data; name="{fname_key}"; filename="{os.path.basename(file_path)}"\r\n'
            f"Content-Type: audio/wav\r\n\r\n".encode("utf-8")
        )
        chunks.append(data + b"\r\n")
    chunks.append(f"--{boundary}--\r\n".encode())
    body = b"".join(chunks)
    req = urllib.request.Request(url, data=body, headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    with urllib.request.urlopen(req, timeout=180) as resp:
        return resp.read()


def synth_voicestudio_clip(
    idx: int,
    cid: str,
    tts_text: str,
    display_text: str,
    voice_name: str,
    clips_dir: str,
    ffmpeg_bin: str,
    vs_url: str,
    language: str = "hi",
    speed: float = 0.96,
    seed: int = 105,
    ref_audio: str = None,
    ref_text: str = None,
    target_dur: float = None,
):
    raw_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_raw.wav")
    trim_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_trim.wav")
    fit_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_fit.wav")

    base_url = vs_url.rstrip("/")
    if not os.path.exists(raw_wav):
        if ref_audio and ref_text:
            audio_bytes = post_multipart(
                f"{base_url}/generate",
                {
                    "text": tts_text,
                    "language": language,
                    "ref_text": ref_text,
                    "speed": f"{speed}",
                    "seed": f"{seed}",
                    "denoise": "true",
                },
                ("ref_audio", ref_audio),
            )
        else:
            payload = json.dumps({
                "model": "omnivoice",
                "voice": voice_name,
                "input": tts_text,
                "language": language,
                "response_format": "wav",
                "speed": speed,
                "seed": seed,
                "denoise": True,
            }).encode("utf-8")
            req = urllib.request.Request(
                f"{base_url}/v1/audio/speech",
                data=payload,
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=180) as resp:
                audio_bytes = resp.read()
        with open(raw_wav, "wb") as f:
            f.write(audio_bytes)

    subprocess.run(
        [
            ffmpeg_bin, "-y", "-i", raw_wav,
            "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB,"
                   "areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB,areverse,"
                   "silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-42dB:detection=peak",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", trim_wav,
        ],
        check=True, capture_output=True,
    )
    raw_dur = get_wav_duration(trim_wav)
    tempo = 1.0
    if target_dur and raw_dur > target_dur:
        tempo = min(1.20, (raw_dur / target_dur) * 1.01)

    subprocess.run(
        [ffmpeg_bin, "-y", "-i", trim_wav, "-af", f"atempo={tempo:.4f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", fit_wav],
        check=True, capture_output=True,
    )
    actual_dur = get_wav_duration(fit_wav)
    words = align_words_rms(fit_wav, display_text)
    return fit_wav, actual_dur, words


async def synth_edge_clip(idx: int, cid: str, text: str, voice: str, rate: str, clips_dir: str, ffmpeg_bin: str):
    import edge_tts

    mp3_path = os.path.join(clips_dir, f"{idx:02d}_{cid}.mp3")
    wav_path = os.path.join(clips_dir, f"{idx:02d}_{cid}_trim.wav")
    comm = edge_tts.Communicate(text, voice=voice, rate=rate, boundary="WordBoundary")
    raw_words = []
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                t0 = chunk["offset"] / 10_000_000.0
                dur = chunk["duration"] / 10_000_000.0
                raw_words.append({"word": chunk["text"], "start": t0, "end": t0 + dur})

    if not raw_words:
        raise RuntimeError(f"Edge-TTS emitted zero word boundaries for segment '{cid}': {text}")

    lead_pad, tail_pad = 0.04, 0.08
    trim_start = max(0.0, raw_words[0]["start"] - lead_pad)
    trim_end = raw_words[-1]["end"] + tail_pad

    subprocess.run(
        [
            ffmpeg_bin, "-y", "-i", mp3_path,
            "-ss", f"{trim_start:.3f}", "-to", f"{trim_end:.3f}",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", wav_path,
        ],
        check=True, capture_output=True,
    )
    actual_dur = get_wav_duration(wav_path)
    adjusted = [{
        "word": w["word"],
        "start": max(0.0, round(w["start"] - trim_start, 3)),
        "end": max(0.0, round(w["end"] - trim_start, 3)),
    } for w in raw_words]
    return wav_path, actual_dur, adjusted


async def build(
    spec_path: str,
    out_dir: str,
    ffmpeg_bin: str = "ffmpeg",
    engine: str = "auto",
    voice_override: str = None,
    vs_url: str = None,
    ref_audio: str = None,
    ref_text: str = None,
    language: str = "hi",
    speed: float = 0.96,
):
    with open(spec_path, "r", encoding="utf-8") as f:
        spec = json.load(f)

    vs_endpoint = vs_url or os.environ.get("VOICESTUDIO_URL", "http://127.0.0.1:3900")
    api_key = load_gemini_api_key()
    vs_alive = is_voicestudio_alive(vs_endpoint)

    if engine == "voicestudio":
        if not vs_alive:
            raise RuntimeError(
                f"VoiceStudio server not reachable at {vs_endpoint}. Start VoiceStudio or pass --engine gemini with GEMINI_API_KEY."
            )
        chosen_engine = "voicestudio"
    elif engine == "gemini":
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is required when --engine gemini is set")
        chosen_engine = "gemini"
    elif engine == "edge":
        chosen_engine = "edge"
    else:
        if vs_alive:
            chosen_engine = "voicestudio"
        elif api_key:
            chosen_engine = "gemini"
        else:
            chosen_engine = "edge"

    if chosen_engine == "voicestudio":
        voice = voice_override or spec.get("voicestudioVoice", "test-1")
    elif chosen_engine == "gemini":
        voice = voice_override or spec.get("geminiVoice", "Charon")
    else:
        voice = voice_override or spec.get("voice", "en-IN-PrabhatNeural")

    spec_ref_audio = ref_audio or spec.get("refAudio")
    spec_ref_text = ref_text or spec.get("refText")
    spec_lang = language or spec.get("language", "hi")
    spec_speed = float(spec.get("speed", speed))
    rate = spec.get("rate", "+13%")
    segments_spec = spec["segments"]

    clips_dir = os.path.join(out_dir, "clips")
    os.makedirs(clips_dir, exist_ok=True)

    all_words = []
    segments = []
    concat_parts = []
    cursor = 0.25

    sil_head = os.path.join(clips_dir, "00_head_silence.wav")
    subprocess.run(
        [ffmpeg_bin, "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{cursor:.3f}", "-c:a", "pcm_s16le", sil_head],
        check=True, capture_output=True,
    )
    concat_parts.append(sil_head)

    for idx, seg in enumerate(segments_spec, start=1):
        cid = seg["id"]
        role = seg.get("role", cid)
        display_text = seg["text"]
        tts_text = seg.get("ttsText") or display_text
        gap_after = float(seg.get("gapAfter", 0.28 if chosen_engine == "voicestudio" else 0.20))
        target_dur = seg.get("targetDuration")
        seg_seed = int(seg.get("seed", 100 * idx + 5))
        seg_speed = float(seg.get("speed", spec_speed))

        if chosen_engine == "voicestudio":
            wav_path, clip_dur, words = synth_voicestudio_clip(
                idx, cid, tts_text, display_text, voice, clips_dir, ffmpeg_bin,
                vs_endpoint, spec_lang, seg_speed, seg_seed, spec_ref_audio, spec_ref_text, target_dur
            )
        elif chosen_engine == "gemini":
            wav_path, clip_dur, words = synth_gemini_clip(idx, cid, tts_text, display_text, voice, clips_dir, ffmpeg_bin, api_key, target_dur)
        else:
            wav_path, clip_dur, words = await synth_edge_clip(idx, cid, display_text, voice, rate, clips_dir, ffmpeg_bin)

        seg_start = round(cursor, 3)
        for w in words:
            all_words.append({
                "clip": cid,
                "role": role,
                "word": w["word"],
                "start": round(seg_start + w["start"], 3),
                "end": round(seg_start + w["end"], 3),
            })
        seg_end = round(seg_start + clip_dur, 3)
        segments.append({
            "id": cid,
            "role": role,
            "text": display_text,
            "start": seg_start,
            "end": seg_end,
            "gapAfter": gap_after,
        })
        concat_parts.append(wav_path)

        gap_wav = os.path.join(clips_dir, f"{idx:02d}_{cid}_gap.wav")
        subprocess.run(
            [ffmpeg_bin, "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{gap_after:.3f}", "-c:a", "pcm_s16le", gap_wav],
            check=True, capture_output=True,
        )
        concat_parts.append(gap_wav)
        cursor = seg_end + gap_after

    list_file = os.path.join(clips_dir, "concat.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for p in concat_parts:
            f.write(f"file '{p.replace(chr(92), '/')}'\n")

    voice_wav = os.path.join(out_dir, "voice_clean.wav")
    subprocess.run(
        [ffmpeg_bin, "-y", "-f", "concat", "-safe", "0", "-i", list_file, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", voice_wav],
        check=True, capture_output=True,
    )

    voice_dur = get_wav_duration(voice_wav)
    total_dur = round(max(12.0, voice_dur + 0.6), 2)

    engine_name = {
        "voicestudio": "voicestudio-omnivoice",
        "gemini": "gemini-2.5-flash-preview-tts",
        "edge": "edge-tts",
    }[chosen_engine]
    rate_label = f"{spec_speed:.2f}x" if chosen_engine == "voicestudio" else ("0.96x" if chosen_engine == "gemini" else rate)

    timing_json = os.path.join(out_dir, "timing.json")
    with open(timing_json, "w", encoding="utf-8") as f:
        json.dump({
            "engine": engine_name,
            "voice": voice,
            "rate": rate_label,
            "voiceDuration": round(voice_dur, 3),
            "totalDuration": total_dur,
            "segments": segments,
            "words": all_words,
        }, f, indent=2, ensure_ascii=False)

    captions = build_captions(all_words)
    captions_js = os.path.join(out_dir, "captions_data.js")
    with open(captions_js, "w", encoding="utf-8") as f:
        f.write("window.__CAPTIONS = " + json.dumps(captions, indent=2, ensure_ascii=False) + ";\n")

    mode_lbl = f"{engine_name} ({voice})"
    print(f"[StudioVoice] {mode_lbl} -> voice_clean.wav ({total_dur:.2f}s) | segments={len(segments)} | words={len(all_words)} | captions={len(captions)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--engine", default="auto", choices=["auto", "voicestudio", "gemini", "edge"])
    parser.add_argument("--voice", default=None)
    parser.add_argument("--voicestudio-url", default=None)
    parser.add_argument("--ref-audio", default=None)
    parser.add_argument("--ref-text", default=None)
    parser.add_argument("--language", default="hi")
    parser.add_argument("--speed", type=float, default=0.96)
    args = parser.parse_args()
    asyncio.run(build(
        args.spec, args.out_dir, args.ffmpeg, args.engine, args.voice,
        args.voicestudio_url, args.ref_audio, args.ref_text, args.language, args.speed,
    ))
