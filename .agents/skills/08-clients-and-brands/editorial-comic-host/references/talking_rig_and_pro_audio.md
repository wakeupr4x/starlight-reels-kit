# Talking Pixar Host Mouth Rig & Executive Non-Cartoon SFX Guide

Approved production specification distilled from the Starlight **Propel AI Sales Agent** sprint (`starlight-propel-v1-heavy.mp4` & `starlight-propel-v5-heavy.mp4`).

---

## 1. Realistic Talking Chin/Lip Patch Rig (No Cartoon Rectangles)

Instead of drawing flat vector ovals over a realistic 3D/Pixar host portrait:

1. **Exact Coordinate Calibration:** Crop a small grid over the lower face of both pose PNGs (`896×1200`) to confirm the lip parting curve (`x=376..504, y=406..462`).
2. **Feathered Native Chin Patch (`ffmpeg geq`):** Extract `chin_think.png` and `chin_point.png` directly from `host_think.png` / `host_point.png` with a curved parabolic alpha feather along the top lip line:
   ```bash
   ffmpeg -y -i host_think.png \
     -vf "crop=128:56:376:406,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1,max(0,(Y-(6+5*(1-pow((X-64)/52,2))))/3.5))*min(1,max(0,(56-Y)/10))*min(1,max(0,(X-6)/12))*min(1,max(0,(122-X)/12))'" \
     assets/images/chin_think.png
   ```
3. **30 fps Speech RMS Envelope (`assets/js/vo_env.js`):** Compute per-frame RMS amplitude from `voice_clean.wav` (noise-gate `< 0.04 -> 0`, smoothed across adjacent frames) so pauses remain `0.0` (chin patch transparent, natural closed smile untouched) and vowels translate `#chin-think` / `#chin-point` down by `0..3.9px` while revealing `#mouth-cavity` (`scaleY(0.2..0.96)`, dark plum interior + muted warm-ivory upper teeth `#DECFC4` blurred `0.45px`—never raw `#FFFFFF`).

---

## 2. Executive Non-Cartoon SFX Synthesis (`48 kHz` Stdlib + FFmpeg)

Keep sound design understated, crisp, and Apple/Stripe-grade:

- `sub_drop.wav`: `88 Hz -> 34 Hz` smooth sine sweep for polarity wipes.
- `air_whoosh.wav`: Smooth pink noise envelope swept via lowpass coefficient (`0.46s`).
- `ui_tap.wav`: `22 ms` damped dual-sine (`1150 Hz + 2400 Hz`) tactile tap.
- `soft_alert.wav`: Muted minor-third felt alert (`392 Hz -> 311.1 Hz`) for friction/error states (never comical horns/boings).
- `lock_detent.wav`: Double crisp biometric detent (`1650 Hz + 920 Hz`) for governance lock snaps.
- `glass_chord.wav`: Airy `Cmaj9` pad swell (`1.25s`) for core reveals & CTA finale.
- Filter all SFX buses (`lowpass=f=5200`) and BGM (`highpass=f=60, lowpass=f=3600`), sidechain-duck under `voice_clean.wav`, and two-pass `loudnorm` to **`-14.0 LUFS` (`TP <= -1.5 dBFS`)**.
