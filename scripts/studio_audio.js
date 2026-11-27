const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
let ffmpegStatic = 'ffmpeg';
try {
  ffmpegStatic = require('ffmpeg-static');
} catch (_) {
  ffmpegStatic = 'ffmpeg';
}

const SR = 48000;

function parseArgs(argv) {
  const out = {};
  for (let i = 2; i < argv.length; i += 2) {
    out[argv[i].replace(/^--/, '')] = argv[i + 1];
  }
  return out;
}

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

function genTick(seed = 1, freq = 1550) {
  const rand = createRng(seed);
  const n = Math.floor(0.055 * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 95);
    out[i] = (Math.sin(2 * Math.PI * freq * t) * 0.65 + (rand() * 2 - 1) * 0.35) * env * 0.9;
  }
  return out;
}

function genPop(seed = 2, f0 = 320, f1 = 780, dur = 0.09) {
  const n = Math.floor(dur * SR);
  const out = new Float32Array(n);
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const f = f0 + (f1 - f0) * Math.pow(u, 0.55);
    phase += (2 * Math.PI * f) / SR;
    const env = Math.sin(Math.min(1, u * 10) * (Math.PI / 2)) * Math.exp(-u * 6.5);
    out[i] = Math.sin(phase) * env * 0.85;
  }
  return out;
}

function genShutterClank(seed = 3) {
  const rand = createRng(seed);
  const n = Math.floor(0.36 * SR);
  const out = new Float32Array(n);
  let lp = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const envT = Math.exp(-t * 28);
    const thud = Math.sin(2 * Math.PI * (110 * Math.exp(-t * 12) + 48) * t) * Math.exp(-t * 10);
    const clang = Math.sin(2 * Math.PI * 520 * t) * 0.35 * envT + Math.sin(2 * Math.PI * 840 * t) * 0.25 * envT;
    lp = lp * 0.82 + (rand() * 2 - 1) * 0.18;
    out[i] = clamp(thud * 0.75 + clang * 0.4 + lp * envT * 0.55);
  }
  return out;
}

function genPaperSlide(seed = 4, dur = 0.28) {
  const rand = createRng(seed);
  const n = Math.floor(dur * SR);
  const out = new Float32Array(n);
  let prev = 0;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const w = rand() * 2 - 1;
    const hp = w - prev * 0.65;
    prev = w;
    out[i] = hp * Math.sin(Math.PI * u) * 0.36;
  }
  return out;
}

function genColdDrop(seed = 5) {
  const n = Math.floor(0.55 * SR);
  const out = new Float32Array(n);
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const f = 140 * Math.exp(-t * 4.5) + 42;
    phase += (2 * Math.PI * f) / SR;
    out[i] = Math.sin(phase) * Math.exp(-t * 5.2) * 0.9;
  }
  return out;
}

function genRubberStampThud(seed = 6) {
  const rand = createRng(seed);
  const n = Math.floor(0.45 * SR);
  const out = new Float32Array(n);
  let lp = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const body = Math.sin(2 * Math.PI * (96 * Math.exp(-t * 18) + 46) * t) * Math.exp(-t * 11);
    const punch = Math.sin(2 * Math.PI * 240 * t) * Math.exp(-t * 36) * 0.45;
    lp = lp * 0.75 + (rand() * 2 - 1) * 0.25;
    out[i] = clamp(body * 0.85 + punch + lp * Math.exp(-t * 45) * 0.4);
  }
  return out;
}

function genBeamSweepStereo(seed = 7, dur = 0.82) {
  const rand = createRng(seed);
  const n = Math.floor(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  let lp = 0;
  let phase = 0;
  for (let i = 0; i < n; i++) {
    const u = i / n;
    const pan = -1 + 2 * u;
    const env = Math.sin(Math.PI * u) * (0.45 + 0.55 * Math.sin(Math.PI * u));
    const toneFreq = 260 + 520 * Math.sin(Math.PI * u * 0.75);
    phase += (2 * Math.PI * toneFreq) / SR;
    lp = lp * 0.78 + (rand() * 2 - 1) * 0.22;
    const sig = clamp(Math.sin(phase) * 0.25 * env + lp * 0.35 * env);
    L[i] = sig * Math.cos(((pan + 1) * Math.PI) / 4);
    R[i] = sig * Math.sin(((pan + 1) * Math.PI) / 4);
  }
  return [L, R];
}

function genChime(seed = 8, f1 = 587.33, f2 = 880.0, dur = 0.48) {
  const n = Math.floor(dur * SR);
  const out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const att = Math.min(1, t / 0.008);
    const c1 = Math.sin(2 * Math.PI * f1 * t) * Math.exp(-t * 7);
    const c2 = Math.sin(2 * Math.PI * f2 * t) * Math.exp(-t * 9) * 0.45;
    out[i] = clamp((c1 + c2) * att * 0.65);
  }
  return out;
}

