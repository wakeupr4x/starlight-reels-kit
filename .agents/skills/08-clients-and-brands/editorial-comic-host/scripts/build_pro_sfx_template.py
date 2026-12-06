import json
import math
import os
import random
import struct
import subprocess
import wave

PROJ = "/Users/pushkarverma/Vibe EDIT/propel_comic_host_reel"
REAL_SFX = "/Users/pushkarverma/Vibe EDIT/omnione_white_reel/assets/audio/real_sfx"
SYN_SFX = f"{PROJ}/assets/audio/pro_sfx"
JINGLE = "/Applications/iMovie.app/Contents/Resources/iLife Sound Effects/Jingles/Breakbeat Long.caf"

VOICE = f"{PROJ}/assets/audio/voice_clean.wav"
SFX_MIX = f"{PROJ}/assets/audio/sfx_bus.wav"
BGM_BUS = f"{PROJ}/assets/audio/bgm_bus.wav"
RAW_MASTER = f"{PROJ}/assets/audio/master_raw.wav"
MASTER = f"{PROJ}/assets/audio/master.wav"
DUR = 51.72
SR = 48000

os.makedirs(SYN_SFX, exist_ok=True)


def write_wav(path, samples):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        packed = b"".join(
            struct.pack("<h", max(-32767, min(32767, int(s * 32767.0))))
            for s in samples
        )
        w.writeframes(packed)


def gen_pro_sfx():
    # 1. Clean Cinema Sub Drop (88Hz -> 36Hz smooth transient)
    n = int(0.48 * SR)
    sub = []
    phase = 0.0
    for i in range(n):
        t = i / SR
        freq = 88.0 * math.exp(-t * 4.5) + 34.0
        phase += 2.0 * math.pi * freq / SR
        env = min(1.0, t / 0.008) * math.exp(-t * 7.5)
        sub.append(0.85 * env * math.sin(phase))
    write_wav(f"{SYN_SFX}/sub_drop.wav", sub)

    # 2. Velvety Studio Air Whoosh (smooth pink noise with sweeping lowpass envelope)
    n = int(0.46 * SR)
    random.seed(42)
    b0 = b1 = b2 = lp = 0.0
    whoosh = []
    for i in range(n):
        t = i / SR
        u = t / 0.46
        env = math.sin(math.pi * u) ** 1.6
        w = random.uniform(-1.0, 1.0)
        b0 = 0.997 * b0 + w * 0.029
        b1 = 0.985 * b1 + w * 0.032
        b2 = 0.950 * b2 + w * 0.048
        pink = b0 + b1 + b2 + w * 0.14
        alpha = 0.05 + 0.14 * math.sin(math.pi * u)
        lp = lp + alpha * (pink - lp)
        whoosh.append(0.65 * env * lp)
    write_wav(f"{SYN_SFX}/air_whoosh.wav", whoosh)

    # 3. Crisp Glass/Haptic UI Tap (clean woody/glass click, no boing)
    n = int(0.08 * SR)
    tap = []
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 72.0)
        s = math.sin(2 * math.pi * 1150.0 * t) * 0.55 + math.sin(2 * math.pi * 2400.0 * t) * 0.25
        tap.append(0.75 * env * s)
    write_wav(f"{SYN_SFX}/ui_tap.wav", tap)

    # 4. Understated Enterprise Error Alert (muted felt minor third down, zero cartoon horn)
    n = int(0.32 * SR)
    err = []
    for i in range(n):
        t = i / SR
        if t < 0.13:
            env = min(1.0, t / 0.006) * math.exp(-t * 18.0)
            s = math.sin(2 * math.pi * 392.0 * t)
        else:
            tt = t - 0.13
            env = min(1.0, tt / 0.006) * math.exp(-tt * 14.0)
            s = math.sin(2 * math.pi * 311.1 * tt)
        err.append(0.45 * env * s)
    write_wav(f"{SYN_SFX}/soft_alert.wav", err)

    # 5. Precision Biometric/Vault Lock Click (clean metallic double detent)
    n = int(0.18 * SR)
    lock = []
    for i in range(n):
        t = i / SR
        s = 0.0
        for dt, freq, dec in [(0.0, 1650.0, 120.0), (0.048, 920.0, 65.0)]:
            if t >= dt:
                tt = t - dt
                s += 0.65 * math.exp(-tt * dec) * math.sin(2 * math.pi * freq * tt)
        lock.append(max(-0.95, min(0.95, s)))
    write_wav(f"{SYN_SFX}/lock_detent.wav", lock)

    # 6. Executive Warm Glass Chord Swell (for Propel core & Finale CTA)
    n = int(1.25 * SR)
    chord = []
    freqs = [261.63, 329.63, 392.00, 493.88, 587.33]  # Cmaj9 airy pad
    for i in range(n):
        t = i / SR
        env = min(1.0, t / 0.18) * math.exp(-t * 2.2)
        s = sum(math.sin(2 * math.pi * f * t) for f in freqs) / len(freqs)
        chord.append(0.55 * env * s)
    write_wav(f"{SYN_SFX}/glass_chord.wav", chord)


