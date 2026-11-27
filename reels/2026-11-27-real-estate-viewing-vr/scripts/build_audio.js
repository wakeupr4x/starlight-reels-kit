const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const PROJ = path.resolve(__dirname, '..');
const AUDIO_DIR = path.join(PROJ, 'assets', 'audio');
const TIMING_PATH = path.join(AUDIO_DIR, 'timing.json');
const VOICE_WAV = path.join(AUDIO_DIR, 'voice_clean.wav');
const BGM_WAV = path.join(AUDIO_DIR, 'bgm_bed.wav');
const SFX_WAV = path.join(AUDIO_DIR, 'sfx_stems.wav');
const MASTER_WAV = path.join(AUDIO_DIR, 'master.wav');

const SR = 48000;

function createRng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function clamp(v, lo = -1, hi = 1) {
  return v < lo ? lo : v > hi ? hi : v;
}

function addStereo(destL, destR, startSec, totalSamples, monoOrStereo, gainDb = 0, pan = 0) {
  const startIdx = Math.round(startSec * SR);
  const gain = Math.pow(10, gainDb / 20);
  const panAngle = ((pan + 1) * Math.PI) / 4;
  const gL = gain * Math.cos(panAngle);
  const gR = gain * Math.sin(panAngle);
  const isStereo = Array.isArray(monoOrStereo);
  const srcL = isStereo ? monoOrStereo[0] : monoOrStereo;
  const srcR = isStereo ? monoOrStereo[1] : monoOrStereo;

  for (let i = 0; i < srcL.length; i++) {
    const idx = startIdx + i;
    if (idx < 0 || idx >= totalSamples) continue;
    destL[idx] += srcL[i] * (isStereo ? gain : gL);
    destR[idx] += srcR[i] * (isStereo ? gain : gR);
  }
}

function genTick(seed = 1, freq = 1850) {
  const rand = createRng(seed);
  const n = Math.floor(0.048 * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 110);
    out[i] = (Math.sin(2 * Math.PI * freq * t) * 0.65 + (rand() * 2 - 1) * 0.35) * env * 0.85;
  }
  return out;
}

function genPop(seed = 2, f0 = 360, f1 = 840, dur = 0.085) {
  const n = Math.floor(dur * SR);
  const out = new Float32Array(n);
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const f = f0 + (f1 - f0) * Math.pow(u, 0.55);
    phase += (2 * Math.PI * f) / SR;
    const env = Math.sin(Math.min(1, u * 10) * (Math.PI / 2)) * Math.exp(-u * 6.8);
    out[i] = Math.sin(phase) * env * 0.85;
  }
  return out;
}

function genColdDrop(seed = 5) {
  const n = Math.floor(0.55 * SR);
  const out = new Float32Array(n);
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const f = 135 * Math.exp(-t * 4.5) + 42;
    phase += (2 * Math.PI * f) / SR;
    out[i] = Math.sin(phase) * Math.exp(-t * 5.2) * 0.88;
  }
  return out;
}

function genGlassWipe(seed = 7, dur = 0.72) {
  const rand = createRng(seed);
  const n = Math.floor(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  let lp = 0;
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const pan = -1 + 2 * u;
    const env = Math.sin(Math.PI * u) * (0.4 + 0.6 * Math.sin(Math.PI * u));
    const f = 290 + 480 * Math.sin(Math.PI * u * 0.75);
    phase += (2 * Math.PI * f) / SR;
    lp = lp * 0.80 + (rand() * 2 - 1) * 0.20;
    const sig = clamp(Math.sin(phase) * 0.22 * env + lp * 0.34 * env);
    L[i] = sig * Math.cos(((pan + 1) * Math.PI) / 4);
    R[i] = sig * Math.sin(((pan + 1) * Math.PI) / 4);
  }
  return [L, R];
}

function genChime(seed = 8, f1 = 587.33, f2 = 880.0, dur = 0.52) {
  const n = Math.floor(dur * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const att = Math.min(1, t / 0.008);
    const c1 = Math.sin(2 * Math.PI * f1 * t) * Math.exp(-t * 6.8);
    const c2 = Math.sin(2 * Math.PI * f2 * t) * Math.exp(-t * 8.5) * 0.48;
    out[i] = clamp((c1 + c2) * att * 0.68);
  }
  return out;
}

function genShutterSnap(seed = 9) {
  const rand = createRng(seed);
  const n = Math.floor(0.22 * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const c1 = Math.sin(2 * Math.PI * 1400 * t) * Math.exp(-t * 70);
    const c2 = t > 0.04 ? Math.sin(2 * Math.PI * 980 * (t - 0.04)) * Math.exp(-(t - 0.04) * 55) : 0;
    const click = (rand() * 2 - 1) * Math.exp(-t * 45) * 0.45;
    out[i] = clamp((c1 + c2) * 0.5 + click);
  }
  return out;
}

