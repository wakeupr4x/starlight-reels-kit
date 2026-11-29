import json
import subprocess
import wave
from pathlib import Path
import numpy as np

SR = 48000
BASE = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE / "assets" / "audio"
VO_DIR = AUDIO_DIR / "vo"
SFX_DIR = AUDIO_DIR / "real_sfx"

SYS_SOUNDS = Path("/System/Library/Sounds")
IMOVIE_SFX = Path("/Applications/iMovie.app/Contents/Resources/iMovie Sound Effects")
ILIFE_SFX = Path("/Applications/iMovie.app/Contents/Resources/iLife Sound Effects")

with open(VO_DIR / "timing.json") as f:
    timing = json.load(f)

DUR = timing["total_duration"]
N = int(np.ceil(DUR * SR))


def load_slice(path, start=0.0, dur=None, gain_db=0.0, speed=1.0, fade_in=0.012, fade_out=0.035, lo=None, hi=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(path)]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    af = []
    if abs(speed - 1.0) > 1e-3:
        af.append(f"asetrate={int(SR * speed)},aresample={SR}")
    if lo is not None:
        af.append(f"highpass=f={lo}")
    if hi is not None:
        af.append(f"lowpass=f={hi}")
    if af:
        cmd += ["-af", ",".join(af)]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    arr = np.frombuffer(raw, dtype=np.float32).copy().reshape(-1, 2)
    if len(arr) == 0:
        return arr
    pk = float(np.max(np.abs(arr)))
    if pk > 1e-5:
        arr *= 0.89 / pk
    arr *= 10.0 ** (gain_db / 20.0)
    fi = min(len(arr) // 3, int(fade_in * SR))
    fo = min(len(arr) // 2, int(fade_out * SR))
    if fi > 1:
        arr[:fi] *= np.linspace(0.0, 1.0, fi)[:, None]
    if fo > 1:
        arr[-fo:] *= np.linspace(1.0, 0.0, fo)[:, None]
    return arr


def place(bus, clip, t_sec, align="start"):
    if len(clip) == 0:
        return
    i0 = int(round(t_sec * SR))
    if align == "end":
        i0 -= len(clip)
    elif align == "center":
        i0 -= len(clip) // 2
    s0 = max(0, -i0)
    d0 = max(0, i0)
    ln = min(len(clip) - s0, N - d0)
    if ln > 0:
        bus[d0 : d0 + ln] += clip[s0 : s0 + ln]


def write_wav_stereo(path, arr):
    arr = np.clip(arr, -1.0, 1.0)
    pcm = (arr * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


print("1. Building chill minimalist groove bed (Chelsea Loft Long.caf) across", DUR, "s...")
music = np.zeros((N, 2), dtype=np.float32)
bed_path = ILIFE_SFX / "Jingles/Chelsea Loft Long.caf"
# Chelsea Loft Long is 36.8s; loop seamlessly with 1.4s warm crossfade every ~34.5s
t_cur = 0.0
loop_idx = 0
while t_cur < DUR:
    src_start = 0.0 if loop_idx == 0 else 1.2
    seg_len = min(35.0 if loop_idx == 0 else 33.8, DUR - t_cur + 1.4)
    seg = load_slice(bed_path, start=src_start, dur=seg_len, gain_db=-13.0, fade_in=1.2 if loop_idx > 0 else 0.12, fade_out=1.4, hi=6800)
    place(music, seg, t_cur)
    t_cur += (33.6 if loop_idx == 0 else 32.4)
    loop_idx += 1

fo_n = int(1.8 * SR)
music[-fo_n:] *= np.linspace(1.0, 0.0, fo_n)[:, None]
write_wav_stereo(AUDIO_DIR / "music.wav", music)


def find_asr_t(beat_dict, substr, default_off=1.0):
    for w in beat_dict.get("asr_words", []):
        if substr.lower() in w["w"].lower():
            return float(w["s"])
    return default_off


print("2. Layering crisp modern macOS/iOS UI SFX synced directly to VO timing...")
sfx = np.zeros((N, 2), dtype=np.float32)
b = timing["beats"]

# Beat 01: Soft UI split pop + silent race rise + Basic CRM dull thud/tink
b1 = b[0]["start"]
place(sfx, load_slice(SYS_SOUNDS / "Pop.aiff", gain_db=-12.0), b1 + 0.08)
place(sfx, load_slice(SFX_DIR / "whoosh-short.mp3", gain_db=-15.0, hi=5500), b1 + find_asr_t(b[0], "रेस", 1.5))
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-14.0, speed=0.82), b1 + find_asr_t(b[0], "काफी", 4.2))

# Beat 02: 3 App cards fan ticks + Rainbow Slider lock onto 03 NECESSITY
b2 = b[1]["start"]
place(sfx, load_slice(SYS_SOUNDS / "Morse.aiff", gain_db=-13.5), b2 + 0.15)
place(sfx, load_slice(SYS_SOUNDS / "Morse.aiff", gain_db=-13.5, speed=1.08), b2 + find_asr_t(b[1], "वाटसाप", 0.9))
place(sfx, load_slice(SYS_SOUNDS / "Morse.aiff", gain_db=-13.5, speed=1.15), b2 + find_asr_t(b[1], "बिलिंग", 1.5))
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-13.0), b2 + find_asr_t(b[1], "नेसेसिटी", 3.9))

