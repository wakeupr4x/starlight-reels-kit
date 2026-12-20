# Quantly Product Media & Process Asset Library (`quantly.starlight-india.com`)

Complete organized library of **72 high-resolution PNG screenshots** + **4 compiled MP4 showcase/process clips** captured from both the public site and authenticated workspace (`VILLA PDF` & `Test Villa` projects). *(The website itself contains `0` native `<video>` files.)*

## Directory Structure

```text
assets/product-media/quantly/
├── public_captures/   (18 × 1440×900 PNG) — Hero Model/Drawing, Sample BOQ, Steps 01–04, Takeoff tabs, Team photo, FAQ, Campaign pages, Demo Request 3D split
├── app_workspace/     (7  × 1920×1080 PNG) — Projects, Portfolio, CPWD DSR 2023 Rates, Team, Billing, Help, Account
├── app_villa_pdf/     (25 × 1920×1080 PNG) — Guided tour, Drawings & analysis, Comments, Decision history, Takeoff manual tools, Building cross-sheet graph, Review summary / Item-by-item / Walls filter / 196% zoom / Wall group expanded / Rules / Item inspector / Shortcuts / Other 575% zoom, BOQ summary / Excel comparison / Grand total / Inline edit / Add item modal / Traceability IS 1200 panel / Export bar, Materials schedule, Site planned vs actual
├── app_3d_model/      (17 × 1920×1080 PNG) — Default 3D estimate, Stages 1–5 (Plinth → Masonry → Doors/Windows → Plaster/Paint/Flooring → Roof slab), Masonry drilldown, Element selected, 8 sequential orbit angles (`orbit_01..08.png`), Zoomed close-up
├── app_test_villa/    (5  × 1920×1080 PNG) — Multi-sheet DXF project (`Drawings`, `Takeoff` uncalibrated, `Building`, `Review`, empty `3D`)
└── videos/            (4  × H.264 30fps MP4) — Ready-to-drop process & turntable clips compiled from crisp captures
```

## Compiled Process Videos (`videos/`)
1. `quantly_3d_orbit_showcase.mp4` — `6.20s`, `1920×1080`, `1.12 MB` (8-angle 3D turntable + close-up)
2. `quantly_3d_construction_stages.mp4` — `9.10s`, `1920×1080`, `0.62 MB` (Stages 1→5 + Masonry drilldown + element select)
3. `quantly_full_workflow_walkthrough.mp4` — `19.93s`, `1920×1080`, `2.94 MB` (End-to-end `VILLA PDF` SaaS workflow)
4. `quantly_public_landing_demo.mp4` — `14.10s`, `1440×900`, `2.11 MB` (Hero Model↔Drawing, Sample BOQ, Steps 01–04, Takeoff tabs)

## Raw Static Assets Found on Public Site
- `https://quantly.starlight-india.com/landing/villa.webp` (`1200×800`)
- `https://quantly.starlight-india.com/landing/team.webp` (`800×800`)
- `https://quantly.starlight-india.com/quantly-mark.svg` (Vector mark)

## Live Production Note Spotted During Capture (For Dev Team)
- On `/takeoff`, `/review`, and BOQ `Trace` drawer (`VILLA PDF`), `https://quantly.starlight-india.com/assets/pdf.worker.min-yatZIOMy.mjs` fails to load as an ES module (served with `text/plain` MIME instead of `text/javascript`), causing the raster PDF backdrop behind the pink vector overlays to appear blank/show the worker error text. Vector highlights, calculations, BOQ tables, and the WebGL 3D estimate model all render cleanly.
