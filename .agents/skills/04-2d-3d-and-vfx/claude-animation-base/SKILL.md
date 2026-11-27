---
name: claude-animation-base
description: Animate characters, music videos, and hand-crafted painterly scenes in p5.js and p5.brush using the ClaudeAnimationBase starter workflow (JohnHeibel/ClaudeAnimationBase). Use when the user wants expressive 2D illustrated animation, brush-stroke textures, storyboard-driven music videos, or p5.js frame rendering.
---
# Claude Animation Base (p5.js + p5.brush)

Starter workflow (`https://github.com/JohnHeibel/ClaudeAnimationBase`) for animating expressive characters and painterly scenes in `p5.js` and `p5.brush`.

1. Storyboard first with shot-by-shot beats and timestamps.
2. Drive all joints, brush strokes, and camera pans deterministically from normalized time `t`.
3. Use fixed `randomSeed(seed)` and `noiseSeed(seed)` before `p5.brush` strokes.
4. Export deterministic PNG frames and encode to MP4 with `ffmpeg`.