# Beat 03: Slider expands into OmniOne Hub + 6 modules cascade pop
b3 = b[2]["start"]
place(sfx, load_slice(SFX_DIR / "whoosh-short.mp3", gain_db=-15.5, hi=5000), b3 - 0.12)
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-11.5), b3 + find_asr_t(b[2], "Omni", 1.6))
t_mods = find_asr_t(b[2], "modules", 5.2) - 0.55
for k in range(4):
    place(sfx, load_slice(SYS_SOUNDS / "Pop.aiff", gain_db=-14.5, speed=0.95 + k * 0.08), b3 + t_mods + k * 0.16)

# Beat 04: Portal sync ticks (99acres / MagicBricks / Meta Ads) + 3D Tour frame expand + e-Book click
b4 = b[3]["start"]
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-13.5), b4 + find_asr_t(b[3], "99", 1.4))
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-13.5, speed=1.08), b4 + find_asr_t(b[3], "magic", 2.6))
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-13.5, speed=1.16), b4 + find_asr_t(b[3], "meta", 3.4))
place(sfx, load_slice(SFX_DIR / "whoosh-short.mp3", gain_db=-15.0, hi=6000), b4 + find_asr_t(b[3], "3D", 5.8) - 0.15)
place(sfx, load_slice(SFX_DIR / "click.mp3", gain_db=-11.5), b4 + find_asr_t(b[3], "booking", 7.2))
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-12.5), b4 + find_asr_t(b[3], "booking", 7.2) + 0.12)

# Beat 05: Live Mobile WhatsApp Chat (Incoming msg -> 2s Rate Pop -> Calendar Slot Locked)
b5 = b[4]["start"]
place(sfx, load_slice(SFX_DIR / "notification.mp3", gain_db=-12.0), b5 + find_asr_t(b[4], "WhatsApp", 2.0) - 0.15)
place(sfx, load_slice(SYS_SOUNDS / "Pop.aiff", gain_db=-12.0), b5 + find_asr_t(b[4], "इंस्टेंट", 4.1))
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-11.0), b5 + find_asr_t(b[4], "शेड", 5.8))

# Beat 06: Anchored Step 1 -> Step 2 -> Step 3 rising progression ticks
b6 = b[5]["start"]
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-12.5, speed=0.92), b6 + find_asr_t(b[5], "राउटिंग", 2.4))
place(sfx, load_slice(SYS_SOUNDS / "Tink.aiff", gain_db=-12.5, speed=1.06), b6 + find_asr_t(b[5], "लॉग्स", 3.8))
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-12.0, speed=1.12), b6 + find_asr_t(b[5], "नेक्स्ट", 4.8))

# Beat 07: Construction Camera Shutter + Stage Demand UI Toggle + Handover Chime
b7 = b[6]["start"]
place(sfx, load_slice(ILIFE_SFX / "Foley/Camera Shutter.caf", start=0.0, dur=0.45, gain_db=-11.5), b7 + find_asr_t(b[6], "photos", 2.6))
place(sfx, load_slice(SFX_DIR / "click-soft.mp3", gain_db=-12.5), b7 + find_asr_t(b[6], "billing", 4.3))
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-12.0), b7 + find_asr_t(b[6], "automated", 5.9))