function generateBgmTrack(totalDur) {
  const totalSamples = Math.floor(totalDur * SR);
  const L = new Float32Array(totalSamples);
  const R = new Float32Array(totalSamples);

  // Warm ambient architectural progression evolving from Tension -> Wonder -> Resolved Uplift
  const tension = [
    [146.83, 174.61, 220.0],
    [130.81, 164.81, 196.0],
  ];
  const wonder = [
    [174.61, 220.0, 261.63, 329.63], // Fmaj7
    [164.81, 196.0, 246.94, 293.66], // Em7
    [146.83, 174.61, 220.0, 329.63], // Dm9
    [196.0, 246.94, 293.66, 392.0],  // G6
  ];
  const resolve = [
    [196.0, 246.94, 293.66, 369.99], // Gmaj7
    [220.0, 277.18, 329.63, 440.0],  // A
    [146.83, 185.0, 220.0, 329.63],  // Dmaj9
  ];

  const barDur = 2.6;
  const eighth = barDur / 8;

  for (let i = 0; i < totalSamples; i++) {
    const t = i / SR;
    const chordList = t < 8.6 ? tension : t < 32.7 ? wonder : resolve;
    const chord = chordList[Math.floor(t / barDur) % chordList.length];

    let pad = 0;
    for (let k = 0; k < chord.length; k++) {
      pad += Math.sin(2 * Math.PI * chord[k] * t + k * 0.8) * (k === 0 ? 0.30 : 0.14);
    }

    // Subtle crystalline shimmer pulse during Virtual Tour (27.45s - 32.6s)
    const beatPos = (t % eighth) / eighth;
    const pulseEnv = Math.exp(-beatPos * 7.8);
    const bassFreq = chord[0] * 0.5;
    const bassPulse = Math.sin(2 * Math.PI * bassFreq * t) * pulseEnv * 0.24;

    let shimmer = 0;
    if (t >= 27.45 && t <= 32.6) {
      const shimmerNote = chord[chord.length - 1] * 2.0;
      shimmer = Math.sin(2 * Math.PI * shimmerNote * t) * Math.exp(-beatPos * 10) * 0.06;
    }

    const fadeIn = Math.min(1, t / 0.4);
    const fadeOut = t > totalDur - 1.1 ? Math.max(0, (totalDur - t) / 1.1) : 1;
    const env = fadeIn * fadeOut;
    const spread = Math.sin(2 * Math.PI * 0.24 * t) * 0.08;

    L[i] = clamp((pad * 0.36 + bassPulse + shimmer) * env * (1 - spread));
    R[i] = clamp((pad * 0.36 + bassPulse + shimmer) * env * (1 + spread));
  }
  return [L, R];
}

