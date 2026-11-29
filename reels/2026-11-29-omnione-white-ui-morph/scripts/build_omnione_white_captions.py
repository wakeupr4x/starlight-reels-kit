import json
import html
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
with open(BASE / "assets" / "audio" / "vo" / "timing.json") as f:
    timing = json.load(f)

DUR = timing["total_duration"]

# Build natural 1-to-2-line caption chunks with zero 1-2 word orphan fragments
chunks = []
for bt in timing["beats"]:
    bs = bt["start"]
    words = bt["words"]
    cur = []
    n = len(words)
    for idx, w in enumerate(words):
        ws = round(bs + w["start"], 3)
        we = round(bs + w["end"], 3)
        cur.append({"text": w["word"], "start": ws, "end": we, "emph": w.get("emph", False)})
        rem = n - 1 - idx
        has_punct = w["word"][-1] in ".!?:;—"
        next_gap = (words[idx + 1]["start"] - w["end"]) if idx + 1 < n else 9.9
        # Prevent splitting number/acronym pairs like "3D | tour", "2 | sec", "OmniOne | OS" across caption transitions
        pair_locked = w["word"].strip("—!,.") in ("3D", "2", "6", "OmniOne", "DM", "Sales", "silent", "double", "basic")
        if rem == 0 or (not pair_locked and (len(cur) >= 5 or ((has_punct or next_gap >= 0.30) and len(cur) >= 3)) and rem >= 3):
            chunks.append({"beat": bt["id"], "words": cur})
            cur = []
    if cur:
        chunks.append({"beat": bt["id"], "words": cur})

out_chunks = []
for i, ch in enumerate(chunks):
    gs = max(0.05, round(ch["words"][0]["start"] - 0.05, 3))
    nxt = round(chunks[i + 1]["words"][0]["start"] - 0.05, 3) if i + 1 < len(chunks) else round(DUR - 0.12, 3)
    ge = round(min(nxt, ch["words"][-1]["end"] + 0.50), 3)
    if i == len(chunks) - 1:
        gs = min(gs, round(DUR - 2.60, 3))
        ge = round(DUR - 0.12, 3)
    if ge <= gs + 0.90:
        ge = round(min(nxt, gs + 0.95), 3)
    emph_done = False
    for w in ch["words"]:
        if w["emph"] and not emph_done:
            emph_done = True
        else:
            w["emph"] = False
    out_chunks.append({"id": f"cap-{i:02d}", "beat": ch["beat"], "start": gs, "end": ge, "words": ch["words"]})

for i in range(len(out_chunks) - 1):
    if out_chunks[i]["end"] >= out_chunks[i + 1]["start"] - 0.02:
        out_chunks[i]["end"] = round(out_chunks[i + 1]["start"] - 0.03, 3)

html_blocks = []
js_blocks = []

for ch in out_chunks:
    spans = []
    for wi, w in enumerate(ch["words"]):
        wid = f"{ch['id']}-w{wi}"
        txt = w["text"].replace("™", "")
        if w["emph"]:
            if ch["beat"] in (1, 2) and ("CRM" in txt or "bikhra" in txt):
                cls = "cap-w cap-pill-red"
            elif ch["beat"] in (3, 7, 10) and any(k in txt for k in ("OmniOne", "OMNIONE", "Construction")):
                cls = "cap-w cap-tint-blue"
            elif ch["beat"] in (3, 5, 6, 8) and any(k in txt for k in ("Modules", "schedule", "live", "double", "automated", "sec")):
                cls = "cap-w cap-em-teal"
            else:
                cls = "cap-w cap-em-blue"
        else:
            cls = "cap-w"
        spans.append(f'<span id="{wid}" class="{cls}">{html.escape(txt)}</span>')

        w_start = max(ch["start"] + 0.02, w["start"])
        dur_in = round(min(0.11, max(0.05, (w["end"] - w["start"]) * 0.55)), 3)
        if w["emph"]:
            js_blocks.append(f'tl.fromTo("#" + "{wid}", {{ opacity: 0.72, scale: 0.94 }}, {{ opacity: 1, scale: 1.04, duration: {dur_in}, ease: "power2.out" }}, {w_start});')
            js_blocks.append(f'tl.to("#" + "{wid}", {{ scale: 1.0, duration: 0.12 }}, {round(w_start + dur_in + 0.04, 3)});')
        else:
            js_blocks.append(f'tl.fromTo("#" + "{wid}", {{ opacity: 0.80, color: "#475569" }}, {{ opacity: 1, color: "#0F172A", duration: {dur_in}, ease: "power2.out" }}, {w_start});')

    # Card-free pure floating subtitles cleanly centered on light background air!
    html_blocks.append(f'<div id="{ch["id"]}" class="cap-box" data-layout-allow-caption-zone>{" ".join(spans)}</div>')
    fin = round(min(0.16, (ch["end"] - ch["start"]) * 0.20), 3)
    tout = round(max(ch["start"] + fin + 0.05, ch["end"] - 0.16), 3)
    fout = round(max(0.06, ch["end"] - tout - 0.005), 3)
    js_blocks.append(f'tl.set("#" + "{ch["id"]}", {{ visibility: "visible" }}, {ch["start"]});')
    js_blocks.append(f'tl.fromTo("#" + "{ch["id"]}", {{ opacity: 0, y: 10, filter: "blur(5px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: {fin}, ease: "power3.out" }}, {ch["start"]});')
    js_blocks.append(f'tl.to("#" + "{ch["id"]}", {{ opacity: 0, y: -10, filter: "blur(10px)", duration: {fout}, ease: "power2.in" }}, {tout});')
    js_blocks.append(f'tl.set("#" + "{ch["id"]}", {{ opacity: 0, visibility: "hidden" }}, {ch["end"]});')

