---
name: gsap-animation
description: Build smooth, choreographed timelines, easings, staggered reveals, SVG stroke animations, and scroll/time-driven motion with GreenSock GSAP (greensock/gsap-skills). Use whenever animating HTML/SVG/Canvas elements with GSAP timelines, DrawSVG/MorphSVG-style paths, or seeking paused GSAP timelines frame by frame in video renders.
---
# GSAP Animation (greensock/gsap-skills)

Choreograph smooth, expressive motion with GreenSock GSAP (`https://github.com/greensock/gsap-skills`).

* Create `const tl = gsap.timeline({ paused: true })` and seek deterministically via `tl.totalTime(t, true)`.
* Animate transforms (`x`, `y`, `scale`, `rotation`, `opacity`) and SVG `strokeDashoffset`.
* Pair `power3.out` / `expo.out` for entrances with `0.06-0.12s` staggers.
