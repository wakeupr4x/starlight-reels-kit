#!/usr/bin/env python3
"""Build a layered, editable Premiere Pro timeline (Final Cut Pro 7 XML, which Premiere imports) from a JSON spec. macOS and Windows.

Every clip in the spec becomes its own clip on its own track, so the user can move, trim, mute or delete anything.
Premiere: File -> Import -> choose the .xml. It arrives as a new sequence (with a bin of its media).

Spec (times are in FRAMES at the sequence frame rate; files can be relative to the spec file):
{
  "name": "My Reel v2",
  "fps": 30, "width": 1080, "height": 1920,
  "video": [                                   # V1 first (bottom). One list per track.
    [ {"file": "Footage/clip.mp4", "start": 0, "end": 93, "in": 246,
       "scale": 117, "center": [0.0, -0.08],   # optional: Premiere Motion scale (%) and centre offset (-0.5..0.5 of the frame)
       "scale_keys": [[0, 140], [40, 117]],    # optional: [frame in this clip, scale]; Premiere interpolates between them
       "label": "Lavender"} ],                 # optional label colour (see LABELS)
    [ {"file": "Claude Edit/graphics/title.mov", "start": 30, "end": 120, "in": 30, "alpha": true} ]
  ],
  "audio": [                                   # A1 first
    [ {"file": "Footage/clip.mp4", "start": 0, "end": 93, "in": 246, "level_db": 0} ],
    [ {"file": "Sounds/click.wav", "start": 40, "end": 52, "in": 0, "level_db": -18, "label": "Mango"} ]
  ]
}
Usage:  python build_premiere_xml.py spec.json out.xml
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET

LABELS = ["Violet", "Iris", "Caribbean", "Lavender", "Cerulean", "Forest", "Rose", "Mango", "Purple", "Blue", "Teal",
          "Magenta", "Tan", "Green", "Brown", "Yellow"]


def sub(parent, tag, text=None):
    e = ET.SubElement(parent, tag)
    if text is not None:
        e.text = str(text)
    return e


def rate(parent, fps):
    r = sub(parent, "rate")
    sub(r, "timebase", round(fps))
    sub(r, "ntsc", "TRUE" if abs(fps - round(fps)) > 0.001 else "FALSE")


def pathurl(p):
    p = pathlib.Path(p).resolve()
    s = p.as_posix()
    if len(s) > 1 and s[1] == ":":                       # Windows drive: C:/Users/... -> /C%3a/Users/...
        s = "/" + s[0] + "%3a" + urllib.parse.quote(s[2:])
        return "file://localhost" + s
    return "file://localhost" + urllib.parse.quote(s)


_probe = {}


def probe(path, fps):
    if path not in _probe:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "stream=codec_type,width,height,sample_rate,channels:format=duration",
                              "-of", "json", str(path)], capture_output=True, text=True)
        if out.returncode != 0:
            sys.exit(f"Can't read media: {path}")
        j = json.loads(out.stdout)
        v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), None)
        a = next((s for s in j.get("streams", []) if s.get("codec_type") == "audio"), None)
        dur = float(j.get("format", {}).get("duration", 0) or 0)
        _probe[path] = {"frames": max(1, round(dur * fps)), "w": v and v.get("width"), "h": v and v.get("height"),
                        "sr": a and a.get("sample_rate"), "ch": a and a.get("channels"), "has_v": bool(v), "has_a": bool(a)}
    return _probe[path]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    spec_path = pathlib.Path(sys.argv[1]).resolve()
    spec = json.load(open(spec_path, encoding="utf-8"))
    base = spec_path.parent
    fps = float(spec.get("fps", 30))
    W, H = int(spec.get("width", 1080)), int(spec.get("height", 1920))

    def resolve(f):
        p = pathlib.Path(f)
        return (p if p.is_absolute() else base / p).resolve()

    all_clips = [c for tr in spec.get("video", []) + spec.get("audio", []) for c in tr]
    for c in all_clips:
        if not resolve(c["file"]).exists():
            sys.exit(f"Missing file: {c['file']}")
        if c["end"] <= c["start"]:
            sys.exit(f"Clip ends before it starts: {c}")
    seq_len = max((c["end"] for c in all_clips), default=0)

    root = ET.Element("xmeml", version="4")
    seq = sub(root, "sequence")
    seq.set("id", "sequence-1")
    sub(seq, "name", spec.get("name", "Edit"))
    sub(seq, "duration", seq_len)
    rate(seq, fps)
    tc = sub(seq, "timecode")
    rate(tc, fps)
    sub(tc, "string", "00:00:00:00")
    sub(tc, "frame", 0)
    sub(tc, "displayformat", "NDF")
    media = sub(seq, "media")

    ids = {"clip": 0, "file": 0}
    file_ids = {}

    def file_el(parent, path, kind):
        key = str(path)
        if key in file_ids:
            e = sub(parent, "file")
            e.set("id", file_ids[key])
            return
        ids["file"] += 1
        fid = f"file-{ids['file']}"
        file_ids[key] = fid
        info = probe(path, fps)
        e = sub(parent, "file")
        e.set("id", fid)
        sub(e, "name", path.name)
        sub(e, "pathurl", pathurl(path))
        rate(e, fps)
        sub(e, "duration", info["frames"])
        m = sub(e, "media")
        if info["has_v"]:
            sc = sub(sub(m, "video"), "samplecharacteristics")
            sub(sc, "width", info["w"])
            sub(sc, "height", info["h"])
        if info["has_a"]:
            au = sub(m, "audio")
            sc = sub(au, "samplecharacteristics")
            sub(sc, "depth", 16)
            sub(sc, "samplerate", info["sr"] or 48000)
            sub(au, "channelcount", info["ch"] or 2)

    def clip_el(track, c, kind):
        path = resolve(c["file"])
        info = probe(path, fps)
        ids["clip"] += 1
        ci = sub(track, "clipitem")
        ci.set("id", f"clipitem-{ids['clip']}")
        sub(ci, "name", c.get("name", path.name))
        sub(ci, "enabled", "TRUE")
        sub(ci, "duration", info["frames"])
        rate(ci, fps)
        inp = int(c.get("in", 0))
        sub(ci, "start", int(c["start"]))
        sub(ci, "end", int(c["end"]))
        sub(ci, "in", inp)
        sub(ci, "out", inp + int(c["end"]) - int(c["start"]))
        file_el(ci, path, kind)
        if kind == "video":
            if any(k in c for k in ("scale", "center", "scale_keys")):
                f = sub(ci, "filter")
                ef = sub(f, "effect")
                sub(ef, "name", "Basic Motion")
                sub(ef, "effectid", "basic")
                sub(ef, "effectcategory", "motion")
                sub(ef, "effecttype", "motion")
                sub(ef, "mediatype", "video")
                pr = sub(ef, "parameter")
                sub(pr, "parameterid", "scale")
                sub(pr, "name", "Scale")
                sub(pr, "valuemin", 0)
                sub(pr, "valuemax", 1000)
                sub(pr, "value", c.get("scale", 100))
                for fr, val in c.get("scale_keys", []):        # 'when' counts source frames, so it includes the clip's in-point
                    k = sub(pr, "keyframe")
                    sub(k, "when", inp + int(fr))
                    sub(k, "value", val)
                if "center" in c:
                    pc = sub(ef, "parameter")
                    sub(pc, "parameterid", "center")
                    sub(pc, "name", "Center")
                    v = sub(pc, "value")
                    sub(v, "horiz", c["center"][0])
                    sub(v, "vert", c["center"][1])
            if c.get("alpha", path.suffix.lower() == ".mov"):
                sub(ci, "alphatype", "straight")
        else:
            st = sub(ci, "sourcetrack")
            sub(st, "mediatype", "audio")
            sub(st, "trackindex", 1)
            f = sub(ci, "filter")
            ef = sub(f, "effect")
            sub(ef, "name", "Audio Levels")
            sub(ef, "effectid", "audiolevels")
            sub(ef, "effectcategory", "audiolevels")
            sub(ef, "effecttype", "audiolevels")
            sub(ef, "mediatype", "audio")
            pr = sub(ef, "parameter")
            sub(pr, "parameterid", "level")
            sub(pr, "name", "Level")
            sub(pr, "valuemin", 0)
            sub(pr, "valuemax", 3.98109)
            sub(pr, "value", f"{10 ** (float(c.get('level_db', 0)) / 20):.5f}")
        if c.get("label"):
            if c["label"] not in LABELS:
                sys.exit(f"Unknown label colour {c['label']}; use one of {LABELS}")
            sub(sub(ci, "labels"), "label2", c["label"])

    v = sub(media, "video")
    fmt = sub(sub(v, "format"), "samplecharacteristics")
    rate(fmt, fps)
    sub(fmt, "width", W)
    sub(fmt, "height", H)
    sub(fmt, "anamorphic", "FALSE")
    sub(fmt, "pixelaspectratio", "square")
    sub(fmt, "fielddominance", "none")
    for tr in spec.get("video", []):
        t = sub(v, "track")
        for c in sorted(tr, key=lambda c: c["start"]):
            clip_el(t, c, "video")
        sub(t, "enabled", "TRUE")
        sub(t, "locked", "FALSE")
    a = sub(media, "audio")
    sub(a, "numOutputChannels", 2)
    sub(sub(sub(a, "format"), "samplecharacteristics"), "samplerate", 48000)
    for tr in spec.get("audio", []):
        t = sub(a, "track")
        for c in sorted(tr, key=lambda c: c["start"]):
            clip_el(t, c, "audio")
        sub(t, "enabled", "TRUE")
        sub(t, "locked", "FALSE")

    for tr_list in (spec.get("video", []), spec.get("audio", [])):   # warn about overlaps on a track (Premiere would trim them)
        for i, tr in enumerate(tr_list):
            cs = sorted(tr, key=lambda c: c["start"])
            for x, y in zip(cs, cs[1:]):
                if y["start"] < x["end"]:
                    print(f"warning: overlapping clips on a track ({x['file']} / {y['file']}); put one on its own track")

    tree = ET.ElementTree(root)
    ET.indent(tree) if hasattr(ET, "indent") else None
    out = pathlib.Path(sys.argv[2])
    with open(out, "wb") as fh:
        fh.write(b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n')
        tree.write(fh, encoding="utf-8", xml_declaration=False)
    print(f"{len(spec.get('video', []))} video + {len(spec.get('audio', []))} audio tracks, {len(all_clips)} clips, "
          f"{seq_len} frames -> {out}\nPremiere: File > Import > {out.name}")


if __name__ == "__main__":
    main()
