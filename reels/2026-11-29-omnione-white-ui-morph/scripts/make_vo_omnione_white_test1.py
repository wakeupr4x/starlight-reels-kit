import urllib.request
import json
import subprocess
import re
import glob
import os
import shutil
from pathlib import Path
from faster_whisper import WhisperModel

BASE = Path(__file__).resolve().parent.parent
VO_DIR = BASE / "assets" / "audio" / "vo"
VO_DIR.mkdir(parents=True, exist_ok=True)
BAK_DIR = Path("/tmp/vo_sahu_bak")
BAK_DIR.mkdir(parents=True, exist_ok=True)

# Back up previous SAHU WAVs + timing outside workspace assets
for f in VO_DIR.glob("*"):
    if f.is_file():
        shutil.copy2(f, BAK_DIR / f.name)

# Clean 11s Hinglish+English sample cropped cleanly at pause boundary from VoiceStudio "test-1" (profile 8646e147)
REF_WAV = Path("/tmp/test1_clean11.wav")
if not REF_WAV.exists():
    subprocess.run(["curl", "-s", "http://127.0.0.1:3900/profiles/8646e147/audio", "-o", "/tmp/test1_ref.mp3"], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", "/tmp/test1_ref.mp3",
        "-ss", "0.04", "-t", "10.95",
        "-af", "highpass=f=90,apad=pad_dur=0.25",
        "-ar", "24000", "-ac", "1", str(REF_WAV),
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

REF_TEXT = (
    "क्लॉड से मैंने पूरी द्वारका कागज़ से खड़ी कर दी। Zero After Effects, and fully automated. "
    "Save this, पूरा वर्कफ़्लो बता रहा हूँ। Step one, prompts. क्लॉड को बस सीन्स के नाम दो, it writes every prompt."
)

# Anchored slot starts & morph deadlines from stage-act1.html / stage-act2.html
# so NO visual timing or layout ever breaks ("dont change anything except the voice over")
SLOTS = [
    (0.28, 6.18),   # B01
    (6.44, 12.15),  # B02
    (12.35, 19.00), # B03
    (19.23, 28.45), # B04
    (28.64, 36.45), # B05
    (36.65, 44.65), # B06
    (44.86, 52.00), # B07
    (52.18, 59.20), # B08
    (59.36, 66.35), # B09
    (66.51, 74.20), # B10
]

BEATS = [
    {
        "id": 1,
        "name": "Silent Race Hook",
        "tts": "रियल एस्टेट में एक साइलेंट रेस चल रही है। और आज, सिर्फ़ एक बेसिक सी. आर. एम., काफी नहीं रहा।",
        "display": "Real estate mein ek silent race chal rahi hai — sirf basic CRM kaafi nahi!",
        "emph": ["silent", "race", "CRM"],
        "seed": 105,
        "speed": 0.96,
    },
    {
        "id": 2,
        "name": "Siloed Tools Friction",
        "tts": "क्योंकि portals, WhatsApp, और billing सब बिखरा है। और full automation, आज एक necessity बन चुका है।",
        "display": "Portals, WhatsApp aur billing bikhra hai — automation ab necessity ban gaya!",
        "emph": ["bikhra", "necessity"],
        "seed": 205,
        "speed": 0.96,
    },
    {
        "id": 3,
        "name": "OmniOne Reveal",
        "tts": "इसी गैप को खत्म करने आया है, ऑमनी वन — Starlight का Smart Real Estate OS। एक ecosystem, six modules.",
        "display": "Isliye aaya OmniOne — Starlight ka Smart Real Estate OS, 6 Modules!",
        "emph": ["OmniOne", "6", "Modules!"],
        "seed": 305,
        "speed": 0.96,
    },
    {
        "id": 4,
        "name": "Portals Sync & 3D Tour",
        "tts": "ऑमनी वन का मतलब — ninety-nine acres, MagicBricks, और मेटा ऐड्स सीधे सिंक। और बायर को थ्री डी टूर, और ई-बुकिंग, एक पोर्टल में।",
        "display": "99acres, MagicBricks, Meta Ads sync — aur buyer ko 3D tour aur e-booking ek jagah!",
        "emph": ["3D", "e-booking"],
        "seed": 412,
        "speed": 0.90,
    },
    {
        "id": 5,
        "name": "24/7 AI Chatbot & 2s Rate",
        "tts": "साथ में twenty-four seven AI chatbot — WhatsApp या web पे, दो सेकंड में instant rate भेजकर, site visit भी schedule कर देता है।",
        "display": "WhatsApp aur Web par 2 sec mein AI instant rate aur visit schedule!",
        "emph": ["2", "sec", "schedule!"],
        "seed": 505,
        "speed": 0.95,
    },
    {
        "id": 6,
        "name": "Smart CRM & Lead Routing",
        "tts": "और सी. आर. एम. भी plain नहीं — स्मार्ट लीड राउटिंग, साइट विज़िट लॉग्स, और नेक्स्ट स्टेप्स, हर sales rep के सामने live रहते हैं।",
        "display": "CRM bhi smart — lead routing, visit logs aur next steps 100% live!",
        "emph": ["routing,", "live!"],
        "seed": 612,
        "speed": 0.94,
    },
    {
        "id": 7,
        "name": "Construction Progress & Billing",
        "tts": "यह सिर्फ़ सेल्स तक रुकता नहीं — construction progress photos, stage demand billing, और handover तक सब कुछ automated है।",
        "display": "Construction photos, stage demand billing aur handover sab automated!",
        "emph": ["Construction", "automated!"],
        "seed": 722,
        "speed": 0.96,
    },
    {
        "id": 8,
        "name": "Sales MIS & Double Deals",
        "tts": "Live revenue और channel partner एम. आई. एस. के साथ, छोटी टीम भी double deals close करती है। Zero noise.",
        "display": "Live Revenue MIS se chhoti team bhi double deals close karti hai — zero noise!",
        "emph": ["MIS", "double"],
        "seed": 814,
        "speed": 0.92,
    },
    {
        "id": 9,
        "name": "Silent Market Shift",
        "tts": "Market upgrade होने का notice नहीं देता — top builders silently, ऑमनी वन जैसे ओ. एस. पर शिफ्ट हो चुके हैं।",
        "display": "Market notice nahi deta — top builders silently OmniOne OS pe shift ho chuke!",
        "emph": ["silently", "shift"],
        "seed": 914,
        "speed": 0.92,
    },
    {
        "id": 10,
        "name": "Comment OMNIONE CTA",
        "tts": "कॉम्पिटीशन आगे निकले, उससे पहले शिफ्ट करो! कमेंट करो ऑमनी वन — पूरा ऑमनीवन O.S. डेमो लिंक, आपके D. M. इनबॉक्स में आ जाएगा।",
        "display": "Competition se pehle shift karo! Comment “OMNIONE” — Demo DM mein!",
        "emph": ["shift", "“OMNIONE”", "DM"],
        "seed": 1025,
        "speed": 0.94,
    },
]

REDO_IDS = {7, 10}

def synth_beat(b, speed_override=None):
    raw_wav = VO_DIR / f"raw-{b['id']:02d}.wav"
    clean_wav = VO_DIR / f"vo-{b['id']:02d}.wav"
    spd = speed_override if speed_override is not None else b["speed"]
    subprocess.run([
        "curl", "-s", "-X", "POST", "http://127.0.0.1:3900/generate",
        "-F", f"text={b['tts']}",
        "-F", "language=hi",
        "-F", f"ref_audio=@{REF_WAV}",
        "-F", f"ref_text={REF_TEXT}",
        "-F", f"speed={spd}",
        "-F", f"seed={b['seed']}",
        "-F", "denoise=true",
        "-o", str(raw_wav),
    ], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(raw_wav),
        "-af", "silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB,"
               "areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-40dB,areverse,"
               "silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-42dB:detection=peak",
        "-ar", "48000", "-ac", "1", str(clean_wav),
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    res = subprocess.run(["ffmpeg", "-i", str(clean_wav)], stderr=subprocess.PIPE, text=True)
    m = re.search(r"Duration:\s*([0-9:.]+)", res.stderr)
    p = m.group(1).split(":")
    dur = float(p[0]) * 3600 + float(p[1]) * 60 + float(p[2])
    return clean_wav, round(dur, 3)

print("1. Synthesizing refined beats using VoiceStudio 'test-1' (8646e147)...")
for idx, b in enumerate(BEATS):
    slot_s, slot_e = SLOTS[idx]
    max_dur = slot_e - slot_s - 0.12
    clean_wav = VO_DIR / f"vo-{b['id']:02d}.wav"
    if b["id"] in REDO_IDS or not clean_wav.exists():
        clean_wav, dur = synth_beat(b)
        if dur > max_dur:
            new_spd = round(min(1.12, b["speed"] * (dur / max_dur) * 1.02), 2)
            print(f"  Beat {b['id']:02d} dur {dur:.2f}s > slot {max_dur:.2f}s -> nudging speed {b['speed']} -> {new_spd}")
            clean_wav, dur = synth_beat(b, speed_override=new_spd)
    else:
        res = subprocess.run(["ffmpeg", "-i", str(clean_wav)], stderr=subprocess.PIPE, text=True)
        m = re.search(r"Duration:\s*([0-9:.]+)", res.stderr)
        p = m.group(1).split(":")
        dur = round(float(p[0]) * 3600 + float(p[1]) * 60 + float(p[2]), 3)
    b["wav"] = clean_wav.name
    b["dur"] = dur
    print(f"  Beat {b['id']:02d} ({b['name']}): {dur:.2f}s / max {max_dur:.2f}s")

print("\n2. Checking every pronounced word with faster-whisper-large-v3-turbo...")
snap = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--deepdml--faster-whisper-large-v3-turbo-ct2/snapshots/*"))[0]
model = WhisperModel(snap, device="cpu", compute_type="int8")

timing_beats = []
for idx, b in enumerate(BEATS):
    wav_p = str(VO_DIR / b["wav"])
    segs, _ = model.transcribe(wav_p, word_timestamps=True, language="hi")
    asr_words = []
    heard_str = []
    for s in segs:
        heard_str.append(s.text.strip())
        for w in (s.words or []):
            asr_words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})

    disp_tokens = b["display"].split()
    t0 = SLOTS[idx][0]
    mapped = []
    if asr_words:
        tot_s = asr_words[0]["s"]
        tot_e = asr_words[-1]["e"]
        span = max(0.5, tot_e - tot_s)
        weights = [max(2, len(re.sub(r"[^a-zA-Z0-9₹%]", "", tok))) for tok in disp_tokens]
        w_sum = sum(weights)
        acc = 0.0
        for tok, wt in zip(disp_tokens, weights):
            ws = round(tot_s + (acc / w_sum) * span, 3)
            acc += wt
            we = round(tot_s + (acc / w_sum) * span, 3)
            is_emph = any(tok.strip("—!,.") == e.strip("—!,.") for e in b["emph"])
            mapped.append({"word": tok, "start": ws, "end": we, "emph": is_emph})

    timing_beats.append({
        "id": b["id"],
        "name": b["name"],
        "wav": b["wav"],
        "start": t0,
        "dur": b["dur"],
        "end": round(t0 + b["dur"], 3),
        "display": b["display"],
        "heard": " ".join(heard_str),
        "asr_words": asr_words,
        "words": mapped,
    })
    print(f"  Beat {b['id']:02d} [{t0:5.2f}..{t0+b['dur']:5.2f}s] HEARD: {' '.join(heard_str)}")

out_json = {"voice": "test-1 (8646e147, clean11 ref, ~0.95x)", "total_duration": 75.14, "beats": timing_beats}
(VO_DIR / "timing.json").write_text(json.dumps(out_json, indent=2, ensure_ascii=False))
print("\nDone! Updated timing.json keeping exact 75.14s reel slots.")