out_html = f"""<!doctype html>
<html lang="en" data-composition-id="top-captions" data-composition-duration="{DUR}">
  <head>
    <meta charset="UTF-8" />
    <title>White Studio Card-Free Floating Helvetica Captions</title>
  </head>
  <body>
    <template>
      <div id="root" data-composition-id="top-captions" data-duration="{DUR}" data-fps="30">
        <style>
          * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: "Helvetica Neue", sans-serif; }}
          #root {{ position: absolute; inset: 0; overflow: hidden; pointer-events: none; }}
          .cap-stage {{
            position: absolute;
            top: 296px;
            left: 58px;
            width: 964px;
            height: 126px;
            display: flex;
            align-items: center;
            justify-content: center;
          }}
          /* ZERO card box, border or shadow — floats cleanly directly over white background! */
          .cap-box {{
            position: absolute;
            inset: 0;
            display: flex;
            flex-wrap: wrap;
            align-content: center;
            justify-content: center;
            align-items: baseline;
            row-gap: 6px;
            column-gap: 13px;
            padding: 6px 12px;
            background: transparent;
            border: none;
            box-shadow: none;
            opacity: 0;
            visibility: hidden;
            text-align: center;
          }}
          .cap-w {{
            display: inline-block;
            font-size: 42px;
            font-weight: 700;
            line-height: 1.22;
            letter-spacing: -0.02em;
            transform-origin: center center;
          }}
          .cap-em-blue {{ color: #0284C7; font-style: italic; border-bottom: 4px solid #24AEDE; padding-bottom: 2px; }}
          .cap-em-teal {{ color: #047857; font-style: italic; border-bottom: 4px solid #00BA90; padding-bottom: 2px; }}
          .cap-tint-blue {{ background: rgba(36, 174, 222, 0.16); color: #0369A1; padding: 2px 14px; border-radius: 10px; }}
          .cap-pill-red {{ background: #AE001E; color: #FFFFFF; padding: 2px 14px; border-radius: 10px; }}
        </style>
        <div id="cap-clip" class="clip" data-start="0" data-duration="{DUR}" data-track-index="0" data-layout-allow-caption-zone>
          <div class="cap-stage" data-layout-allow-caption-zone>
            {"".join(html_blocks)}
          </div>
        </div>
        <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
        <script>
          (function () {{
            var tl = gsap.timeline({{ paused: true }});
            {chr(10).join('            ' + x for x in js_blocks)}
            tl.seek(0);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["top-captions"] = tl;
          }})();
        </script>
      </div>
    </template>
  </body>
</html>
"""

out_p = BASE / "compositions" / "top-captions.html"
out_p.parent.mkdir(parents=True, exist_ok=True)
out_p.write_text(out_html, encoding="utf-8")
print(f"Generated {len(out_chunks)} card-free white studio caption groups -> {out_p}")
for c in out_chunks:
    print(f"  {c['id']} [{c['start']:5.2f}..{c['end']:5.2f}s]: {' '.join(w['text'] for w in c['words'])}")
