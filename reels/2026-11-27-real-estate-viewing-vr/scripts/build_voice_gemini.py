import base64
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
import wave

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(PROJ, "assets", "audio")
TIMING_PATH = os.path.join(AUDIO_DIR, "timing.json")
CLIPS_DIR = os.path.join(AUDIO_DIR, "gemini_clips")
os.makedirs(CLIPS_DIR, exist_ok=True)

VOICE_NAME = "Charon"
STYLE_PREFIX = "Say naturally in warm conversational urban Indian Hinglish: "

# Exact 1:1 Hindi words written in Devanagari + English nouns so Gemini TTS nails natural Indian pronunciation
HINGLISH_TTS_LINES = {
    "01_hook":     "WhatsApp पे flat की बीस photos और raw text भेजना बंद करो.",
    "02_problem":  "Buyer scroll करते-करते थक जाता है, और lead cold हो जाती है.",
    "03_bot":      "जब आपका client Starlight Real Estate AI से पूछता है, three BHK options दिखाओ,",
    "04_link":     "bot दो second में भेजता है एक Professional Viewing Experience link.",
    "05_showroom": "इस link के अंदर buyer को मिलता है room-by-room floor plan, 3D tower view,",
    "05b_location": "airport, station, hospital की location advantages,",
    "06_vr360":    "और घर के अंदर का पूरा 360 degree VR tour, सीधा phone पे.",
    "07_qa":       "बीच में कोई भी सवाल आए, AI खुद answer करता है और suggestions भी देता है.",
    "08_booking":  "और property पसंद आते ही, buyer वहीं से Saturday का site visit lock कर देता है.",
    "09_payoff":   "No scattered photos. Direct confirmed visits.",
    "10_cta":      "अपने real estate business में ये setup चाहिए? Comment ESTATE, demo DM में आएगा.",
}


def get_wav_duration(wav_path: str) -> float:
    with wave.open(wav_path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def call_gemini_tts(text: str, out_raw_wav: str, api_key: str):
    body = json.dumps({
        "contents": [{"parts": [{"text": STYLE_PREFIX + text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE_NAME}}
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
                reason = cand.get("finishReason") or json.dumps(data)[:220]
                if attempt < 5:
                    print(f"  [retry {attempt+1}] empty audio ({reason}), sleeping 4s...")
                    time.sleep(4)
                    continue
                raise RuntimeError(f"Gemini TTS empty audio after retries: {reason}")
            pcm_b64 = parts[0]["inlineData"]["data"]
            pcm = base64.b64decode(pcm_b64)
            with wave.open(out_raw_wav, "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(24000)
                wf.writeframes(pcm)
            return
        except urllib.error.HTTPError as e:
            err_txt = e.read().decode("utf-8", errors="ignore")
            if e.code in (429, 500, 503) and attempt < 5:
                wait_s = 12 + attempt * 8
                print(f"  [retry {attempt+1}] HTTP {e.code}, sleeping {wait_s}s...")
                time.sleep(wait_s)
            else:
                raise RuntimeError(f"Gemini TTS HTTP {e.code}: {err_txt[:300]}")


def main():
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Missing GEMINI_API_KEY in environment")

    timing = json.load(open(TIMING_PATH, encoding="utf-8"))
    segments = timing["segments"]
    total_dur = float(timing["totalDuration"])

    delayed_inputs = []
    filter_parts = []

    for idx, seg in enumerate(segments):
        sid = seg["id"]
        target_start = float(seg["start"])
        target_dur = max(1.5, float(seg["end"]) - target_start)
        line = HINGLISH_TTS_LINES[sid]

        raw_wav = os.path.join(CLIPS_DIR, f"{sid}_raw.wav")
        trim_wav = os.path.join(CLIPS_DIR, f"{sid}_trim.wav")
        fit_wav = os.path.join(CLIPS_DIR, f"{sid}_fit.wav")

        if not os.path.exists(raw_wav):
            print(f"[{idx+1}/{len(segments)}] Generating Gemini TTS ({VOICE_NAME}): {sid}...")
            call_gemini_tts(line, raw_wav, api_key)
            time.sleep(2.2)

        # Strip leading/trailing silence and convert to 48kHz stereo
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", raw_wav,
                "-af", "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-42dB,areverse",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", trim_wav,
            ],
            check=True, capture_output=True,
        )
        raw_dur = get_wav_duration(trim_wav)

        # Gentle natural tempo adjustment only if needed so line fits cleanly inside visual caption window
        ratio = raw_dur / target_dur
        if ratio > 1.0:
            tempo = min(1.32, max(1.0, ratio * 1.01))
        else:
            tempo = max(0.95, min(1.0, ratio))

        print(f"  {sid}: raw={raw_dur:.2f}s -> slot={target_dur:.2f}s (atempo={tempo:.3f}) @ {target_start:.3f}s")
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", trim_wav,
                "-af", f"atempo={tempo:.4f}",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", fit_wav,
            ],
            check=True, capture_output=True,
        )
        delay_ms = int(round(target_start * 1000))
        delayed_inputs.extend(["-i", fit_wav])
        filter_parts.append(f"[{idx}:a]adelay={delay_ms}|{delay_ms}[d{idx}]")

    voice_out = os.path.join(AUDIO_DIR, "voice_clean.wav")
    edge_backup = os.path.join(AUDIO_DIR, "voice_edgetts_backup.wav")
    if os.path.exists(voice_out) and not os.path.exists(edge_backup):
        os.replace(voice_out, edge_backup)

    labels = "".join(f"[d{i}]" for i in range(len(segments)))
    fc = ";".join(filter_parts) + f";{labels}amix=inputs={len(segments)}:duration=longest:normalize=0,apad=whole_dur={total_dur}[vout]"
    subprocess.run(
        ["ffmpeg", "-y", *delayed_inputs, "-filter_complex", fc, "-map", "[vout]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", voice_out],
        check=True, capture_output=True,
    )
    print(f"DONE: Placed Gemini TTS track -> {voice_out} ({get_wav_duration(voice_out):.2f}s)")


if __name__ == "__main__":
    main()