# Beat 08: Donut + Isometric Stack UI pops + 2.0x Bar surge chime
b8 = b[7]["start"]
place(sfx, load_slice(SYS_SOUNDS / "Pop.aiff", gain_db=-13.0), b8 + 0.40)
place(sfx, load_slice(SFX_DIR / "whoosh-short.mp3", gain_db=-15.0, hi=5500), b8 + find_asr_t(b[7], "डबल", 3.6) - 0.15)
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-12.0), b8 + find_asr_t(b[7], "क्लोज", 4.3))

# Beat 09: 12fps stepped window tiles + Horizon Overtake slide
b9 = b[8]["start"]
for k in range(4):
    place(sfx, load_slice(SYS_SOUNDS / "Morse.aiff", gain_db=-14.5, speed=0.95 + k * 0.08), b9 + 0.65 + k * 0.35)
place(sfx, load_slice(SFX_DIR / "whoosh-short.mp3", gain_db=-14.5, hi=6000), b9 + find_asr_t(b[8], "शिफ्ट", 5.2) - 0.25)

# Beat 10: OMNIONE smooth typewriter + Button click + Bento lid open shimmer
b10 = b[9]["start"]
t_com = find_asr_t(b[9], "OmniOne", 3.6) - 0.25
place(sfx, load_slice(IMOVIE_SFX / "Typewriter Electric.mp3", start=0.05, dur=1.05, gain_db=-13.5, lo=320), b10 + t_com)
place(sfx, load_slice(SFX_DIR / "click.mp3", gain_db=-10.5), b10 + t_com + 1.15)
place(sfx, load_slice(SYS_SOUNDS / "Glass.aiff", gain_db=-10.5), b10 + t_com + 1.45)
place(sfx, load_slice(SFX_DIR / "sparkle.mp3", gain_db=-13.5), b10 + t_com + 1.55)

write_wav_stereo(AUDIO_DIR / "sfx.wav", sfx)

print("3. Mixing Clear SAHU Voice (0.98x) + Ducked Chill Beat + UI SFX -> -14 LUFS master.wav...")
inputs = [
    "-i", str(AUDIO_DIR / "music.wav"),
    "-i", str(AUDIO_DIR / "sfx.wav"),
]
filters = []
vo_labels = []
for idx, bt in enumerate(b):
    in_i = idx + 2
    inputs.extend(["-i", str(VO_DIR / bt["wav"])])
    ms = int(round(bt["start"] * 1000))
    lbl = f"vo{idx+1}"
    filters.append(
        f"[{in_i}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,"
        f"highpass=f=85,equalizer=f=240:t=q:w=1.2:g=1.6,equalizer=f=3500:t=q:w=1.3:g=2.2,"
        f"acompressor=threshold=-18dB:ratio=2.2:attack=10:release=85:makeup=2,"
        f"adelay={ms}|{ms},volume=1.58[{lbl}]"
    )
    vo_labels.append(f"[{lbl}]")

filters.append(f"{''.join(vo_labels)}amix=inputs={len(vo_labels)}:normalize=0,asplit=2[vo_main][vo_sc]")
filters.append("[0:a][vo_sc]sidechaincompress=threshold=0.020:ratio=5.0:attack=18:release=280[mus_duck]")
filters.append("[1:a]volume=0.92[sfx_lvl]")
filters.append("[mus_duck][sfx_lvl][vo_main]amix=inputs=3:normalize=0[mix]")
filters.append(f"[mix]atrim=0:{DUR:.3f},alimiter=limit=0.92,loudnorm=I=-14:TP=-1.0:LRA=8[out]")

out_master = AUDIO_DIR / "master.wav"
subprocess.run([
    "ffmpeg", "-y", *inputs,
    "-filter_complex", ";".join(filters),
    "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
    str(out_master),
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

res = subprocess.run(["ffmpeg", "-i", str(out_master), "-af", "ebur128=peak=true", "-f", "null", "-"], stderr=subprocess.PIPE, text=True)
for line in res.stderr.splitlines():
    if any(k in line for k in ["Duration:", "Integrated loudness:", "I:", "LRA:", "Peak:"]):
        print(" ", line.strip())
print("White UI Master Audio Ready:", out_master)