function generateBgmTrack(totalDur, resolveAtSec) {
  const totalSamples = Math.floor(totalDur * SR);
  const L = new Float32Array(totalSamples);
  const R = new Float32Array(totalSamples);

  const tensionChords = [
    [146.83, 174.61, 220.0],
    [116.54, 146.83, 174.61],
    [130.81, 164.81, 196.0],
    [110.0, 146.83, 164.81],
  ];
  const resolveChords = [
    [146.83, 185.0, 220.0, 293.66],
    [196.0, 246.94, 293.66, 392.0],
    [220.0, 277.18, 329.63, 440.0],
    [146.83, 185.0, 220.0, 293.66],
  ];

  const barDur = 2.5;
  const eighth = barDur / 8;

  for (let i = 0; i < totalSamples; i++) {
    const t = i / SR;
    const isResolved = t >= resolveAtSec;
    const chordList = isResolved ? resolveChords : tensionChords;
    const chord = chordList[Math.floor(t / barDur) % chordList.length];

    let pad = 0;
    for (let k = 0; k < chord.length; k++) {
      pad += Math.sin(2 * Math.PI * chord[k] * t + k * 0.7) * (k === 0 ? 0.32 : 0.15);
    }

    const beatPos = (t % eighth) / eighth;
    const pulseEnv = Math.exp(-beatPos * 7.5);
    const bassPulse = Math.sin(2 * Math.PI * (chord[0] * 0.5) * t) * pulseEnv * (isResolved ? 0.24 : 0.28);

    const fadeIn = Math.min(1, t / 0.4);
    const fadeOut = t > totalDur - 1.0 ? Math.max(0, (totalDur - t) / 1.0) : 1;
    const env = fadeIn * fadeOut;
    const spread = Math.sin(2 * Math.PI * 0.22 * t) * 0.08;

    L[i] = clamp((pad * 0.36 + bassPulse) * env * (1 - spread));
    R[i] = clamp((pad * 0.36 + bassPulse) * env * (1 + spread));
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

function run() {
  const args = parseArgs(process.argv);
  const timing = JSON.parse(fs.readFileSync(args.timing, 'utf8'));
  const outMasterWav = args.out;
  const audioDir = path.dirname(outMasterWav);
  const ffmpegBin = args.ffmpeg || ffmpegStatic || 'ffmpeg';

  const totalDur = timing.totalDuration || 36.0;
  const totalSamples = Math.floor(totalDur * SR);
  const segs = timing.segments || [];

  const findRole = (rolePrefix, fallbackRatio) => {
    const hit = segs.find((s) => (s.role || s.id || '').includes(rolePrefix));
    return hit ? hit.start : totalDur * fallbackRatio;
  };

  const tHook = segs[0]?.start ?? 0.25;
  const tPain = findRole('pain', 0.22);
  const tStamp = findRole('stamp', 0.44);
  const tSolution = findRole('solution', 0.56);
  const tProof2 = findRole('proof2', 0.68);
  const tProof3 = findRole('proof3', 0.76);
  const tCta = findRole('cta', 0.85);

  const sfxL = new Float32Array(totalSamples);
  const sfxR = new Float32Array(totalSamples);

  // Opening ticks synced to hook
  [0.10, 0.58, 1.06, 1.54].forEach((offset, idx) =>
    addStereo(sfxL, sfxR, Math.max(0.05, tHook - 0.15 + offset), totalSamples, genTick(10 + idx, 1650), -9, -0.2 + idx * 0.12)
  );
  addStereo(sfxL, sfxR, Math.max(0.5, tPain - 0.18), totalSamples, genShutterClank(30), -4, 0.0);
  addStereo(sfxL, sfxR, tPain + 0.12, totalSamples, genPaperSlide(40, 0.30), -10, -0.2);
  addStereo(sfxL, sfxR, tPain + 0.30, totalSamples, genPop(41, 420, 960, 0.08), -7, 0.2);
  addStereo(sfxL, sfxR, Math.max(1.0, tStamp - 0.35), totalSamples, genColdDrop(60), -7, 0.0);
  addStereo(sfxL, sfxR, tStamp, totalSamples, genRubberStampThud(71), -2, 0.0);
  addStereo(sfxL, sfxR, Math.max(2.0, tSolution - 0.25), totalSamples, genBeamSweepStereo(90, 0.80), -5);
  addStereo(sfxL, sfxR, tSolution + 0.35, totalSamples, genPop(100, 480, 1040, 0.09), -7, 0.25);
  addStereo(sfxL, sfxR, tProof2, totalSamples, genChime(101, 523.25, 783.99, 0.45), -8, 0.25);
  addStereo(sfxL, sfxR, tProof3, totalSamples, genChime(102, 587.33, 880.0, 0.48), -6, 0.2);
  addStereo(sfxL, sfxR, tCta, totalSamples, genChime(110, 659.25, 987.77, 0.55), -6, 0.0);
  [0, 0.09, 0.18, 0.27].forEach((o, idx) =>
    addStereo(sfxL, sfxR, Math.min(totalDur - 0.4, tCta + 0.45 + o), totalSamples, genTick(120 + idx, 2400), -11, 0.0)
  );

  const sfxWav = path.join(audioDir, 'sfx_stems.wav');
  const bgmWav = path.join(audioDir, 'bgm_bed.wav');
  writeWavStereo(sfxWav, sfxL, sfxR);

  const [bgmL, bgmR] = generateBgmTrack(totalDur, tSolution);
  writeWavStereo(bgmWav, bgmL, bgmR);

  execFileSync(
    ffmpegBin,
    [
      '-y',
      '-i', args.voice,
      '-i', bgmWav,
      '-i', sfxWav,
      '-filter_complex',
      [
        `[0:a]aresample=48000,highpass=f=80,acompressor=threshold=-16dB:ratio=2.5:attack=5:release=60,apad=whole_dur=${totalDur},asplit=2[v_main][v_sc]`,
        '[1:a]aresample=48000,volume=0.22[bgm_pre]',
        '[bgm_pre][v_sc]sidechaincompress=threshold=0.025:ratio=4.5:attack=15:release=260[bgm_ducked]',
        '[2:a]aresample=48000,volume=0.55[sfx_lvl]',
        '[v_main][bgm_ducked][sfx_lvl]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[master]',
      ].join(';'),
      '-map', '[master]',
      '-ar', '48000',
      '-ac', '2',
      '-c:a', 'pcm_s16le',
      outMasterWav,
    ],
    { stdio: 'pipe' }
  );

  console.log(`[StudioAudio] Mastered -14 LUFS audio track -> ${outMasterWav}`);
}

run();