gen_pro_sfx()

SUB = f"{SYN_SFX}/sub_drop.wav"
WHOOSH = f"{SYN_SFX}/air_whoosh.wav"
TAP = f"{SYN_SFX}/ui_tap.wav"
ERR = f"{SYN_SFX}/soft_alert.wav"
LOCK = f"{SYN_SFX}/lock_detent.wav"
CHORD = f"{SYN_SFX}/glass_chord.wav"
SOFT_CLICK = f"{REAL_SFX}/click-soft.mp3"
PING = f"{REAL_SFX}/ping.mp3"
CLEAN_WHOOSH = f"{REAL_SFX}/whoosh-short.mp3"

# Strict zero-cartoon executive SaaS SFX timeline synced to visuals & VO
cues = [
    # Beat 1 (0.00 - 6.88s): Legacy chatbot thread & static dead-end
    (0.10, WHOOSH, -10, None),
    (0.70, TAP, -7, None),
    (1.65, SOFT_CLICK, -9, None),
    (2.40, ERR, -8, None),
    (3.40, TAP, -9, None),
    (4.35, SOFT_CLICK, -8, None),
    (5.50, ERR, -12, None),

    # Transition 1 -> Beat 2 (6.88s): Smooth matte sweep + sub impact + RAG ignition chord
    (6.72, WHOOSH, -6, None),
    (6.88, SUB, -7, None),
    (7.20, TAP, -8, None),
    (7.75, TAP, -9, None),
    (8.30, TAP, -9, None),
    (8.60, CHORD, -8, None),
    (8.85, TAP, -9, None),
    (11.10, PING, -10, None),
    (11.95, PING, -10, None),

    # Transition 2 -> Beat 3 (15.12s): Clean UI sweep + Intent extraction chips + Architectural Blueprint + Route
    (14.96, WHOOSH, -6, None),
    (15.12, SUB, -8, None),
    (16.60, TAP, -7, None),
    (17.48, TAP, -7, None),
    (18.36, TAP, -7, None),
    (19.60, CLEAN_WHOOSH, -10, None),
    (20.15, LOCK, -9, None),
    (21.40, PING, -10, None),
    (22.80, CHORD, -10, None),

    # Transition 3 -> Beat 4 (26.00s): Dual Security Architecture — RBAC & AI Retrieval Shield
    (25.84, WHOOSH, -6, None),
    (26.00, SUB, -7, None),
    (27.55, LOCK, -6, None),
    (28.20, TAP, -8, None),
    (28.92, TAP, -8, None),
    (29.64, TAP, -8, None),
    (30.35, LOCK, -7, None),
    (31.40, PING, -9, None),
    (32.35, SOFT_CLICK, -9, None),

    # Transition 4 -> Beat 5 (34.60s): Context Handoff -> Zero Restart Conduit -> Sales Team
    (34.44, WHOOSH, -6, None),
    (34.60, SUB, -8, None),
    (35.70, TAP, -8, None),
    (36.35, TAP, -8, None),
    (37.00, TAP, -8, None),
    (37.65, CLEAN_WHOOSH, -9, None),
    (38.80, PING, -9, None),
    (40.10, CHORD, -11, None),

    # Transition 5 -> Beat 6 (43.54s): Signal Red Executive CTA Finale
    (43.38, WHOOSH, -5, None),
    (43.54, SUB, -6, None),
    (44.00, CHORD, -7, None),
    (45.20, TAP, -10, None),
    (48.80, PING, -12, None),
]

