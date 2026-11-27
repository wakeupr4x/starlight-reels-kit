---
name: ffmpeg-video-pipeline
description: Process, trim, concatenate, composite, normalize audio, generate contact sheets, and encode MP4/WebM/GIF videos with FFmpeg (FFmpeg/FFmpeg). Use whenever the user needs video/audio conversion, muxing narration or music, loudness normalization (-14 LUFS), aspect ratio conversion, or frame extraction.
---
# FFmpeg Video Pipeline

Command-line multimedia processing with `ffmpeg` and `ffprobe` (`https://github.com/FFmpeg/FFmpeg`).

* Encode H.264 MP4: `ffmpeg -y -framerate 30 -i frames/%04d.png -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart out.mp4`
* Normalize loudness: `ffmpeg -y -i in.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11 -c:v copy -c:a aac -b:a 192k normalized.mp4`
* Contact sheet: `ffmpeg -y -i out.mp4 -vf "fps=2,scale=360:-1,tile=5x4" sheet.png`
