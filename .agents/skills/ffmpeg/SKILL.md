---
name: ffmpeg
description: Video and audio editing, encoding, compositing, transitions, color grading, subtitles, audio mixing/mastering, and media inspection using FFmpeg 9.0.2 (full build) and the local FFmpeg source/docs reference in E:/SKILL/ffmpeg. Use for trimming, concatenating, xfade transitions, overlays/PiP, scaling/aspect ratio conversion (16:9, 9:16 Reels/Shorts), subtitle burn-in, film grain, two-pass loudnorm mastering, voice/music ducking, and frame-sequence-to-video encoding.
---

# FFmpeg (Local Installation & Reference)

- **Installed binaries**: `ffmpeg` and `ffprobe` (FFmpeg `9.0.2-full_build`, on system PATH via WinGet `Gyan.FFmpeg`)
- **Local repository & filter/codec documentation**: `E:/SKILL/ffmpeg` (`doc/filters.texi`, `doc/ffmpeg.texi`, `libavfilter/`)
- **Available key encoders**: `libx264`, `libx265`, `libaom-av1`, `libvpx-vp9`, `prores_ks`, `h264_nvenc`, `hevc_nvenc`, `h264_amf`, `h264_qsv`, `aac`

## Common Video Creation & Editing Workflows

### 1. Inspect Media (`ffprobe`)
```bash
ffprobe -v error -show_format -show_streams -of json input.mp4
```

### 2. High-Quality Delivery Master (YouTube / Reels / Shorts)
- Standard 1080p/4K H.264 MP4 compatible with every player & mobile device:
```bash
ffmpeg -y -i video.mp4 -i audio.wav \
  -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart \
  output.mp4
```

### 3. Frame Sequence / Pipe to Video
```bash
ffmpeg -y -framerate 24 -i frames/frame_%05d.png \
  -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart video.mp4
```

### 4. Transitions (`xfade` & `acrossfade`), Speed Ramps, Overlays & Aspect Ratios
- **Vertical 9:16 (Shorts/Reels) smart crop or blurred background**:
  - Center crop: `-vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"`
  - Blurred pillarbox: split → blur & zoom background → overlay foreground centered.
- **Smooth scene transitions**: `xfade=transition=fade|wipeleft|dissolve|zoomin:duration=0.5:offset=<t>` paired with `acrossfade=d=0.5`.
- **Subtitles / Captions burn-in**: `subtitles=captions.srt` or `ass=styled.ass` (escape Windows colons/backslashes inside filtergraph strings).
- **Color grading & film look**: `eq`, `curves`, `lut3d`, `noise=alls=6:allf=t+u` (subtle film grain), `vignette`.

### 5. Broadcast Audio Mixing & Loudness Mastering
- **Voice-over ducking music** using `sidechaincompress` (`threshold=0.03:ratio=6:attack=20:release=250`).
- **Two-pass EBU R128 loudness normalization** to `-14 LUFS`, `-1.0 dBTP` (`loudnorm=I=-14:TP=-1.0:LRA=11`).

## Windows Filtergraph Notes
- Always escape drive letters and paths in `subtitles=` / `lut3d=` filters (e.g., `subtitles='E\:/path/subs.srt'`), or use relative paths from the working directory.
- Always pass `-pix_fmt yuv420p` and `-movflags +faststart` for final MP4 deliverables.