function writeWavStereo(filepath, left, right) {
  const n = left.length;
  const buf = Buffer.alloc(44 + n * 4);
  buf.write('RIFF', 0);
  buf.writeUInt32LE(36 + n * 4, 4);
  buf.write('WAVE', 8);
  buf.write('fmt ', 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(SR, 24);
  buf.writeUInt32LE(SR * 4, 28);
  buf.writeUInt16LE(4, 32);
  buf.writeUInt16LE(16, 34);
  buf.write('data', 36);
  buf.writeUInt32LE(n * 4, 40);

  let off = 44;
  for (let i = 0; i < n; i++) {
    buf.writeInt16LE(Math.round(clamp(left[i]) * 32767), off);
    buf.writeInt16LE(Math.round(clamp(right[i]) * 32767), off + 2);
    off += 4;
  }
  fs.writeFileSync(filepath, buf);
}

const timing = JSON.parse(fs.readFileSync(TIMING_PATH, 'utf8'));
const totalDur = timing.totalDuration;
const totalSamples = Math.floor(totalDur * SR);

const sfxL = new Float32Array(totalSamples);
const sfxR = new Float32Array(totalSamples);

// Scene 1: WhatsApp spam barrage pops + lead going cold
[0.65, 1.05, 1.45, 1.85, 2.25].forEach((t, idx) =>
  addStereo(sfxL, sfxR, t, totalSamples, genPop(10 + idx, 420 + idx * 45, 920, 0.08), -8, (idx % 2 === 0 ? -0.3 : 0.3))
);
addStereo(sfxL, sfxR, 6.80, totalSamples, genColdDrop(20), -5, 0.0);

// Scene 2: Frosted AI Chatbot reveal + Viewing Experience Link Delivery
addStereo(sfxL, sfxR, 8.60, totalSamples, genGlassWipe(30, 0.65), -6);
addStereo(sfxL, sfxR, 9.05, totalSamples, genPop(31, 380, 880, 0.09), -7, -0.2);
[14.10, 14.32, 14.54].forEach((t, idx) => addStereo(sfxL, sfxR, t, totalSamples, genTick(35 + idx, 2050), -11, 0.1));
addStereo(sfxL, sfxR, 15.10, totalSamples, genChime(39, 523.25, 783.99, 0.50), -6, 0.2);
addStereo(sfxL, sfxR, 18.55, totalSamples, genTick(40, 1400), -6, 0.0); // Pointer click "Open Link"

// Scene 3: VIP Showroom (Floor Plan -> 3D Building -> Location Advantages -> 360 VR + Evening Toggle)
addStereo(sfxL, sfxR, 19.00, totalSamples, genGlassWipe(50, 0.72), -5);
[20.60, 21.88, 22.05].forEach((t, idx) => addStereo(sfxL, sfxR, t, totalSamples, genTick(52 + idx, 1850), -10, -0.15 + idx * 0.15));
addStereo(sfxL, sfxR, 23.75, totalSamples, genChime(56, 523.25, 783.99, 0.45), -7, 0.0); // Location Advantages tab switch
[24.30, 24.90, 25.55].forEach((t, idx) => addStereo(sfxL, sfxR, t, totalSamples, genTick(62 + idx, 2100), -11, (idx - 1) * 0.25));
addStereo(sfxL, sfxR, 27.45, totalSamples, genChime(58, 587.33, 880.0, 0.55), -7, 0.0); // 360 VR Mode
addStereo(sfxL, sfxR, 30.43, totalSamples, genPop(59, 460, 980, 0.09), -8, 0.25); // Evening light toggle

// Scene 4: Midnight Obsidian Portal + Mid-Chat Q&A + Site Visit Lock
addStereo(sfxL, sfxR, 32.55, totalSamples, genGlassWipe(70, 0.75), -5);
addStereo(sfxL, sfxR, 34.75, totalSamples, genChime(71, 659.25, 987.77, 0.48), -7, -0.15); // AI Answer Reply
addStereo(sfxL, sfxR, 40.37, totalSamples, genTick(72, 1350), -6, 0.0); // Book click
addStereo(sfxL, sfxR, 40.67, totalSamples, genChime(73, 587.33, 1174.66, 0.65), -4, 0.0); // SV Confirmed!

// Scene 5: Golden Hour Balcony Reveal + Keystrokes "ESTATE" + DM Chime
addStereo(sfxL, sfxR, 42.52, totalSamples, genShutterSnap(80), -5, 0.0);
[50.19, 50.29, 50.39, 50.49, 50.59, 50.69].forEach((t, idx) =>
  addStereo(sfxL, sfxR, t, totalSamples, genTick(90 + idx, 2400), -10, 0.0)
);
addStereo(sfxL, sfxR, 51.09, totalSamples, genTick(98, 1500), -6, 0.0);
addStereo(sfxL, sfxR, 51.47, totalSamples, genChime(99, 698.46, 1046.50, 0.65), -4, 0.0);

writeWavStereo(SFX_WAV, sfxL, sfxR);
const [bgmL, bgmR] = generateBgmTrack(totalDur);
writeWavStereo(BGM_WAV, bgmL, bgmR);

execFileSync(
  'ffmpeg',
  [
    '-y',
    '-i', VOICE_WAV,
    '-i', BGM_WAV,
    '-i', SFX_WAV,
    '-filter_complex',
    [
      `[0:a]aresample=48000,highpass=f=80,acompressor=threshold=-16dB:ratio=2.5:attack=5:release=60,apad=whole_dur=${totalDur},asplit=2[v_main][v_sc]`,
      '[1:a]aresample=48000,volume=0.22[bgm_pre]',
      '[bgm_pre][v_sc]sidechaincompress=threshold=0.025:ratio=4.5:attack=15:release=260[bgm_ducked]',
      '[2:a]aresample=48000,volume=0.50[sfx_lvl]',
      '[v_main][bgm_ducked][sfx_lvl]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[master]',
    ].join(';'),
    '-map', '[master]',
    '-ar', '48000',
    '-ac', '2',
    '-c:a', 'pcm_s16le',
    MASTER_WAV,
  ],
  { stdio: 'inherit' }
);

console.log('✅ Built -14 LUFS Real Estate Master ->', MASTER_WAV);