inputs = []
f_parts = []
for i, (t, path, db, cut) in enumerate(cues):
    inputs += ["-i", path]
    ms = int(round(t * 1000))
    trim_f = f"atrim=0:{cut}," if cut else ""
    f_parts.append(
        f"[{i}:a]{trim_f}aformat=sample_rates=48000:channel_layouts=stereo,"
        f"lowpass=f=5200,volume={db}dB,adelay={ms}|{ms},apad=whole_dur={DUR}[s{i}]"
    )

s_tags = "".join(f"[s{i}]" for i in range(len(cues)))
f_parts.append(f"{s_tags}amix=inputs={len(cues)}:normalize=0:dropout_transition=0[sfx]")
subprocess.run(
    ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(f_parts), "-map", "[sfx]", "-t", f"{DUR}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", SFX_MIX],
    check=True, capture_output=True
)
print(f"Built executive sfx_bus.wav ({len(cues)} clean pro cues)")

# Sleek muted corporate beat bed (filtered warm)
subprocess.run([
    "ffmpeg", "-y", "-stream_loop", "-1", "-i", JINGLE,
    "-t", f"{DUR}",
    "-af", f"aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=60,lowpass=f=3600,volume=-16dB,afade=t=in:d=0.6,afade=t=out:st={DUR-1.6:.2f}:d=1.6",
    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", BGM_BUS
], check=True, capture_output=True)

# Sidechain ducking BGM + crystal-clear VO + matte pro SFX
subprocess.run([
    "ffmpeg", "-y", "-i", VOICE, "-i", BGM_BUS, "-i", SFX_MIX,
    "-filter_complex",
    "[0:a]highpass=f=85,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120[vo_sc];"
    "[vo_sc]asplit=2[vo_main][vo_key];"
    "[1:a][vo_key]sidechaincompress=threshold=0.018:ratio=4.5:attack=18:release=260[bgm_ducked];"
    "[vo_main][bgm_ducked][2:a]amix=inputs=3:normalize=0:dropout_transition=0[mix]",
    "-map", "[mix]", "-t", f"{DUR}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", RAW_MASTER
], check=True, capture_output=True)

# Master strictly to -14.0 LUFS / -1.5 dBFS
p1 = subprocess.run(["ffmpeg", "-i", RAW_MASTER, "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=6:print_format=json", "-f", "null", "-"], text=True, capture_output=True)
stats = json.loads(p1.stderr[p1.stderr.rfind("{"):p1.stderr.rfind("}")+1])
subprocess.run([
    "ffmpeg", "-y", "-i", RAW_MASTER,
    "-af", f"loudnorm=I=-14.0:TP=-1.5:LRA=6:measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true",
    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", MASTER
], check=True, capture_output=True)

chk = subprocess.run(["ffmpeg", "-i", MASTER, "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], text=True, capture_output=True).stderr
fs = json.loads(chk[chk.rfind("{"):chk.rfind("}")+1])
print(f"Mastered Pro Audio -> {fs['input_i']} LUFS | TP: {fs['input_tp']} dBFS | LRA: {fs['input_lra']} LU")
